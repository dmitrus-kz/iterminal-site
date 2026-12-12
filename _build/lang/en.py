# English (source language). Other languages translate these bodies.
HTML_LANG = 'en'
NAME = 'English'
LANGUAGE = 'Language'
NAV = ['iTerminal', 'Pricing', 'Terms', 'Refunds', 'Privacy', 'Support']
FOOT = ['Terms', 'Refund Policy', 'Privacy Policy']
NOTE = ''
PAGES = {}

PAGES[''] = ('iTerminal — SSH, SFTP and a local terminal for Mac, iPhone and iPad', 'iTerminal is an SSH and SFTP client with a local terminal on the Mac: tabs, split screen, SSH keys in the Keychain, tmux, port forwarding and iCloud sync.', '''
<h1>iTerminal</h1>
<p class="muted">SSH, SFTP and a local terminal for Mac, iPhone and iPad</p>
<p>iTerminal is a terminal app for developers and system administrators. Connect to your servers over SSH, manage their files over SFTP, and on the Mac work in a local shell in the same window, with tabs and split screen.</p>

<h2>Type like in an editor</h2>
<p>In a regular terminal, fixing a typo at the start of a long command means pressing the arrow key again and again. In iTerminal the command line works much like a text field.</p>
<ul>
<li><b>Click to move the cursor.</b> Click in the command you are typing (on iPhone and iPad, tap it) and the cursor jumps there. Works in bash, zsh, fish, Python and other programs with an editable line.</li>
<li><b>Delete a selection.</b> Select part of the command and press Backspace: the whole selection goes at once.</li>
<li><b>Voice typing.</b> Dictate a command or any text, fix it if needed, then insert it or run it right away. Speech is recognized on the device when the language allows, otherwise by Apple’s speech recognition. The microphone is on the key bar on iPhone and iPad; on the Mac press ⌥⌘V.</li>
<li><b>Suggestions from history.</b> As you type, iTerminal offers the rest of the command from this server’s history: tap the suggestion or press ⌘→.</li>
<li><b>Key bar on iPhone and iPad:</b> Esc, Tab, Ctrl, Alt, arrows, ^C and other shortcuts, symbols, snippets, paste and a full key grid.</li>
</ul>
<p class="muted">All of this is in the free version.</p>

<h2>AI assistant in the terminal</h2>
<ul>
<li><b>Explains the output.</b> A cryptic error or a long log: one tap, and the assistant explains what happened, from the last screens of the session.</li>
<li><b>Suggests a command.</b> Describe the task in your own words, for example “find the 10 largest files in /var/log”, and insert the suggested command into the terminal. Nothing runs until you press Enter.</li>
<li><b>Apple Intelligence or Claude.</b> On devices with Apple Intelligence, requests are handled on the device. Otherwise Claude works with your own API key, straight from your device to Anthropic.</li>
<li><b>AI agents on your server.</b> A host can start Claude Code or Codex right after login. With tmux, the agent keeps working while you are disconnected.</li>
</ul>
<p class="muted">The AI assistant is part of iTerminal Pro; starting agents is free.</p>

<h2>Also in iTerminal</h2>
<ul>
<li><b>Sessions that survive</b>: tmux integration and automatic reconnection.</li>
<li><b>SFTP file manager</b> with two panels, drag and drop (from the Finder too), a code editor with syntax highlighting and a quick preview of images and PDFs.</li>
<li><b>One purchase for iPhone, iPad and Mac</b>, with hosts, snippets and keys synced through iCloud.</li>
<li><b>SSH sessions in tabs</b>, split screen, broadcast input to several servers.</li>
<li><b>Snippets, command history</b>, search in the output, triggers, session logs and instant replay.</li>
<li><b>Port forwarding, jump hosts</b> (ProxyJump) and import of <code>~/.ssh/config</code>.</li>
<li><b>Local terminal on the Mac</b>: your own login shell (zsh, bash, fish) in a tab, next to your SSH sessions.</li>
<li><b>SSH keys</b> (ed25519, RSA, ECDSA) stored in the Keychain, Face ID / Touch ID protection, known-hosts checks.</li>
<li>Themes, fonts (JetBrains Mono, Fira Code), 14 languages.</li>
</ul>

<h2>Get iTerminal</h2>
<div class="cards">
<div class="card"><h3>iPhone and iPad</h3><p>From the App Store. Free to start, Pro by subscription or a one-time purchase.</p><p class="muted">Coming soon to the App Store.</p></div>
<div class="card"><h3>Mac App Store</h3><p>Sandboxed version, purchases through your Apple Account, shared with iPhone and iPad.</p><p class="muted">Coming soon to the Mac App Store.</p></div>
<div class="card"><h3>Mac, from this website</h3><p>Signed and notarized by Apple, with full access to your Mac in the local terminal. Pro with a license key.</p><p class="muted">Download coming soon.</p></div>
</div>
<p>Free to use with up to two sessions at a time. <a href="@B@pricing/">See what Pro adds and how much it costs →</a></p>

<h2>Privacy</h2>
<p>No accounts, no analytics, no tracking. Your servers, passwords and keys stay on your devices and in your own iCloud. <a href="@B@privacy/">Privacy Policy</a></p>
''')

PAGES['pricing/'] = ('iTerminal Pricing', 'iTerminal is free to start. iTerminal Pro: $2.99 a month, $19.99 a year or $39.99 once.', '''
<h1>Pricing</h1>
<p class="muted">iTerminal is free to start. Pro unlocks everything.</p>

<div class="cards">
<div class="card"><h3>Free</h3><div class="price">$0</div><p class="muted">forever</p>
<ul><li>Up to 2 sessions at a time</li><li>SSH, SFTP, keys, known hosts</li><li>Local terminal on the Mac</li><li>Up to 5 snippets, built-in themes</li></ul></div>
<div class="card"><h3>Pro Monthly</h3><div class="price">$2.99</div><p class="muted">per month, renews automatically</p></div>
<div class="card"><h3>Pro Yearly</h3><div class="price">$19.99</div><p class="muted">per year, renews automatically</p></div>
<div class="card"><h3>Pro Lifetime</h3><div class="price">$39.99</div><p class="muted">one-time purchase, no subscription</p></div>
</div>
<p class="muted">Prices in US dollars. Local prices and taxes (VAT, sales tax) are shown at checkout and may differ by country.</p>

<h2>What Pro includes</h2>
<ul>
<li>Unlimited simultaneous sessions</li>
<li>Split screen: two terminals at once</li>
<li>Two-panel file manager and saving files in the code editor</li>
<li>Port forwarding and jump hosts</li>
<li>iCloud sync of hosts, snippets and keys</li>
<li>All themes, fonts and your own color themes</li>
<li>Unlimited snippets</li>
<li>Broadcast input to several servers</li>
<li>Triggers: highlight and notify on output</li>
<li>AI assistant: explain output, suggest commands</li>
<li>Saved layouts of tabs and splits</li>
<li>Session logs and instant replay</li>
<li>Password manager</li>
<li>Every new Pro feature as it ships</li>
</ul>

<h2>Where to buy</h2>
<p><b>App Store (iPhone, iPad, Mac App Store):</b> buy inside the app. Apple handles payment, renewals and cancellation; one purchase works on all your Apple devices with the same Apple Account.</p>
<p><b>Mac version from this website:</b> buy on this website and get a license key to enter in the app. Our order process is conducted by our online reseller Paddle.com. Paddle.com is the Merchant of Record for all our website orders. Paddle provides all customer service inquiries and handles returns. Subscriptions can be cancelled at any time from the link in your receipt email; you keep Pro until the end of the paid period.</p>
<p>See the <a href="@B@terms/">Terms</a> and the <a href="@B@refund/">Refund Policy</a>. Questions: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['terms/'] = ('iTerminal Terms of Use', 'Terms of use and license terms for iTerminal and iTerminal Pro.', '''
<h1>Terms of Use</h1>
<p class="muted">iTerminal for Mac, iPhone and iPad · Last updated: 12 December 2026</p>

<p>These terms apply to iTerminal and iTerminal Pro (“the app”), made by Dmitriy Ussov, an individual developer in Kazakhstan, trading as iTerminal (“we”, “us”). By downloading, installing or using the app you agree to them. If you don't agree, don't use the app.</p>

<h2>1. App Store versions</h2>
<p>If you got the app from the App Store or the Mac App Store, Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application End User License Agreement</a> applies, together with these terms where they don't conflict with it. Purchases, renewals, cancellations and refunds are handled by Apple.</p>

<h2>2. Website version and license</h2>
<p>For the Mac version downloaded from this website we grant you a personal, non-exclusive, non-transferable license to install and use the app on Macs you own or control. The free version may be used without a license key. A Pro license key unlocks Pro features for the person who bought it: in the Mac version from this website, on their Macs signed in to their own iCloud account, and on up to 5 of their own Macs that are not signed in to iCloud. In the App Store versions, the person who bought it gets Pro by signing in there with the email address of the purchase. You may not resell, share publicly, rent or sublicense license keys, or remove or work around license checks. The app is licensed, not sold; we keep all rights not expressly granted.</p>

<h2>3. Purchases on this website</h2>
<p>Our order process is conducted by our online reseller Paddle.com. Paddle.com is the Merchant of Record for all our website orders. Paddle provides all customer service inquiries and handles returns. Buying from the website is also subject to <a href="https://www.paddle.com/legal/checkout-buyer-terms">Paddle's Buyer Terms</a>. Prices are shown at checkout, including applicable taxes.</p>
<ul>
<li><b>Subscriptions</b> (monthly or yearly) renew automatically at the end of each period until cancelled. You can cancel at any time using the link in your receipt email or by writing to us; Pro stays active until the end of the period you paid for.</li>
<li><b>Lifetime</b> is a one-time payment for Pro in the current major version and all updates we release for it, for as long as we offer the app.</li>
<li>Refunds are described in the <a href="@B@refund/">Refund Policy</a>.</li>
</ul>

<h2>4. Your use</h2>
<p>iTerminal connects to servers and runs commands that you choose. You are responsible for having permission to access the servers you connect to, for the commands you run, and for keeping your passwords and keys safe. Don't use the app to break the law or to access systems without authorization.</p>

<h2>5. Third-party services</h2>
<p>Optional features use services you control: iCloud (Apple) for sync, and Anthropic if you add your own Claude API key for the AI assistant. Their own terms apply to them. See the <a href="@B@privacy/">Privacy Policy</a>.</p>

<h2>6. Updates and changes</h2>
<p>We may update the app and change or add features. We may change these terms; the current version is always on this page, with its date. If you keep using the app after a change, the new terms apply.</p>

<h2>7. No warranty</h2>
<p>The app is provided “as is” and “as available”, without warranties of any kind, to the extent the law allows. We don't guarantee that it will be error-free or uninterrupted. Always keep backups of important data.</p>

<h2>8. Limitation of liability</h2>
<p>To the extent the law allows, we are not liable for indirect or consequential damages, lost data or lost profits arising from use of the app, and our total liability is limited to the amount you paid for the app in the 12 months before the claim. Nothing in these terms limits rights you have as a consumer that cannot be limited by law.</p>

<h2>9. Termination</h2>
<p>Your license ends if you break these terms. You can stop using the app at any time by deleting it.</p>

<h2>10. Law and contact</h2>
<p>These terms are governed by the laws of the Republic of Kazakhstan, without prejudice to mandatory consumer protection rules of your country. Questions: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['refund/'] = ('iTerminal Refund Policy', 'Refunds for iTerminal Pro: 14 days for website orders; App Store purchases through Apple.', '''
<h1>Refund Policy</h1>
<p class="muted">iTerminal Pro · Last updated: 1 December 2026</p>

<h2>Purchases on this website (Mac version)</h2>
<p>If iTerminal Pro doesn't work for you, you can get a <b>full refund within 14 days</b> of your purchase, no questions asked. This applies to the first payment of a monthly or yearly subscription and to the Lifetime purchase. Renewal payments can be refunded within 14 days of the renewal if you haven't used Pro since it renewed.</p>
<p>To ask for a refund, reply to your receipt email from Paddle, use the link in it, or write to <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> with the email address you bought with. Our order process is conducted by our online reseller Paddle.com, the Merchant of Record for all our website orders, which issues the refund to your original payment method. After a refund the license key stops working.</p>
<p>Cancelling a subscription stops future renewals; Pro stays active until the end of the period you already paid for.</p>

<h2>Purchases in the App Store</h2>
<p>Apple handles payments and refunds for purchases made in the app on iPhone, iPad or the Mac App Store. Ask Apple for a refund at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. We can't issue refunds for App Store purchases ourselves.</p>

<p>Questions: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['privacy/'] = ('iTerminal Privacy Policy', 'iTerminal collects no data: no accounts, no analytics, no tracking.', '''
<h1>Privacy Policy</h1>
<p class="muted">iTerminal for iPhone, iPad and Mac · Last updated: 10 December 2026</p>
<p>iTerminal is an SSH and SFTP client. It is built so that your data stays on your devices.</p>
<p><b>What we collect:</b> no personal data. iTerminal has no analytics services, no advertising, no tracking and no accounts. The app talks to the developer's server only to check a Pro license bought on this website and, in the Mac version from this website, to check for updates. The server stores no IP addresses.</p>
<p><b>What stays on your device:</b> the servers you add, trusted server fingerprints and settings are stored in the app's database. Passwords and private keys are stored in the Keychain. Command history, server notes, session logs and the Claude API key (if you add one) stay on the device; the key is kept in the Keychain.</p>
<p><b>Optional iCloud sync (iTerminal Pro):</b> if you turn it on, your servers, snippets, key names and trusted fingerprints are stored in your private iCloud database (Apple CloudKit). Passwords and keys go to iCloud Keychain, end-to-end encrypted, only if you turn that on as well. The developer has no access to your iCloud data.</p>
<p><b>Network connections:</b> the app connects only to the servers you enter, directly from your device, and to Anthropic only if you use the AI assistant with your own Claude API key.</p>
<p><b>Updates and downloads (Mac version from this website):</b> about once a day the app asks our server on Cloudflare for the list of versions published on this website (hosted on GitHub Pages), and downloads a new version only when you agree or have turned on automatic installation. The request contains only the app's name and version. The server counts these checks per day and app version, to know roughly how many copies are in use. When you download the app from this website, the same server counts the download (the date and the file name) and sends you on to the file. Nothing else is stored: no IP address, no identifier. Cloudflare and GitHub, like any web host, see your IP address. You can turn off update checks in Settings → About.</p>
<p><b>AI assistant (optional, iTerminal Pro):</b> with Apple Intelligence, requests are processed on your device. If you add your own Claude API key, the terminal output or the task you ask about is sent from your device directly to Anthropic, under your Anthropic account, only when you use the assistant. Anthropic handles that data under its own <a href="https://www.anthropic.com/legal/privacy">privacy policy</a>. The developer receives nothing.</p>
<p><b>Claude Code and “Ask in Claude” (optional):</b> if you choose Claude Code, the request and the terminal output it needs go to the Claude Code program on your server (or on your Mac, in the version from this website), which sends them to Anthropic under your own Claude account. “Ask in Claude” first shows you the request to check and edit, then copies it and opens the Claude app or claude.ai: nothing leaves your device until you paste it there and press Send. Terminal output is never put into a link.</p>
<p><b>Purchases in the App Store:</b> Apple processes subscriptions and purchases. The developer receives no payment details or personal information.</p>
<p><b>Purchases on this website (Mac version):</b> orders are processed by our reseller Paddle.com, the Merchant of Record, under <a href="https://www.paddle.com/legal/privacy">Paddle's privacy policy</a>. Paddle collects your payment details; we never see them. Paddle shares with us what we need to deliver and support your license: your name, email address, country, what you bought and the license key. We use it only for that and to answer your support requests. The app sends the license key and an anonymous code (a one-way hash of your iCloud user identifier or, on a Mac not signed in to iCloud, of a hardware identifier) to our license server on Cloudflare. The server checks the key with Paddle and keeps these codes with the order number, to know which iCloud account and which Macs the purchase is used with; no other data is sent. The key is also stored in your iCloud, so that your other devices get Pro.</p>
<p><b>Signing in to Pro in the App Store versions (optional):</b> if you bought Pro on this website, you can sign in to it in the iPhone, iPad and Mac App Store versions with the email of your purchase. The app sends that email to our license server on Cloudflare, which looks up your purchase with Paddle and sends you a one-time code through the email service Resend (under <a href="https://resend.com/legal/privacy-policy">Resend's privacy policy</a>). The server keeps no copy of the email: only a one-way hash of it, with the times of the last day's codes, to limit how many emails are sent. After you enter the code, the server keeps the anonymous code of your iCloud account (or of the device, without iCloud) with the order number, as described above. IP addresses are used only to limit requests and are not stored.</p>
<p><b>Local terminal on the Mac:</b> commands and output stay on your Mac and are never sent anywhere by the app.</p>
<p><b>Children:</b> the app does not knowingly collect any information from anyone, including children.</p>
<p><b>Deleting data:</b> delete hosts and keys in the app, or delete the app to remove everything from the device. Data in your iCloud can be removed in the app's sync settings or in your iCloud settings.</p>
<p><b>Changes and contact:</b> if this policy changes, the new version will be published on this page. Questions: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['support/'] = ('iTerminal Support', 'Help and contact for iTerminal on Mac, iPhone and iPad.', '''
<h1>Support</h1>
<p class="muted">iTerminal for iPhone, iPad and Mac</p>
<p>Write to <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>. Please include your device, system version and iTerminal version (Settings → About), and what you tried. Never send passwords or private keys.</p>
<p>The app has built-in help in every supported language: on iPhone and iPad in Settings → Help, on the Mac in the Help menu (⌘?).</p>
<h2>Common questions</h2>
<p><b>The session disconnects when I switch apps on iPhone.</b> iOS pauses apps in the background after a short time, and the server closes the connection. When you come back, iTerminal reconnects. Turn on “Start in tmux” in the host's settings to keep your programs running.</p>
<p><b>The server rejects my RSA key.</b> New OpenSSH versions turn off old ssh-rsa signatures. Create an ed25519 key in Keys and add it to the server.</p>
<p><b>How do I cancel a subscription?</b> App Store: in Settings → your name → Subscriptions on iPhone or iPad, or in the App Store app on the Mac. Website (Mac version): use the link in your receipt email from Paddle, or write to us.</p>
<p><b>How do I get a refund?</b> See the <a href="@B@refund/">Refund Policy</a>.</p>
<p><b>How do I restore a purchase?</b> Open iTerminal Pro in Settings and tap “Restore purchases”, with the same Apple Account. Version from this website (Mac): paste the license key or order number in Settings → iTerminal Pro.</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Download for Mac'
DOWNLOAD_NOTE = 'Version {v} · macOS 15 or later · Apple silicon and Intel'
BUY = 'Buy'
BUYNOTE = 'These buttons are for the Mac version from this website. On iPhone, iPad and the Mac App Store, buy inside the app. Pro bought here also works in those versions: in the app, tap “Already have iTerminal Pro? Sign in” and enter the email of your purchase.'
PLANS = ['Monthly', 'Yearly', 'Lifetime']
THANKS = {
    'loading': 'Getting your license key…',
    'pending': 'Your payment is still being confirmed. Trying again in a few seconds…',
    'key': 'Your license key',
    'copy': 'Copy key',
    'copied': 'Copied',
    'open': 'Open in iTerminal',
    'plan': 'Plan',
    'how': 'Click “Open in iTerminal”, or paste the key in iTerminal → Settings → iTerminal Pro. Keep this key and the order number {txn}: either one activates Pro again.',
    'sub': 'The subscription renews automatically. Cancel any time from the link in your receipt email from Paddle; Pro stays until the end of the paid period.',
    'noorder': 'This link has no order number. If you have paid, write to us and include your receipt email.',
    'error': 'We couldn’t get your key right now. Your payment is safe: write to iterminal@usov.kz with the order number {txn} and we’ll send the key.',
}

PAGES['thanks/'] = ('Thank you for buying iTerminal Pro', 'Your iTerminal Pro license key.', '''
<h1>Thank you!</h1>
<p class="muted">Your iTerminal Pro purchase</p>
<div id="license" class="note"><noscript>Turn on JavaScript to see your license key, or write to iterminal@usov.kz.</noscript></div>
''')
