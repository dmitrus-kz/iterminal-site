HTML_LANG = 'it'
NAME = 'Italiano'
LANGUAGE = 'Lingua'
NAV = ['iTerminal', 'Prezzi', 'Termini', 'Rimborsi', 'Privacy', 'Assistenza']
FOOT = ['Termini', 'Politica di rimborso', 'Informativa sulla privacy']
NOTE = 'Questa traduzione è fornita solo a titolo informativo. Fa fede la <a href="@EN@">versione inglese</a>.'
PAGES = {}

PAGES[''] = ('iTerminal: SSH, SFTP e un terminale locale per Mac, iPhone e iPad', 'iTerminal è un client SSH e SFTP con terminale locale su Mac: pannelli, schermo diviso, chiavi SSH nel portachiavi, tmux, inoltro delle porte e sincronizzazione iCloud.', '''
<h1>iTerminal</h1>
<p class="muted">SSH, SFTP e un terminale locale per Mac, iPhone e iPad</p>
<p>iTerminal è un terminale per sviluppatori e amministratori di sistema. Collegati ai tuoi server via SSH, gestisci i loro file via SFTP e, su Mac, lavora anche in una shell locale nella stessa finestra, con pannelli e schermo diviso.</p>

<h2>Scrivi come in un editor</h2>
<p>In un terminale normale, correggere un errore all’inizio di un comando lungo vuol dire premere la freccia ancora e ancora. In iTerminal la riga di comando si comporta quasi come un campo di testo.</p>
<ul>
<li><b>Cursore con un clic.</b> Fai clic nel comando che stai scrivendo (su iPhone e iPad, toccalo) e il cursore si sposta lì. Funziona in bash, zsh, fish, Python e altri programmi con riga modificabile.</li>
<li><b>Elimina la selezione.</b> Seleziona una parte del comando e premi Backspace: tutta la selezione sparisce in un colpo.</li>
<li><b>Dettatura vocale.</b> Detta un comando o qualsiasi testo, correggilo se serve, poi inseriscilo o eseguilo subito. La voce viene riconosciuta sul dispositivo quando la lingua lo consente, altrimenti dal riconoscimento vocale di Apple. Il microfono è nella barra dei tasti su iPhone e iPad; sul Mac premi ⌥⌘V.</li>
<li><b>Suggerimenti dalla cronologia.</b> Mentre scrivi, iTerminal propone il resto del comando dalla cronologia di questo server: tocca il suggerimento o premi ⌘→.</li>
<li><b>Barra dei tasti su iPhone e iPad:</b> Esc, Tab, Ctrl, Alt, frecce, ^C e altre scorciatoie, simboli, snippet, incolla e una griglia completa di tasti.</li>
</ul>
<p class="muted">Tutto questo è nella versione gratuita.</p>

<h2>Assistente IA nel terminale</h2>
<ul>
<li><b>Spiega l’output.</b> Un errore criptico o un log lungo: un tocco e l’assistente spiega cosa è successo in base alle ultime schermate della sessione.</li>
<li><b>Suggerisce un comando.</b> Descrivi il compito a parole tue, per esempio «trova i 10 file più grandi in /var/log», e inserisci il comando suggerito nel terminale. Non parte nulla finché non premi Invio.</li>
<li><b>Apple Intelligence o Claude.</b> Sui dispositivi con Apple Intelligence le richieste vengono elaborate sul dispositivo. Altrimenti Claude funziona con la tua chiave API, direttamente dal tuo dispositivo ad Anthropic.</li>
<li><b>Agenti IA sul server.</b> Un host può avviare Claude Code o Codex subito dopo l’accesso. Con tmux l’agente continua a lavorare mentre sei disconnesso.</li>
</ul>
<p class="muted">L’assistente IA fa parte di iTerminal Pro; avviare gli agenti è gratuito.</p>

<h2>E inoltre in iTerminal</h2>
<ul>
<li><b>Sessioni che resistono</b>: integrazione con tmux e riconnessione automatica.</li>
<li><b>File manager SFTP</b> a due pannelli, trascinamento (anche dal Finder), editor di codice con evidenziazione della sintassi e anteprima rapida di immagini e PDF.</li>
<li><b>Un solo acquisto per iPhone, iPad e Mac</b>; host, snippet e chiavi si sincronizzano tramite iCloud.</li>
<li><b>Sessioni SSH in pannelli</b>, schermo diviso, invio dell’input a più server contemporaneamente.</li>
<li><b>Snippet, cronologia dei comandi</b>, ricerca nell’output, trigger, log delle sessioni e riproduzione istantanea.</li>
<li><b>Inoltro delle porte, jump host</b> (ProxyJump) e importazione di <code>~/.ssh/config</code>.</li>
<li><b>Terminale locale su Mac</b>: la tua shell di login (zsh, bash, fish) in un pannello, accanto alle sessioni SSH.</li>
<li><b>Chiavi SSH</b> (ed25519, RSA, ECDSA) nel portachiavi, protezione con Face ID / Touch ID, verifica degli host noti.</li>
<li>Temi, font (JetBrains Mono, Fira Code), 14 lingue.</li>
</ul>

<h2>Scarica iTerminal</h2>
<div class="cards">
<div class="card"><h3>iPhone e iPad</h3><p>Dall’App Store. Gratis per iniziare, Pro in abbonamento o con acquisto singolo.</p><p class="muted">Presto sull’App Store.</p></div>
<div class="card"><h3>Mac App Store</h3><p>Versione in sandbox, acquisti con il tuo Apple Account, condivisi con iPhone e iPad.</p><p class="muted">Presto sul Mac App Store.</p></div>
<div class="card"><h3>Mac, da questo sito</h3><p>Firmata e autenticata da Apple, con accesso completo al Mac nel terminale locale. Pro con chiave di licenza.</p><p class="muted">Download in arrivo.</p></div>
</div>
<p>Gratis fino a due sessioni contemporanee. <a href="@B@pricing/">Scopri cosa aggiunge Pro e quanto costa →</a></p>

<h2>Privacy</h2>
<p>Nessun account, nessuna analisi, nessun tracciamento. Server, password e chiavi restano sui tuoi dispositivi e nel tuo iCloud. <a href="@B@privacy/">Informativa sulla privacy</a></p>
''')

PAGES['pricing/'] = ('Prezzi di iTerminal', 'iTerminal è gratis per iniziare. iTerminal Pro: 2,99 $ al mese, 19,99 $ all’anno o 39,99 $ una tantum.', '''
<h1>Prezzi</h1>
<p class="muted">iTerminal è gratis per iniziare. Pro sblocca tutto.</p>

<div class="cards">
<div class="card"><h3>Gratis</h3><div class="price">$0</div><p class="muted">per sempre</p>
<ul><li>Fino a 2 sessioni contemporanee</li><li>SSH, SFTP, chiavi, host noti</li><li>Terminale locale su Mac</li><li>Fino a 5 snippet, temi integrati</li></ul></div>
<div class="card"><h3>Pro mensile</h3><div class="price">$2.99</div><p class="muted">al mese, rinnovo automatico</p></div>
<div class="card"><h3>Pro annuale</h3><div class="price">$19.99</div><p class="muted">all’anno, rinnovo automatico</p></div>
<div class="card"><h3>Pro a vita</h3><div class="price">$39.99</div><p class="muted">acquisto singolo, senza abbonamento</p></div>
</div>
<p class="muted">Prezzi in dollari USA. Prezzi locali e imposte (IVA, imposta sulle vendite) sono mostrati al pagamento e possono variare in base al paese.</p>

<h2>Cosa include Pro</h2>
<ul>
<li>Sessioni contemporanee illimitate</li>
<li>Schermo diviso: due terminali insieme</li>
<li>File manager a due pannelli e salvataggio dei file nell’editor di codice</li>
<li>Inoltro delle porte e jump host</li>
<li>Sincronizzazione iCloud di host, snippet e chiavi</li>
<li>Tutti i temi, i font e temi di colore personalizzati</li>
<li>Snippet illimitati</li>
<li>Invio dell’input a più server</li>
<li>Trigger: evidenzia e notifica in base all’output</li>
<li>Assistente IA: spiega l’output, suggerisce comandi</li>
<li>Layout salvati di pannelli e divisioni</li>
<li>Log delle sessioni e riproduzione istantanea</li>
<li>Gestore di password</li>
<li>Ogni nuova funzione Pro appena esce</li>
</ul>

<h2>Dove acquistare</h2>
<p><b>App Store (iPhone, iPad, Mac App Store):</b> acquisto nell’app. Apple gestisce pagamento, rinnovi e annullamento; un acquisto vale su tutti i tuoi dispositivi Apple con lo stesso Apple Account.</p>
<p><b>Versione Mac da questo sito:</b> acquista su questo sito e ricevi una chiave di licenza da inserire nell’app. Il nostro processo di ordine è gestito dal nostro rivenditore online Paddle.com. Paddle.com è il Merchant of Record per tutti gli ordini sul nostro sito. Paddle gestisce tutte le richieste dei clienti e i resi. Puoi annullare l’abbonamento in qualsiasi momento dal link nell’email della ricevuta; Pro resta attivo fino alla fine del periodo pagato.</p>
<p>Consulta i <a href="@B@terms/">Termini</a> e la <a href="@B@refund/">Politica di rimborso</a>. Domande: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['terms/'] = ('Termini di utilizzo di iTerminal', 'Termini di utilizzo e di licenza di iTerminal e iTerminal Pro.', '''
<h1>Termini di utilizzo</h1>
<p class="muted">iTerminal per Mac, iPhone e iPad · Ultimo aggiornamento: 12 dicembre 2026</p>

<p>Questi termini si applicano a iTerminal e iTerminal Pro («l’app»), realizzati da Dmitriy Ussov, sviluppatore individuale in Kazakistan, con il nome iTerminal («noi»). Scaricando, installando o usando l’app li accetti. Se non li accetti, non usare l’app.</p>

<h2>1. Versioni dell’App Store</h2>
<p>Se hai ottenuto l’app dall’App Store o dal Mac App Store, si applica il <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Contratto di licenza per l’utente finale delle applicazioni concesse in licenza</a> di Apple, insieme a questi termini dove non sono in contrasto con esso. Acquisti, rinnovi, annullamenti e rimborsi sono gestiti da Apple.</p>

<h2>2. Versione del sito e licenza</h2>
<p>Per la versione Mac scaricata da questo sito ti concediamo una licenza personale, non esclusiva e non trasferibile per installare e usare l’app sui Mac di tua proprietà o sotto il tuo controllo. La versione gratuita può essere usata senza chiave di licenza. Una chiave di licenza Pro sblocca le funzioni Pro per la persona che l’ha acquistata: nella versione Mac di questo sito, sui suoi Mac che hanno effettuato l’accesso al suo account iCloud e su un massimo di 5 suoi Mac che non hanno effettuato l’accesso a iCloud. Nelle versioni dell’App Store, chi l’ha acquistata ottiene Pro accedendo con l’email dell’acquisto. Non puoi rivendere, condividere pubblicamente, noleggiare o concedere in sublicenza le chiavi, né rimuovere o aggirare i controlli di licenza. L’app è concessa in licenza, non venduta; ci riserviamo tutti i diritti non espressamente concessi.</p>

<h2>3. Acquisti su questo sito</h2>
<p>Il nostro processo di ordine è gestito dal nostro rivenditore online Paddle.com. Paddle.com è il Merchant of Record per tutti gli ordini sul nostro sito. Paddle gestisce tutte le richieste dei clienti e i resi. Gli acquisti sul sito sono soggetti anche ai <a href="https://www.paddle.com/legal/checkout-buyer-terms">Termini per gli acquirenti di Paddle</a>. I prezzi sono mostrati al pagamento, comprese le imposte applicabili.</p>
<ul>
<li><b>Gli abbonamenti</b> (mensili o annuali) si rinnovano automaticamente alla fine di ogni periodo finché non vengono annullati. Puoi annullare in qualsiasi momento dal link nell’email della ricevuta o scrivendoci; Pro resta attivo fino alla fine del periodo pagato.</li>
<li><b>A vita</b> è un pagamento unico per Pro nella versione principale attuale e in tutti gli aggiornamenti che pubblichiamo per essa, finché offriamo l’app.</li>
<li>I rimborsi sono descritti nella <a href="@B@refund/">Politica di rimborso</a>.</li>
</ul>

<h2>4. Il tuo utilizzo</h2>
<p>iTerminal si collega ai server ed esegue i comandi che scegli tu. Sei responsabile di avere l’autorizzazione ad accedere ai server a cui ti colleghi, dei comandi che esegui e della sicurezza delle tue password e chiavi. Non usare l’app per violare la legge o accedere a sistemi senza autorizzazione.</p>

<h2>5. Servizi di terze parti</h2>
<p>Le funzioni facoltative usano servizi che controlli tu: iCloud (Apple) per la sincronizzazione e Anthropic se aggiungi la tua chiave API di Claude per l’assistente IA. Si applicano i loro termini. Consulta l’<a href="@B@privacy/">Informativa sulla privacy</a>.</p>

<h2>6. Aggiornamenti e modifiche</h2>
<p>Possiamo aggiornare l’app e modificare o aggiungere funzioni. Possiamo modificare questi termini; la versione in vigore è sempre su questa pagina, con la sua data. Se continui a usare l’app dopo una modifica, si applicano i nuovi termini.</p>

<h2>7. Nessuna garanzia</h2>
<p>L’app è fornita «così com’è» e «come disponibile», senza garanzie di alcun tipo, nei limiti consentiti dalla legge. Non garantiamo che funzioni senza errori o interruzioni. Fai sempre un backup dei dati importanti.</p>

<h2>8. Limitazione di responsabilità</h2>
<p>Nei limiti consentiti dalla legge, non siamo responsabili di danni indiretti o consequenziali, perdita di dati o mancati guadagni derivanti dall’uso dell’app, e la nostra responsabilità complessiva è limitata all’importo che hai pagato per l’app nei 12 mesi precedenti il reclamo. Nulla in questi termini limita i diritti che hai come consumatore e che la legge non consente di limitare.</p>

<h2>9. Cessazione</h2>
<p>La tua licenza cessa se violi questi termini. Puoi smettere di usare l’app in qualsiasi momento eliminandola.</p>

<h2>10. Legge applicabile e contatti</h2>
<p>Questi termini sono regolati dalle leggi della Repubblica del Kazakistan, fatte salve le norme inderogabili a tutela dei consumatori del tuo paese. Domande: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['refund/'] = ('Politica di rimborso di iTerminal', 'Rimborsi di iTerminal Pro: 14 giorni per gli ordini sul sito; acquisti App Store tramite Apple.', '''
<h1>Politica di rimborso</h1>
<p class="muted">iTerminal Pro · Ultimo aggiornamento: 1 dicembre 2026</p>

<h2>Acquisti su questo sito (versione Mac)</h2>
<p>Se iTerminal Pro non fa per te, puoi ottenere un <b>rimborso completo entro 14 giorni</b> dall’acquisto, senza dover dare spiegazioni. Vale per il primo pagamento di un abbonamento mensile o annuale e per l’acquisto a vita. I pagamenti di rinnovo possono essere rimborsati entro 14 giorni dal rinnovo se non hai usato Pro da allora.</p>
<p>Per chiedere un rimborso, rispondi all’email della ricevuta di Paddle, usa il link al suo interno o scrivi a <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> dall’indirizzo con cui hai acquistato. Il nostro processo di ordine è gestito dal nostro rivenditore online Paddle.com, Merchant of Record per tutti gli ordini sul nostro sito, che effettua il rimborso sul metodo di pagamento originale. Dopo un rimborso la chiave di licenza smette di funzionare.</p>
<p>L’annullamento di un abbonamento ferma i rinnovi futuri; Pro resta attivo fino alla fine del periodo già pagato.</p>

<h2>Acquisti sull’App Store</h2>
<p>Apple gestisce pagamenti e rimborsi degli acquisti effettuati nell’app su iPhone, iPad o Mac App Store. Chiedi il rimborso ad Apple su <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Non possiamo rimborsare direttamente gli acquisti dell’App Store.</p>

<p>Domande: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['privacy/'] = ('Informativa sulla privacy di iTerminal', 'iTerminal non raccoglie dati: nessun account, nessuna analisi, nessun tracciamento.', '''
<h1>Informativa sulla privacy</h1>
<p class="muted">iTerminal per iPhone, iPad e Mac · Ultimo aggiornamento: 10 dicembre 2026</p>
<p>iTerminal è un client SSH e SFTP. È progettato perché i tuoi dati restino sui tuoi dispositivi.</p>
<p><b>Cosa raccogliamo:</b> nessun dato personale. iTerminal non ha servizi di analisi, pubblicità, tracciamento né account. L’app contatta il server dello sviluppatore solo per verificare una licenza Pro acquistata su questo sito e, nella versione per Mac di questo sito, per cercare aggiornamenti. Il server non conserva indirizzi IP.</p>
<p><b>Cosa resta sul dispositivo:</b> i server che aggiungi, le impronte dei server attendibili e le impostazioni sono salvati nel database dell’app. Password e chiavi private sono salvate nel portachiavi. Cronologia dei comandi, note sui server, log delle sessioni e la chiave API di Claude (se ne aggiungi una) restano sul dispositivo; la chiave è conservata nel portachiavi.</p>
<p><b>Sincronizzazione iCloud facoltativa (iTerminal Pro):</b> se la attivi, server, snippet, nomi delle chiavi e impronte attendibili sono salvati nel tuo database iCloud privato (Apple CloudKit). Password e chiavi vanno nel Portachiavi iCloud, con crittografia end-to-end, solo se attivi anche questa opzione. Lo sviluppatore non ha accesso ai tuoi dati iCloud.</p>
<p><b>Connessioni di rete:</b> l’app si collega solo ai server che inserisci, direttamente dal tuo dispositivo, e ad Anthropic solo se usi l’assistente IA con la tua chiave API di Claude.</p>
<p><b>Aggiornamenti e download (versione per Mac di questo sito):</b> circa una volta al giorno l’app chiede al nostro server su Cloudflare l’elenco delle versioni pubblicato su questo sito (ospitato su GitHub Pages) e scarica una nuova versione solo se accetti o hai attivato l’installazione automatica. La richiesta contiene solo il nome e la versione dell’app. Il server conta questi controlli per giorno e versione dell’app, per sapere all’incirca quante copie sono in uso. Quando scarichi l’app da questo sito, lo stesso server conta il download (la data e il nome del file) e ti porta al file. Non viene conservato nient’altro: né indirizzo IP né identificatore. Cloudflare e GitHub, come qualsiasi hosting, vedono il tuo indirizzo IP. Puoi disattivare il controllo degli aggiornamenti in Impostazioni → Info.</p>
<p><b>Assistente IA (facoltativo, iTerminal Pro):</b> con Apple Intelligence le richieste sono elaborate sul dispositivo. Se aggiungi la tua chiave API di Claude, l’output del terminale o l’attività su cui chiedi aiuto viene inviato dal tuo dispositivo direttamente ad Anthropic, con il tuo account Anthropic, solo quando usi l’assistente. Anthropic tratta questi dati secondo la propria <a href="https://www.anthropic.com/legal/privacy">informativa sulla privacy</a>. Lo sviluppatore non riceve nulla.</p>
<p><b>Claude Code e «Chiedi in Claude» (facoltativi):</b> se scegli Claude Code, la richiesta e l’output del terminale che le serve vanno al programma Claude Code sul tuo server (o sul tuo Mac, nella versione di questo sito), che li invia ad Anthropic con il tuo account Claude. «Chiedi in Claude» ti mostra prima la richiesta da controllare e modificare, poi la copia e apre l’app Claude o claude.ai: nulla lascia il tuo dispositivo finché non la incolli lì e premi Invia. L’output del terminale non viene mai inserito in un link.</p>
<p><b>Acquisti sull’App Store:</b> Apple elabora abbonamenti e acquisti. Lo sviluppatore non riceve dati di pagamento né informazioni personali.</p>
<p><b>Acquisti su questo sito (versione Mac):</b> gli ordini sono elaborati dal nostro rivenditore Paddle.com, il Merchant of Record, secondo l’<a href="https://www.paddle.com/legal/privacy">informativa sulla privacy di Paddle</a>. Paddle raccoglie i tuoi dati di pagamento; noi non li vediamo mai. Paddle ci comunica ciò che serve per fornire e assistere la tua licenza: nome, indirizzo email, paese, cosa hai acquistato e la chiave di licenza. Li usiamo solo per questo e per rispondere alle tue richieste di assistenza. L’app invia la chiave di licenza e un codice anonimo (un hash unidirezionale del tuo identificatore utente iCloud o, su un Mac che non ha effettuato l’accesso a iCloud, di un identificatore hardware) al nostro server delle licenze su Cloudflare. Il server verifica la chiave con Paddle e conserva questi codici insieme al numero d’ordine, per sapere con quale account iCloud e su quali Mac l’acquisto è in uso; non vengono inviati altri dati. La chiave viene inoltre conservata nel tuo iCloud, così gli altri tuoi dispositivi ottengono Pro.</p>
<p><b>Accesso a Pro nelle versioni App Store (facoltativo):</b> se hai acquistato Pro su questo sito, puoi accedervi nelle versioni per iPhone, iPad e Mac App Store con l’email del tuo acquisto. L’app invia quell’email al nostro server delle licenze su Cloudflare, che cerca il tuo acquisto presso Paddle e ti invia un codice monouso tramite il servizio email Resend (secondo l’<a href="https://resend.com/legal/privacy-policy">informativa sulla privacy di Resend</a>). Il server non conserva copie dell’email: solo un hash unidirezionale, con gli orari dei codici dell’ultimo giorno, per limitare il numero di email inviate. Dopo l’inserimento del codice, il server conserva il codice anonimo del tuo account iCloud (o del dispositivo, senza iCloud) con il numero d’ordine, come descritto sopra. Gli indirizzi IP servono solo a limitare le richieste e non vengono conservati.</p>
<p><b>Terminale locale su Mac:</b> comandi e output restano sul tuo Mac e l’app non li invia mai da nessuna parte.</p>
<p><b>Minori:</b> l’app non raccoglie consapevolmente informazioni da nessuno, minori compresi.</p>
<p><b>Eliminazione dei dati:</b> elimina host e chiavi nell’app, oppure elimina l’app per rimuovere tutto dal dispositivo. I dati nel tuo iCloud possono essere rimossi nelle impostazioni di sincronizzazione dell’app o nelle impostazioni di iCloud.</p>
<p><b>Modifiche e contatti:</b> se questa informativa cambia, la nuova versione sarà pubblicata su questa pagina. Domande: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['support/'] = ('Assistenza iTerminal', 'Aiuto e contatti per iTerminal su Mac, iPhone e iPad.', '''
<h1>Assistenza</h1>
<p class="muted">iTerminal per iPhone, iPad e Mac</p>
<p>Scrivi a <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>. Indica dispositivo, versione del sistema e versione di iTerminal (Impostazioni → Info) e cosa hai provato. Non inviare mai password o chiavi private.</p>
<p>L’app ha un aiuto integrato in tutte le lingue supportate: su iPhone e iPad in Impostazioni → Aiuto, su Mac nel menu Aiuto (⌘?).</p>
<h2>Domande frequenti</h2>
<p><b>La sessione si disconnette quando cambio app su iPhone.</b> iOS sospende presto le app in background e il server chiude la connessione. Quando torni, iTerminal si riconnette. Attiva «Avvia in tmux» nelle impostazioni dell’host per far continuare i tuoi programmi.</p>
<p><b>Il server rifiuta la mia chiave RSA.</b> Le nuove versioni di OpenSSH disattivano le vecchie firme ssh-rsa. Crea una chiave ed25519 in Chiavi e aggiungila al server.</p>
<p><b>Come annullo un abbonamento?</b> App Store: in Impostazioni → il tuo nome → Abbonamenti su iPhone o iPad, oppure nell’app App Store su Mac. Sito (versione Mac): dal link nell’email della ricevuta di Paddle, oppure scrivici.</p>
<p><b>Come ottengo un rimborso?</b> Consulta la <a href="@B@refund/">Politica di rimborso</a>.</p>
<p><b>Come ripristino un acquisto?</b> Apri iTerminal Pro nelle impostazioni e tocca «Ripristina acquisti», con lo stesso Apple Account. Versione da questo sito (Mac): incolla la chiave di licenza o il numero d’ordine in Impostazioni → iTerminal Pro.</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Scarica per Mac'
DOWNLOAD_NOTE = 'Versione {v} · macOS 15 o versioni successive · Apple Silicon e Intel'
BUY = 'Acquista'
BUYNOTE = 'Questi pulsanti sono per la versione Mac di questo sito. Su iPhone, iPad e nel Mac App Store acquista dall’app. Il Pro acquistato qui funziona anche in quelle versioni: nell’app tocca «Hai già iTerminal Pro? Accedi» e inserisci l’email del tuo acquisto.'
PLANS = ['Mensile', 'Annuale', 'A vita']
THANKS = {
    'loading': 'Recupero della chiave di licenza…',
    'pending': 'Il pagamento è ancora in fase di conferma. Nuovo tentativo tra pochi secondi…',
    'key': 'La tua chiave di licenza',
    'copy': 'Copia chiave',
    'copied': 'Copiata',
    'open': 'Apri in iTerminal',
    'plan': 'Piano',
    'how': 'Fai clic su «Apri in iTerminal» oppure incolla la chiave in iTerminal → Impostazioni → iTerminal Pro. Conserva la chiave e il numero d’ordine {txn}: con uno dei due puoi riattivare Pro.',
    'sub': 'L’abbonamento si rinnova automaticamente. Puoi annullarlo in qualsiasi momento dal link nell’email di ricevuta di Paddle; Pro resta attivo fino alla fine del periodo pagato.',
    'noorder': 'Questo link non contiene il numero d’ordine. Se hai già pagato, scrivici allegando l’email di ricevuta.',
    'error': 'Non è stato possibile ottenere la chiave in questo momento. Il pagamento è al sicuro: scrivi a iterminal@usov.kz con il numero d’ordine {txn} e ti invieremo la chiave.',
}

PAGES['thanks/'] = ('Grazie per aver acquistato iTerminal Pro', 'La tua chiave di licenza di iTerminal Pro.', '''
<h1>Grazie!</h1>
<p class="muted">Il tuo acquisto di iTerminal Pro</p>
<div id="license" class="note"><noscript>Attiva JavaScript per vedere la chiave di licenza, oppure scrivi a iterminal@usov.kz.</noscript></div>
''')
