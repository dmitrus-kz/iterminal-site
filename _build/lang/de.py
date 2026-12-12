HTML_LANG = 'de'
NAME = 'Deutsch'
LANGUAGE = 'Sprache'
NAV = ['iTerminal', 'Preise', 'Bedingungen', 'Erstattung', 'Datenschutz', 'Support']
FOOT = ['Nutzungsbedingungen', 'Erstattungsrichtlinie', 'Datenschutzerklärung']
NOTE = 'Diese Übersetzung dient nur der Information. Rechtlich verbindlich ist die <a href="@EN@">englische Fassung</a>.'
PAGES = {}

PAGES[''] = ('iTerminal – SSH, SFTP und ein lokales Terminal für Mac, iPhone und iPad', 'iTerminal ist ein SSH- und SFTP-Client mit lokalem Terminal auf dem Mac: Tabs, geteilter Bildschirm, SSH-Schlüssel im Schlüsselbund, tmux, Portweiterleitung und iCloud-Synchronisierung.', '''
<h1>iTerminal</h1>
<p class="muted">SSH, SFTP und ein lokales Terminal für Mac, iPhone und iPad</p>
<p>iTerminal ist ein Terminal für Entwickler und Systemadministratoren. Verbinde dich per SSH mit deinen Servern, verwalte ihre Dateien per SFTP und arbeite auf dem Mac im selben Fenster auch in einer lokalen Shell – mit Tabs und geteiltem Bildschirm.</p>

<h2>Tippen wie im Editor</h2>
<p>Im normalen Terminal heißt ein Tippfehler am Anfang eines langen Befehls: immer wieder die Pfeiltaste drücken. In iTerminal verhält sich die Befehlszeile fast wie ein Textfeld.</p>
<ul>
<li><b>Cursor per Klick.</b> Klicke in den Befehl, den du gerade tippst (auf iPhone und iPad: tippe darauf), und der Cursor springt dorthin. Funktioniert in bash, zsh, fish, Python und anderen Programmen mit bearbeitbarer Zeile.</li>
<li><b>Auswahl löschen.</b> Markiere einen Teil des Befehls und drücke die Rücktaste: Die ganze Auswahl verschwindet auf einmal.</li>
<li><b>Diktieren.</b> Sprich einen Befehl oder beliebigen Text, korrigiere ihn bei Bedarf und füge ihn ein oder führe ihn sofort aus. Gesprochenes wird auf dem Gerät erkannt, wenn die Sprache es zulässt, sonst von Apples Spracherkennung. Das Mikrofon liegt auf der Tastenleiste von iPhone und iPad, auf dem Mac drückst du ⌥⌘V.</li>
<li><b>Vorschläge aus dem Verlauf.</b> Beim Tippen schlägt iTerminal den Rest des Befehls aus dem Verlauf dieses Servers vor: Tippe auf den Vorschlag oder drücke ⌘→.</li>
<li><b>Tastenleiste auf iPhone und iPad:</b> Esc, Tab, Ctrl, Alt, Pfeile, ^C und andere Kürzel, Sonderzeichen, Snippets, Einfügen und ein vollständiges Tastenraster.</li>
</ul>
<p class="muted">All das gibt es in der kostenlosen Version.</p>

<h2>KI-Assistent im Terminal</h2>
<ul>
<li><b>Erklärt die Ausgabe.</b> Eine rätselhafte Fehlermeldung oder ein langes Log: ein Tipp, und der Assistent erklärt anhand der letzten Bildschirme der Sitzung, was passiert ist.</li>
<li><b>Schlägt Befehle vor.</b> Beschreibe die Aufgabe in deinen Worten, etwa „finde die 10 größten Dateien in /var/log“, und füge den vorgeschlagenen Befehl ins Terminal ein. Nichts läuft, bevor du Enter drückst.</li>
<li><b>Apple Intelligence oder Claude.</b> Auf Geräten mit Apple Intelligence werden Anfragen auf dem Gerät verarbeitet. Sonst arbeitet Claude mit deinem eigenen API-Schlüssel, direkt von deinem Gerät zu Anthropic.</li>
<li><b>KI-Agenten auf dem Server.</b> Ein Host kann Claude Code oder Codex direkt nach der Anmeldung starten. Mit tmux arbeitet der Agent weiter, während du getrennt bist.</li>
</ul>
<p class="muted">Der KI-Assistent gehört zu iTerminal Pro, Agenten zu starten ist kostenlos.</p>

<h2>Außerdem in iTerminal</h2>
<ul>
<li><b>Sitzungen, die bleiben</b>: tmux-Integration und automatische Wiederverbindung.</li>
<li><b>SFTP-Dateimanager</b> mit zwei Spalten, Drag &amp; Drop (auch aus dem Finder), Code-Editor mit Syntaxhervorhebung und Schnellvorschau für Bilder und PDFs.</li>
<li><b>Ein Kauf für iPhone, iPad und Mac</b>, Hosts, Snippets und Schlüssel werden über iCloud synchronisiert.</li>
<li><b>SSH-Sitzungen in Tabs</b>, geteilter Bildschirm, gleichzeitige Eingabe auf mehreren Servern.</li>
<li><b>Snippets, Befehlsverlauf</b>, Suche in der Ausgabe, Trigger, Sitzungsprotokolle und Sofortwiedergabe.</li>
<li><b>Portweiterleitung, Jump-Hosts</b> (ProxyJump) und Import von <code>~/.ssh/config</code>.</li>
<li><b>Lokales Terminal auf dem Mac</b>: deine eigene Login-Shell (zsh, bash, fish) in einem Tab neben deinen SSH-Sitzungen.</li>
<li><b>SSH-Schlüssel</b> (ed25519, RSA, ECDSA) im Schlüsselbund, Schutz mit Face ID / Touch ID, Prüfung bekannter Hosts.</li>
<li>Themes, Schriften (JetBrains Mono, Fira Code), 14 Sprachen.</li>
</ul>

<h2>iTerminal laden</h2>
<div class="cards">
<div class="card"><h3>iPhone und iPad</h3><p>Im App Store. Kostenlos zum Start, Pro im Abo oder als Einmalkauf.</p><p class="muted">Bald im App Store.</p></div>
<div class="card"><h3>Mac App Store</h3><p>Version in der Sandbox, Käufe über deinen Apple Account, gemeinsam mit iPhone und iPad.</p><p class="muted">Bald im Mac App Store.</p></div>
<div class="card"><h3>Mac, von dieser Website</h3><p>Von Apple signiert und notariell beglaubigt, im lokalen Terminal voller Zugriff auf deinen Mac. Pro mit Lizenzschlüssel.</p><p class="muted">Download in Kürze.</p></div>
</div>
<p>Kostenlos mit bis zu zwei Sitzungen gleichzeitig. <a href="@B@pricing/">Was Pro bietet und was es kostet →</a></p>

<h2>Datenschutz</h2>
<p>Keine Konten, keine Analyse, kein Tracking. Deine Server, Passwörter und Schlüssel bleiben auf deinen Geräten und in deiner eigenen iCloud. <a href="@B@privacy/">Datenschutzerklärung</a></p>
''')

PAGES['pricing/'] = ('iTerminal Preise', 'iTerminal ist kostenlos zum Start. iTerminal Pro: 2,99 $ im Monat, 19,99 $ im Jahr oder einmalig 39,99 $.', '''
<h1>Preise</h1>
<p class="muted">iTerminal ist kostenlos zum Start. Pro schaltet alles frei.</p>

<div class="cards">
<div class="card"><h3>Kostenlos</h3><div class="price">$0</div><p class="muted">für immer</p>
<ul><li>Bis zu 2 Sitzungen gleichzeitig</li><li>SSH, SFTP, Schlüssel, bekannte Hosts</li><li>Lokales Terminal auf dem Mac</li><li>Bis zu 5 Snippets, integrierte Themes</li></ul></div>
<div class="card"><h3>Pro monatlich</h3><div class="price">$2.99</div><p class="muted">pro Monat, verlängert sich automatisch</p></div>
<div class="card"><h3>Pro jährlich</h3><div class="price">$19.99</div><p class="muted">pro Jahr, verlängert sich automatisch</p></div>
<div class="card"><h3>Pro dauerhaft</h3><div class="price">$39.99</div><p class="muted">Einmalkauf, kein Abo</p></div>
</div>
<p class="muted">Preise in US-Dollar. Lokale Preise und Steuern (MwSt., Umsatzsteuer) werden beim Bezahlen angezeigt und können je nach Land abweichen.</p>

<h2>Was Pro enthält</h2>
<ul>
<li>Unbegrenzt viele gleichzeitige Sitzungen</li>
<li>Geteilter Bildschirm: zwei Terminals gleichzeitig</li>
<li>Dateimanager mit zwei Spalten und Speichern von Dateien im Code-Editor</li>
<li>Portweiterleitung und Jump-Hosts</li>
<li>iCloud-Synchronisierung von Hosts, Snippets und Schlüsseln</li>
<li>Alle Themes, Schriften und eigene Farbthemes</li>
<li>Unbegrenzt viele Snippets</li>
<li>Gleichzeitige Eingabe auf mehreren Servern</li>
<li>Trigger: Hervorheben und Benachrichtigen bei Ausgaben</li>
<li>KI-Assistent: Ausgaben erklären, Befehle vorschlagen</li>
<li>Gespeicherte Anordnungen von Tabs und Teilungen</li>
<li>Sitzungsprotokolle und Sofortwiedergabe</li>
<li>Passwortmanager</li>
<li>Jede neue Pro-Funktion, sobald sie erscheint</li>
</ul>

<h2>Wo kaufen</h2>
<p><b>App Store (iPhone, iPad, Mac App Store):</b> Kauf in der App. Apple übernimmt Zahlung, Verlängerung und Kündigung; ein Kauf gilt auf allen deinen Apple-Geräten mit demselben Apple Account.</p>
<p><b>Mac-Version von dieser Website:</b> Kauf auf dieser Website, du erhältst einen Lizenzschlüssel, den du in der App eingibst. Unser Bestellvorgang wird von unserem Online-Händler Paddle.com abgewickelt. Paddle.com ist der Merchant of Record für alle Bestellungen auf unserer Website. Paddle beantwortet alle Kundenanfragen und wickelt Rückgaben ab. Abos kannst du jederzeit über den Link in deiner Quittungs-E-Mail kündigen; Pro bleibt bis zum Ende des bezahlten Zeitraums aktiv.</p>
<p>Siehe <a href="@B@terms/">Nutzungsbedingungen</a> und <a href="@B@refund/">Erstattungsrichtlinie</a>. Fragen: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['terms/'] = ('iTerminal Nutzungsbedingungen', 'Nutzungs- und Lizenzbedingungen für iTerminal und iTerminal Pro.', '''
<h1>Nutzungsbedingungen</h1>
<p class="muted">iTerminal für Mac, iPhone und iPad · Zuletzt aktualisiert: 12. Dezember 2026</p>

<p>Diese Bedingungen gelten für iTerminal und iTerminal Pro („die App“), entwickelt von Dmitriy Ussov, einem Einzelentwickler in Kasachstan, unter dem Namen iTerminal („wir“). Indem du die App herunterlädst, installierst oder nutzt, stimmst du ihnen zu. Wenn du nicht zustimmst, nutze die App nicht.</p>

<h2>1. Versionen aus dem App Store</h2>
<p>Wenn du die App aus dem App Store oder dem Mac App Store hast, gilt Apples <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Endbenutzer-Lizenzvertrag für lizenzierte Apps</a>, zusammen mit diesen Bedingungen, soweit sie ihm nicht widersprechen. Käufe, Verlängerungen, Kündigungen und Erstattungen wickelt Apple ab.</p>

<h2>2. Website-Version und Lizenz</h2>
<p>Für die von dieser Website geladene Mac-Version gewähren wir dir eine persönliche, nicht ausschließliche, nicht übertragbare Lizenz, die App auf Macs zu installieren und zu nutzen, die dir gehören oder die du verwaltest. Die kostenlose Version kann ohne Lizenzschlüssel genutzt werden. Ein Pro-Lizenzschlüssel schaltet Pro-Funktionen für die Person frei, die ihn gekauft hat: in der Mac-Version von dieser Website, auf ihren Macs, die bei ihrem eigenen iCloud-Account angemeldet sind, und auf bis zu 5 ihrer eigenen Macs, die nicht bei iCloud angemeldet sind. In den App Store-Versionen erhält die Person, die ihn gekauft hat, Pro, indem sie sich dort mit der E-Mail-Adresse des Kaufs anmeldet. Du darfst Lizenzschlüssel nicht weiterverkaufen, öffentlich teilen, vermieten oder unterlizenzieren und keine Lizenzprüfungen entfernen oder umgehen. Die App wird lizenziert, nicht verkauft; alle nicht ausdrücklich eingeräumten Rechte bleiben bei uns.</p>

<h2>3. Käufe auf dieser Website</h2>
<p>Unser Bestellvorgang wird von unserem Online-Händler Paddle.com abgewickelt. Paddle.com ist der Merchant of Record für alle Bestellungen auf unserer Website. Paddle beantwortet alle Kundenanfragen und wickelt Rückgaben ab. Für Käufe auf der Website gelten außerdem die <a href="https://www.paddle.com/legal/checkout-buyer-terms">Käuferbedingungen von Paddle</a>. Die Preise werden beim Bezahlen einschließlich anfallender Steuern angezeigt.</p>
<ul>
<li><b>Abos</b> (monatlich oder jährlich) verlängern sich am Ende jedes Zeitraums automatisch, bis sie gekündigt werden. Du kannst jederzeit über den Link in deiner Quittungs-E-Mail oder per Nachricht an uns kündigen; Pro bleibt bis zum Ende des bezahlten Zeitraums aktiv.</li>
<li><b>Dauerhaft</b> ist eine Einmalzahlung für Pro in der aktuellen Hauptversion und allen Updates, die wir dafür veröffentlichen, solange wir die App anbieten.</li>
<li>Erstattungen sind in der <a href="@B@refund/">Erstattungsrichtlinie</a> beschrieben.</li>
</ul>

<h2>4. Deine Nutzung</h2>
<p>iTerminal verbindet sich mit Servern und führt Befehle aus, die du wählst. Du bist dafür verantwortlich, dass du auf die Server zugreifen darfst, mit denen du dich verbindest, für die Befehle, die du ausführst, und dafür, deine Passwörter und Schlüssel sicher aufzubewahren. Nutze die App nicht, um gegen Gesetze zu verstoßen oder ohne Berechtigung auf Systeme zuzugreifen.</p>

<h2>5. Dienste Dritter</h2>
<p>Optionale Funktionen nutzen Dienste, die du selbst kontrollierst: iCloud (Apple) zur Synchronisierung und Anthropic, wenn du für den KI-Assistenten deinen eigenen Claude-API-Schlüssel hinzufügst. Für sie gelten deren eigene Bedingungen. Siehe <a href="@B@privacy/">Datenschutzerklärung</a>.</p>

<h2>6. Updates und Änderungen</h2>
<p>Wir können die App aktualisieren und Funktionen ändern oder hinzufügen. Wir können diese Bedingungen ändern; die aktuelle Fassung steht immer mit Datum auf dieser Seite. Wenn du die App nach einer Änderung weiter nutzt, gelten die neuen Bedingungen.</p>

<h2>7. Keine Gewährleistung</h2>
<p>Die App wird, soweit gesetzlich zulässig, „wie besehen“ und „wie verfügbar“ ohne jegliche Gewährleistung bereitgestellt. Wir garantieren nicht, dass sie fehlerfrei oder ununterbrochen funktioniert. Erstelle immer Sicherungskopien wichtiger Daten.</p>

<h2>8. Haftungsbeschränkung</h2>
<p>Soweit gesetzlich zulässig, haften wir nicht für indirekte Schäden oder Folgeschäden, Datenverlust oder entgangenen Gewinn aus der Nutzung der App, und unsere Gesamthaftung ist auf den Betrag begrenzt, den du in den 12 Monaten vor dem Anspruch für die App bezahlt hast. Nichts in diesen Bedingungen schränkt Verbraucherrechte ein, die gesetzlich nicht eingeschränkt werden können.</p>

<h2>9. Beendigung</h2>
<p>Deine Lizenz endet, wenn du gegen diese Bedingungen verstößt. Du kannst die Nutzung jederzeit beenden, indem du die App löschst.</p>

<h2>10. Recht und Kontakt</h2>
<p>Diese Bedingungen unterliegen dem Recht der Republik Kasachstan, unbeschadet zwingender Verbraucherschutzvorschriften deines Landes. Fragen: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['refund/'] = ('iTerminal Erstattungsrichtlinie', 'Erstattungen für iTerminal Pro: 14 Tage für Website-Bestellungen; App-Store-Käufe über Apple.', '''
<h1>Erstattungsrichtlinie</h1>
<p class="muted">iTerminal Pro · Zuletzt aktualisiert: 1. Dezember 2026</p>

<h2>Käufe auf dieser Website (Mac-Version)</h2>
<p>Wenn iTerminal Pro nicht zu dir passt, erhältst du innerhalb von <b>14 Tagen nach dem Kauf eine volle Erstattung</b>, ohne Angabe von Gründen. Das gilt für die erste Zahlung eines Monats- oder Jahresabos und für den dauerhaften Kauf. Verlängerungszahlungen können innerhalb von 14 Tagen nach der Verlängerung erstattet werden, wenn du Pro seitdem nicht genutzt hast.</p>
<p>Um eine Erstattung anzufordern, antworte auf deine Quittungs-E-Mail von Paddle, nutze den Link darin oder schreibe an <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> von der E-Mail-Adresse, mit der du gekauft hast. Unser Bestellvorgang wird von unserem Online-Händler Paddle.com abgewickelt, dem Merchant of Record für alle Bestellungen auf unserer Website, der die Erstattung auf deine ursprüngliche Zahlungsmethode vornimmt. Nach einer Erstattung funktioniert der Lizenzschlüssel nicht mehr.</p>
<p>Die Kündigung eines Abos stoppt künftige Verlängerungen; Pro bleibt bis zum Ende des bereits bezahlten Zeitraums aktiv.</p>

<h2>Käufe im App Store</h2>
<p>Apple wickelt Zahlungen und Erstattungen für Käufe in der App auf iPhone, iPad und im Mac App Store ab. Eine Erstattung kannst du bei Apple unter <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> anfordern. Für App-Store-Käufe können wir selbst keine Erstattungen vornehmen.</p>

<p>Fragen: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['privacy/'] = ('iTerminal Datenschutzerklärung', 'iTerminal sammelt keine Daten: keine Konten, keine Analyse, kein Tracking.', '''
<h1>Datenschutzerklärung</h1>
<p class="muted">iTerminal für iPhone, iPad und Mac · Zuletzt aktualisiert: 10. Dezember 2026</p>
<p>iTerminal ist ein SSH- und SFTP-Client. Er ist so gebaut, dass deine Daten auf deinen Geräten bleiben.</p>
<p><b>Was wir erheben:</b> keine personenbezogenen Daten. iTerminal hat keine Analysedienste, keine Werbung, kein Tracking und keine Konten. Mit dem Server des Entwicklers verbindet sich die App nur, um eine auf dieser Website gekaufte Pro-Lizenz zu prüfen und, in der Mac-Version von dieser Website, um nach Updates zu suchen. Der Server speichert keine IP-Adressen.</p>
<p><b>Was auf deinem Gerät bleibt:</b> die Server, die du hinzufügst, vertrauenswürdige Server-Fingerabdrücke und Einstellungen werden in der Datenbank der App gespeichert. Passwörter und private Schlüssel werden im Schlüsselbund gespeichert. Befehlsverlauf, Server-Notizen, Sitzungsprotokolle und der Claude-API-Schlüssel (falls du einen hinzufügst) bleiben auf dem Gerät; der Schlüssel liegt im Schlüsselbund.</p>
<p><b>Optionale iCloud-Synchronisierung (iTerminal Pro):</b> wenn du sie einschaltest, werden deine Server, Snippets, Schlüsselnamen und vertrauenswürdigen Fingerabdrücke in deiner privaten iCloud-Datenbank (Apple CloudKit) gespeichert. Passwörter und Schlüssel gelangen nur dann Ende-zu-Ende-verschlüsselt in den iCloud-Schlüsselbund, wenn du auch das einschaltest. Der Entwickler hat keinen Zugriff auf deine iCloud-Daten.</p>
<p><b>Netzwerkverbindungen:</b> die App verbindet sich nur mit den Servern, die du eingibst, direkt von deinem Gerät aus, und mit Anthropic nur, wenn du den KI-Assistenten mit deinem eigenen Claude-API-Schlüssel nutzt.</p>
<p><b>Updates und Downloads (Mac-Version von dieser Website):</b> Etwa einmal am Tag fragt die App bei unserem Server auf Cloudflare die auf dieser Website (gehostet auf GitHub Pages) veröffentlichte Versionsliste ab und lädt eine neue Version nur herunter, wenn Sie zustimmen oder die automatische Installation eingeschaltet haben. Die Anfrage enthält nur den Namen und die Version der App. Der Server zählt diese Abfragen pro Tag und App-Version, um ungefähr zu wissen, wie viele Kopien genutzt werden. Wenn Sie die App von dieser Website laden, zählt derselbe Server den Download (Datum und Dateiname) und leitet Sie zur Datei weiter. Sonst wird nichts gespeichert: keine IP-Adresse, keine Kennung. Cloudflare und GitHub sehen, wie jeder Webhoster, Ihre IP-Adresse. Die Suche nach Updates lässt sich unter Einstellungen → Über ausschalten.</p>
<p><b>KI-Assistent (optional, iTerminal Pro):</b> mit Apple Intelligence werden Anfragen auf deinem Gerät verarbeitet. Wenn du deinen eigenen Claude-API-Schlüssel hinzufügst, werden die Terminalausgabe oder die Aufgabe, nach der du fragst, von deinem Gerät direkt an Anthropic gesendet, unter deinem Anthropic-Konto und nur, wenn du den Assistenten nutzt. Anthropic verarbeitet diese Daten gemäß seiner eigenen <a href="https://www.anthropic.com/legal/privacy">Datenschutzerklärung</a>. Der Entwickler erhält nichts.</p>
<p><b>Claude Code und „In Claude fragen“ (optional):</b> Wenn Sie Claude Code wählen, gehen die Anfrage und die dafür nötige Terminalausgabe an das Programm Claude Code auf Ihrem Server (oder auf Ihrem Mac, in der Version von dieser Website), das sie unter Ihrem eigenen Claude-Konto an Anthropic sendet. „In Claude fragen“ zeigt Ihnen die Anfrage zuerst zum Prüfen und Bearbeiten, kopiert sie dann und öffnet die Claude-App oder claude.ai: Nichts verlässt Ihr Gerät, bevor Sie sie dort einfügen und auf Senden tippen. Terminalausgabe wird nie in einen Link gepackt.</p>
<p><b>Käufe im App Store:</b> Apple wickelt Abos und Käufe ab. Der Entwickler erhält keine Zahlungsdaten und keine persönlichen Informationen.</p>
<p><b>Käufe auf dieser Website (Mac-Version):</b> Bestellungen werden von unserem Händler Paddle.com, dem Merchant of Record, gemäß der <a href="https://www.paddle.com/legal/privacy">Datenschutzerklärung von Paddle</a> abgewickelt. Paddle erhebt deine Zahlungsdaten; wir sehen sie nie. Paddle teilt mit uns, was wir brauchen, um deine Lizenz bereitzustellen und zu betreuen: deinen Namen, deine E-Mail-Adresse, dein Land, was du gekauft hast, und den Lizenzschlüssel. Wir nutzen das nur dafür und um deine Supportanfragen zu beantworten. Die App sendet den Lizenzschlüssel und einen anonymen Code (einen Einweg-Hash deiner iCloud-Benutzerkennung oder, auf einem Mac ohne iCloud-Anmeldung, einer Hardwarekennung) an unseren Lizenzserver bei Cloudflare. Der Server prüft den Schlüssel bei Paddle und speichert diese Codes zusammen mit der Bestellnummer, um zu wissen, mit welchem iCloud-Account und auf welchen Macs der Kauf genutzt wird; andere Daten werden nicht gesendet. Der Schlüssel wird außerdem in deiner iCloud gespeichert, damit deine anderen Geräte Pro erhalten.</p>
<p><b>Anmeldung bei Pro in den App-Store-Versionen (optional):</b> Wenn du Pro auf dieser Website gekauft hast, kannst du dich in den Versionen für iPhone, iPad und den Mac App Store mit der E-Mail-Adresse deines Kaufs anmelden. Die App sendet diese Adresse an unseren Lizenzserver bei Cloudflare. Er sucht deinen Kauf bei Paddle und schickt dir über den E-Mail-Dienst Resend einen Einmalcode (gemäß der <a href="https://resend.com/legal/privacy-policy">Datenschutzerklärung von Resend</a>). Der Server speichert keine Kopie der Adresse, nur einen Einweg-Hash mit den Zeitpunkten der Codes des letzten Tages, um die Zahl der E-Mails zu begrenzen. Nach Eingabe des Codes speichert der Server den anonymen Code deines iCloud-Accounts (ohne iCloud: des Geräts) mit der Bestellnummer, wie oben beschrieben. IP-Adressen werden nur zur Begrenzung von Anfragen verwendet und nicht gespeichert.</p>
<p><b>Lokales Terminal auf dem Mac:</b> Befehle und Ausgaben bleiben auf deinem Mac und werden von der App nirgendwohin gesendet.</p>
<p><b>Kinder:</b> die App sammelt wissentlich keine Informationen von irgendjemandem, auch nicht von Kindern.</p>
<p><b>Daten löschen:</b> lösche Hosts und Schlüssel in der App oder lösche die App, um alles vom Gerät zu entfernen. Daten in deiner iCloud kannst du in den Synchronisierungseinstellungen der App oder in deinen iCloud-Einstellungen entfernen.</p>
<p><b>Änderungen und Kontakt:</b> wenn sich diese Erklärung ändert, wird die neue Fassung auf dieser Seite veröffentlicht. Fragen: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['support/'] = ('iTerminal Support', 'Hilfe und Kontakt für iTerminal auf Mac, iPhone und iPad.', '''
<h1>Support</h1>
<p class="muted">iTerminal für iPhone, iPad und Mac</p>
<p>Schreib an <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>. Gib bitte dein Gerät, die Systemversion und die iTerminal-Version an (Einstellungen → Über) und was du versucht hast. Sende niemals Passwörter oder private Schlüssel.</p>
<p>Die App hat eine integrierte Hilfe in jeder unterstützten Sprache: auf iPhone und iPad unter Einstellungen → Hilfe, auf dem Mac im Menü „Hilfe“ (⌘?).</p>
<h2>Häufige Fragen</h2>
<p><b>Die Sitzung bricht ab, wenn ich auf dem iPhone die App wechsle.</b> iOS pausiert Apps im Hintergrund nach kurzer Zeit, und der Server schließt die Verbindung. Wenn du zurückkommst, verbindet sich iTerminal neu. Schalte „In tmux starten“ in den Einstellungen des Hosts ein, damit deine Programme weiterlaufen.</p>
<p><b>Der Server lehnt meinen RSA-Schlüssel ab.</b> Neue OpenSSH-Versionen deaktivieren alte ssh-rsa-Signaturen. Erstelle unter „Schlüssel“ einen ed25519-Schlüssel und füge ihn auf dem Server hinzu.</p>
<p><b>Wie kündige ich ein Abo?</b> App Store: auf iPhone oder iPad unter Einstellungen → dein Name → Abonnements oder in der App Store-App auf dem Mac. Website (Mac-Version): über den Link in deiner Quittungs-E-Mail von Paddle oder schreib uns.</p>
<p><b>Wie bekomme ich eine Erstattung?</b> Siehe <a href="@B@refund/">Erstattungsrichtlinie</a>.</p>
<p><b>Wie stelle ich einen Kauf wieder her?</b> Öffne iTerminal Pro in den Einstellungen und tippe auf „Käufe wiederherstellen“, mit demselben Apple Account. Version von dieser Website (Mac): Füge den Lizenzschlüssel oder die Bestellnummer in Einstellungen → iTerminal Pro ein.</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Für Mac laden'
DOWNLOAD_NOTE = 'Version {v} · macOS 15 oder neuer · Apple Silicon und Intel'
BUY = 'Kaufen'
BUYNOTE = 'Diese Buttons gelten für die Mac-Version von dieser Website. Auf iPhone, iPad und im Mac App Store kaufst du in der App. Hier gekauftes Pro funktioniert auch in diesen Versionen: Tippe in der App auf „Haben Sie iTerminal Pro bereits? Anmelden“ und gib die E-Mail-Adresse deines Kaufs ein.'
PLANS = ['Monatlich', 'Jährlich', 'Lifetime']
THANKS = {
    'loading': 'Lizenzschlüssel wird abgerufen…',
    'pending': 'Deine Zahlung wird noch bestätigt. Neuer Versuch in ein paar Sekunden…',
    'key': 'Dein Lizenzschlüssel',
    'copy': 'Schlüssel kopieren',
    'copied': 'Kopiert',
    'open': 'In iTerminal öffnen',
    'plan': 'Plan',
    'how': 'Klicke auf „In iTerminal öffnen“ oder füge den Schlüssel in iTerminal → Einstellungen → iTerminal Pro ein. Bewahre den Schlüssel und die Bestellnummer {txn} auf: Mit beiden lässt sich Pro wieder aktivieren.',
    'sub': 'Das Abo verlängert sich automatisch. Du kannst es jederzeit über den Link in deiner Beleg-E-Mail von Paddle kündigen; Pro bleibt bis zum Ende des bezahlten Zeitraums.',
    'noorder': 'Dieser Link enthält keine Bestellnummer. Wenn du bezahlt hast, schreib uns und füge deine Beleg-E-Mail bei.',
    'error': 'Dein Schlüssel konnte gerade nicht abgerufen werden. Deine Zahlung ist sicher: Schreib an iterminal@usov.kz mit der Bestellnummer {txn}, und wir senden dir den Schlüssel.',
}

PAGES['thanks/'] = ('Danke für deinen Kauf von iTerminal Pro', 'Dein Lizenzschlüssel für iTerminal Pro.', '''
<h1>Danke!</h1>
<p class="muted">Dein Kauf von iTerminal Pro</p>
<div id="license" class="note"><noscript>Aktiviere JavaScript, um deinen Lizenzschlüssel zu sehen, oder schreib an iterminal@usov.kz.</noscript></div>
''')
