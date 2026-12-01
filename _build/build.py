#!/usr/bin/env python3
"""Builds the iTerminal website in all languages.

Content lives in _build/lang/<code>.py (one file per language, HTML bodies).
Run: python3 _build/build.py   (writes index.html files into the repo root)
English is at /iterminal-site/, other languages at /iterminal-site/<code>/.
In bodies, @B@ is the base path of the current language and @EN@ is the
English version of the same page.
"""
import importlib.util, os, sys
sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = '/iterminal-site/'
ORIGIN = 'https://dmitrus-kz.github.io'
# Order of the language menu. Codes are the URL folders; English is the root.
CODES = ['en', 'de', 'es', 'fr', 'it', 'ja', 'kk', 'ko', 'pt-br', 'ru', 'tr', 'uk', 'zh-hans', 'zh-hant']
if os.environ.get('LANGS'): CODES = os.environ['LANGS'].split(',')
PAGES = ['', 'pricing/', 'terms/', 'refund/', 'privacy/', 'support/']
LEGAL = {'terms/', 'refund/', 'privacy/'}

def load(code):
    spec = importlib.util.spec_from_file_location(code, os.path.join(ROOT, '_build', 'lang', code.replace('-', '_') + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def base(code):
    return SITE if code == 'en' else f'{SITE}{code}/'

CSS = '''
:root{color-scheme:light dark;--bg:#fff;--fg:#1d1d1f;--muted:#6e6e73;--accent:#0a84ff;--card:#f5f5f7;--line:#8884}
@media (prefers-color-scheme:dark){:root{--bg:#000;--fg:#f5f5f7;--muted:#a1a1a6;--card:#1c1c1e}}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI","Hiragino Sans","PingFang SC","Apple SD Gothic Neo",sans-serif}
main{max-width:760px;margin:0 auto;padding:32px 16px 48px}
h1{font-size:34px;line-height:1.2;margin:0 0 4px}h2{margin-top:40px}
main{overflow-wrap:break-word}h1{hyphens:auto}
.muted{color:var(--muted)}a{color:var(--accent)}
header{display:flex;flex-wrap:wrap;align-items:flex-start;justify-content:space-between;gap:8px 18px;margin-bottom:32px}
nav{display:flex;flex-wrap:wrap;gap:6px 18px}nav a{text-decoration:none}nav a.here{color:var(--fg);font-weight:600}
details.lang{position:relative;margin-left:auto}
details.lang summary{cursor:pointer;list-style:none;color:var(--accent);display:flex;align-items:center;gap:6px;white-space:nowrap}
details.lang summary::-webkit-details-marker{display:none}
details.lang svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.6}
details.lang ul{position:absolute;right:0;z-index:2;list-style:none;margin:8px 0 0;padding:6px;background:var(--bg);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 24px #0003;min-width:180px;max-height:70vh;overflow:auto}
details.lang li{margin:0}details.lang li a{display:block;padding:6px 10px;border-radius:8px;text-decoration:none;color:var(--fg)}
details.lang li a:hover{background:var(--card)}details.lang li a[aria-current]{font-weight:600}
.note{background:var(--card);border-radius:12px;padding:10px 14px;font-size:15px}
hr{border:none;border-top:1px solid var(--line);margin:40px 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}
.card{background:var(--card);border-radius:14px;padding:16px 18px}
.card h3{margin:0 0 4px}.price{font-size:28px;font-weight:700}
ul{padding-left:22px}li{margin:4px 0}
footer{max-width:760px;margin:0 auto;padding:0 16px 40px;font-size:14px;color:var(--muted)}footer a{color:var(--muted)}
'''.strip()

# First visit to an English page: follow the browser language if the site has it.
# Otherwise Russian for Kazakhstan, English elsewhere (same rule as the app).
# A language picked in the menu is remembered and always wins.
AUTO = '''<script>
(function(){try{
var codes=%s,site=%s,here=%s,saved=localStorage.getItem('lang');
document.addEventListener('click',function(e){var a=e.target.closest('a[data-lang]');if(a)try{localStorage.setItem('lang',a.dataset.lang)}catch(_){}
 var d=document.querySelector('details.lang');if(d&&d.open&&!d.contains(e.target))d.open=false;});
if(here!=='en'||document.referrer.indexOf(location.host)>=0)return;
var pick=saved;
if(!pick){var ls=navigator.languages||[navigator.language||''];
for(var i=0;i<ls.length&&!pick;i++){var l=ls[i].toLowerCase();
 if(l.indexOf('zh')===0)pick=/-hans(-|$)/.test(l)?'zh-hans':/-(hant|tw|hk|mo)(-|$)/.test(l)?'zh-hant':'zh-hans';
 else if(l.indexOf('pt')===0)pick='pt-br';
 else{var b=l.split('-')[0];if(codes.indexOf(b)>=0)pick=b;}}
 if(!pick&&ls.some(function(l){return /-kz$/i.test(l)}))pick='ru';}
if(pick&&pick!=='en'&&codes.indexOf(pick)>=0)location.replace(site+pick+'/'+location.pathname.slice(site.length)+location.hash);
}catch(e){}})();
</script>'''

GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.6 2.8 3.9 6 3.9 9.5s-1.3 6.7-3.9 9.5c-2.6-2.8-3.9-6-3.9-9.5s1.3-6.7 3.9-9.5z"/></svg>'

def render(code, L, langs, path):
    title, desc, body = L.PAGES[path]
    b = base(code)
    nav = ''.join(f'<a href="{b}{p}"{" class=\"here\"" if p == path else ""}>{n}</a>' for p, n in zip(PAGES, L.NAV))
    menu = ''.join(
        f'<li><a href="{base(c)}{path}" hreflang="{langs[c].HTML_LANG}" lang="{langs[c].HTML_LANG}" data-lang="{c}"'
        f'{" aria-current=\"true\"" if c == code else ""}>{langs[c].NAME}</a></li>' for c in CODES)
    alts = ''.join(f'<link rel="alternate" hreflang="{langs[c].HTML_LANG}" href="{ORIGIN}{base(c)}{path}">\n' for c in CODES)
    alts += f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{SITE}{path}">\n'
    body = body.strip('\n')
    if code != 'en' and path in LEGAL:
        i = body.index('</p>', body.index('</h1>')) + 4  # after the "Last updated" line
        body = body[:i] + f'\n<p class="note">{L.NOTE}</p>' + body[i:]
    body = body.replace('@B@', b).replace('@EN@', f'{SITE}{path}')
    foot = (f'© 2026 Dmitriy Ussov · iTerminal · <a href="{b}terms/">{L.FOOT[0]}</a> · <a href="{b}refund/">{L.FOOT[1]}</a>'
            f' · <a href="{b}privacy/">{L.FOOT[2]}</a> · <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>')
    auto = AUTO % (repr(CODES).replace("'", '"'), f'"{SITE}"', f'"{code}"')
    return f'''<!doctype html>
<html lang="{L.HTML_LANG}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{b}{path}">
{alts}{auto}
<style>
{CSS}
</style></head>
<body><main>
<header><nav>{nav}</nav>
<details class="lang"><summary aria-label="{L.LANGUAGE}">{GLOBE}<span>{L.NAME}</span></summary><ul>{menu}</ul></details></header>
{body}
</main>
<footer>{foot}</footer>
</body></html>
'''

def main():
    langs = {c: load(c) for c in CODES}
    for c, L in langs.items():
        assert len(L.NAV) == len(PAGES) and set(L.PAGES) == set(PAGES), c
        for p in PAGES:
            out = os.path.join(ROOT, base(c)[len(SITE):], p)
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, 'index.html'), 'w') as f:
                f.write(render(c, L, langs, p))
    print('built', len(langs), 'languages x', len(PAGES), 'pages')

if __name__ == '__main__':
    main()
