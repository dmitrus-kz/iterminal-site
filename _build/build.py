#!/usr/bin/env python3
"""Builds the iTerminal website in all languages.

Content lives in _build/lang/<code>.py (one file per language, HTML bodies).
Run: python3 _build/build.py   (writes index.html files into the repo root)
English is at /, other languages at /<code>/. The site is served from its own domain
(the CNAME file); the old github.io address redirects to it.
In bodies, @B@ is the base path of the current language and @EN@ is the
English version of the same page.
"""
import importlib.util, json, os, sys
sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = '/'
ORIGIN = 'https://iterminal.usov.kz'
# Order of the language menu. Codes are the URL folders; English is the root.
CODES = ['en', 'de', 'es', 'fr', 'it', 'ja', 'kk', 'ko', 'pt-br', 'ru', 'tr', 'uk', 'zh-hans', 'zh-hant']
if os.environ.get('LANGS'): CODES = os.environ['LANGS'].split(',')
NAV_PAGES = ['', 'pricing/', 'terms/', 'refund/', 'privacy/', 'support/']
# thanks/: the page after a website purchase, not in the menu and not indexed.
PAGES = NAV_PAGES + ['thanks/']
LEGAL = {'terms/', 'refund/', 'privacy/'}

# Website sales of Pro for the Mac version (repository iTerminal, license-server/README.md).
# Without a token the pricing page has no Buy buttons. The token is Paddle's public
# client-side token (Developer tools → Authentication), not the API key.
# Live account (verified and iterminal.usov.kz approved on 03.12.2026). A local sandbox test build:
# PADDLE_ENV=sandbox PADDLE_TOKEN=test_bc72396f485e495873759f4d845 python3 _build/build.py
# (the license server must run with PADDLE_ENV = "sandbox" too).
LIVE_TOKEN = 'live_1246c5424af6bb7b7949b9c4ed5'  # client-side token "iterminal.usov.kz pricing page" (live account)
PADDLE_ENV = os.environ.get('PADDLE_ENV', 'production')
# False takes the Buy buttons off the pricing page (for example, if the download has to be pulled:
# nobody should pay for a key they can't use).
SALES_OPEN = True
PADDLE_TOKEN = os.environ.get('PADDLE_TOKEN', LIVE_TOKEN if PADDLE_ENV == 'production' and SALES_OPEN else '')
SANDBOX_PRICES = {'monthly': 'pri_01m8thjjmgr7jgn4k0gn8k2rrh', 'yearly': 'pri_01m8thkksybvhzkqzw842752m9', 'lifetime': 'pri_01m8thm43tm3ma0x66ddgewzfz'}
LIVE_PRICES = {'monthly': 'pri_01m8vstqzc6282kj19ezwwxtqr', 'yearly': 'pri_01m8vsvwkn45h6ez3rqrdessvd', 'lifetime': 'pri_01m8vsx9jfnmcz9dqpenawm0s2'}
PRICES = LIVE_PRICES if PADDLE_ENV == 'production' else SANDBOX_PRICES
# The Mac version from this website (iTerminal: scripts/release-direct.sh makes the notarized DMG).
# The file lives in download/; None puts "Download coming soon" back on the home page.
DOWNLOAD = {'version': '1.0.3', 'file': 'iTerminal-1.0.3.dmg'}
# The license server (Cloudflare Worker), without a trailing slash.
LICENSE_URL = 'https://iterminal-license.iterminal-license.workers.dev'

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
.buy{display:inline-block;margin-top:6px;padding:8px 18px;border:0;border-radius:10px;background:var(--accent);color:#fff;font:inherit;font-weight:600;text-decoration:none;cursor:pointer}
.buy.alt{background:var(--card);color:var(--accent);border:1px solid var(--line)}
.key{display:block;width:100%;box-sizing:border-box;margin:8px 0;padding:10px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg);font:13px/1.4 ui-monospace,Menlo,monospace;word-break:break-all;resize:none}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0}
ul{padding-left:22px}li{margin:4px 0}
footer{max-width:760px;margin:0 auto;padding:0 16px 40px;font-size:14px;color:var(--muted)}footer a{color:var(--muted)}
'''.strip()

# First visit to an English page: follow the browser language if the site has it.
# Otherwise Russian for Kazakhstan, English elsewhere (same rule as the app).
# A language picked in the menu is remembered and always wins.
AUTO = '''<script>
(function(){try{
var codes=%s,site=%s,here=%s,saved=localStorage.getItem('lang');
document.addEventListener('click',function(e){var a=e.target.closest('a[data-lang]');
 // Keep ?txn= of the page after purchase when switching language.
 if(a&&location.search)a.href=a.href.split(/[?#]/)[0]+location.search+location.hash;
 if(a)try{localStorage.setItem('lang',a.dataset.lang)}catch(_){}
 var d=document.querySelector('details.lang');if(d&&d.open&&!d.contains(e.target))d.open=false;});
if(here!=='en'||document.referrer.indexOf(location.host)>=0)return;
var pick=saved;
if(!pick){var ls=navigator.languages||[navigator.language||''];
for(var i=0;i<ls.length&&!pick;i++){var l=ls[i].toLowerCase();
 if(l.indexOf('zh')===0)pick=/-hans(-|$)/.test(l)?'zh-hans':/-(hant|tw|hk|mo)(-|$)/.test(l)?'zh-hant':'zh-hans';
 else if(l.indexOf('pt')===0)pick='pt-br';
 else{var b=l.split('-')[0];if(codes.indexOf(b)>=0)pick=b;}}
 if(!pick&&ls.some(function(l){return /-kz$/i.test(l)}))pick='ru';}
if(pick&&pick!=='en'&&codes.indexOf(pick)>=0)location.replace(site+pick+'/'+location.pathname.slice(site.length)+location.search+location.hash);
}catch(e){}})();
</script>'''

# Pricing page: Paddle overlay checkout; after payment, the thanks page of the same language.
CHECKOUT = '''<script src="https://cdn.paddle.com/paddle/v2/paddle.js"></script>
<script>
(function(){
var prices=%s,thanks=%s;
if(!window.Paddle)return;
%sPaddle.Initialize({token:%s,eventCallback:function(e){
 if(e.name==='checkout.completed'&&e.data&&e.data.transaction_id)location.href=thanks+'?txn='+encodeURIComponent(e.data.transaction_id);}});
document.querySelectorAll('button[data-plan]').forEach(function(b){b.addEventListener('click',function(){
 Paddle.Checkout.open({items:[{priceId:prices[b.dataset.plan],quantity:1}],settings:{displayMode:'overlay'}});});});
})();
</script>'''

# Thanks page: asks the license server for the key of the order in ?txn= and shows it.
THANKS = '''<script>
(function(){
var T=%s,plans=%s,api=%s,box=document.getElementById('license'),tries=0;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function say(t){box.innerHTML='<p>'+esc(t)+'</p>'}
var txn=new URLSearchParams(location.search).get('txn')||'';
if(!/^txn_[a-z0-9]{10,40}$/.test(txn)){say(T.noorder);return}
function fail(){say(T.error.replace('{txn}',txn))}
function retry(){if(tries++<20){say(T.pending);setTimeout(load,3000)}else fail()}
function show(d){
 var link='iterminal://license?key='+encodeURIComponent(d.key);
 box.innerHTML='<p><b>'+esc(T.key)+'</b> · '+esc(T.plan)+': '+esc(plans[d.plan]||d.plan)+(d.email?' · '+esc(d.email):'')+'</p>'
  +'<textarea class="key" rows="4" readonly>'+esc(d.key)+'</textarea>'
  +'<div class="actions"><a class="buy" href="'+esc(link)+'">'+esc(T.open)+'</a><button class="buy alt" type="button">'+esc(T.copy)+'</button></div>'
  +'<p>'+esc(T.how).replace('{txn}','<code>'+esc(txn)+'</code>')+'</p>'
  +(d.plan==='lifetime'?'':'<p class="muted">'+esc(T.sub)+'</p>');
 var area=box.querySelector('textarea'),btn=box.querySelector('button');
 btn.addEventListener('click',function(){
  function done(){btn.textContent=T.copied}
  if(navigator.clipboard)navigator.clipboard.writeText(d.key).then(done,function(){area.select();document.execCommand('copy');done()});
  else{area.select();document.execCommand('copy');done()}});
}
function load(){
 if(!api)return fail();
 fetch(api+'/license?txn='+encodeURIComponent(txn)).then(function(r){return r.json()}).then(function(d){
  if(d.key)show(d);
  // Paddle can take a few seconds to finish the payment and create the subscription.
  else if(d.error==='not_paid'||d.error==='paddle_unreachable')retry();
  else fail();
 },retry);
}
say(T.loading);load();
})();
</script>'''

GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.6 2.8 3.9 6 3.9 9.5s-1.3 6.7-3.9 9.5c-2.6-2.8-3.9-6-3.9-9.5s1.3-6.7 3.9-9.5z"/></svg>'

def render(code, L, langs, path):
    title, desc, body = L.PAGES[path]
    b = base(code)
    # No backslashes or nested quotes inside f-string braces: macOS ships Python 3.9.
    here, current = ' class="here"', ' aria-current="true"'
    nav = ''.join(f'<a href="{b}{p}"{here if p == path else ""}>{n}</a>' for p, n in zip(NAV_PAGES, L.NAV))
    menu = ''.join(
        f'<li><a href="{base(c)}{path}" hreflang="{langs[c].HTML_LANG}" lang="{langs[c].HTML_LANG}" data-lang="{c}"'
        f'{current if c == code else ""}>{langs[c].NAME}</a></li>' for c in CODES)
    alts = ''.join(f'<link rel="alternate" hreflang="{langs[c].HTML_LANG}" href="{ORIGIN}{base(c)}{path}">\n' for c in CODES)
    alts += f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{SITE}{path}">\n'
    body = body.strip('\n')
    if code != 'en' and path in LEGAL:
        i = body.index('</p>', body.index('</h1>')) + 4  # after the "Last updated" line
        body = body[:i] + f'\n<p class="note">{L.NOTE}</p>' + body[i:]
    body = body.replace('@B@', b).replace('@EN@', f'{SITE}{path}')
    js = lambda v: json.dumps(v, ensure_ascii=False)
    head = ''
    if path == '' and DOWNLOAD:
        # The third card (Mac, from this website): a download button instead of "Download coming soon".
        cards = body.split('<div class="card">')
        assert len(cards) == 4, code
        i = cards[3].index('<p class="muted">'); j = cards[3].index('</p></div>', i)
        # Through the license server: it counts the download (date and file name only) and redirects to download/.
        cards[3] = (cards[3][:i] + f'<a class="buy" href="{LICENSE_URL}/download/{DOWNLOAD["file"]}">{L.DOWNLOAD}</a>'
                    f'<p class="muted">{L.DOWNLOAD_NOTE.format(v=DOWNLOAD["version"])}</p></div>' + cards[3][j + len('</p></div>'):])
        body = '<div class="card">'.join(cards)
    if path == 'pricing/' and PADDLE_TOKEN:
        # A Buy button in each Pro card (monthly, yearly, lifetime: cards 2-4), a note under the cards.
        cards = body.split('<div class="card">')
        assert len(cards) == 5, code
        for i, plan in zip((2, 3, 4), ('monthly', 'yearly', 'lifetime')):
            assert '</p></div>' in cards[i], (code, i)
            cards[i] = cards[i].replace('</p></div>', f'</p><button class="buy" type="button" data-plan="{plan}">{L.BUY}</button></div>', 1)
        body = '<div class="card">'.join(cards)
        end = body.index('</div>\n</div>', body.rindex('<div class="card">')) + len('</div>\n</div>')
        body = body[:end] + f'\n<p class="muted">{L.BUYNOTE}</p>' + body[end:]
        body += '\n' + CHECKOUT % (js(PRICES), js(f'{b}thanks/'), "Paddle.Environment.set('sandbox');\n" if PADDLE_ENV == 'sandbox' else '', js(PADDLE_TOKEN))
    if path == 'thanks/':
        head = '<meta name="robots" content="noindex">\n'
        body += '\n' + THANKS % (js(L.THANKS), js(dict(zip(('monthly', 'yearly', 'lifetime'), L.PLANS))), js(LICENSE_URL))
    foot = (f'© 2026 Dmitriy Ussov · iTerminal · <a href="{b}terms/">{L.FOOT[0]}</a> · <a href="{b}refund/">{L.FOOT[1]}</a>'
            f' · <a href="{b}privacy/">{L.FOOT[2]}</a> · <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>')
    auto = AUTO % (repr(CODES).replace("'", '"'), f'"{SITE}"', f'"{code}"')
    return f'''<!doctype html>
<html lang="{L.HTML_LANG}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{b}{path}">
{head}{alts}{auto}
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
        assert len(L.NAV) == len(NAV_PAGES) and set(L.PAGES) == set(PAGES), c
        for p in PAGES:
            out = os.path.join(ROOT, base(c)[len(SITE):], p)
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, 'index.html'), 'w') as f:
                f.write(render(c, L, langs, p))
    print('built', len(langs), 'languages x', len(PAGES), 'pages')

if __name__ == '__main__':
    main()
