HTML_LANG = 'fr'
NAME = 'Français'
LANGUAGE = 'Langue'
NAV = ['iTerminal', 'Tarifs', 'Conditions', 'Remboursements', 'Confidentialité', 'Assistance']
FOOT = ['Conditions', 'Politique de remboursement', 'Politique de confidentialité']
NOTE = 'Cette traduction est fournie à titre indicatif. Seule la <a href="@EN@">version anglaise</a> fait foi.'
PAGES = {}

PAGES[''] = ('iTerminal : SSH, SFTP et un terminal local pour Mac, iPhone et iPad', 'iTerminal est un client SSH et SFTP avec un terminal local sur Mac : onglets, écran partagé, clés SSH dans le trousseau, tmux, redirection de ports et synchronisation iCloud.', '''
<h1>iTerminal</h1>
<p class="muted">SSH, SFTP et un terminal local pour Mac, iPhone et iPad</p>
<p>iTerminal est un terminal pour les développeurs et les administrateurs système. Connectez-vous à vos serveurs en SSH, gérez leurs fichiers en SFTP et, sur Mac, travaillez aussi dans un shell local dans la même fenêtre, avec des onglets et l’écran partagé.</p>

<h2>Saisir comme dans un éditeur</h2>
<p>Dans un terminal classique, corriger une faute au début d’une longue commande oblige à appuyer encore et encore sur la flèche. Dans iTerminal, la ligne de commande se comporte presque comme un champ de texte.</p>
<ul>
<li><b>Curseur au clic.</b> Cliquez dans la commande en cours de saisie (sur iPhone et iPad, touchez-la) et le curseur s’y place. Fonctionne dans bash, zsh, fish, Python et les autres programmes à ligne modifiable.</li>
<li><b>Supprimer la sélection.</b> Sélectionnez une partie de la commande et appuyez sur Retour arrière : toute la sélection disparaît d’un coup.</li>
<li><b>Dictée vocale.</b> Dictez une commande ou n’importe quel texte, corrigez-le si besoin, puis insérez-le ou exécutez-le aussitôt. La parole est reconnue sur l’appareil quand la langue le permet, sinon par la reconnaissance vocale d’Apple. Le micro est dans la barre de touches sur iPhone et iPad ; sur Mac, ⌥⌘V.</li>
<li><b>Suggestions de l’historique.</b> Pendant la saisie, iTerminal propose la fin de la commande d’après l’historique de ce serveur : touchez la suggestion ou appuyez sur ⌘→.</li>
<li><b>Barre de touches sur iPhone et iPad :</b> Échap, Tab, Ctrl, Alt, flèches, ^C et autres raccourcis, symboles, extraits, coller et une grille complète de touches.</li>
</ul>
<p class="muted">Tout cela est dans la version gratuite.</p>

<h2>Assistant IA dans le terminal</h2>
<ul>
<li><b>Explique la sortie.</b> Une erreur obscure ou un long journal : un geste, et l’assistant explique ce qui s’est passé d’après les derniers écrans de la session.</li>
<li><b>Suggère une commande.</b> Décrivez la tâche avec vos mots, par exemple « trouve les 10 plus gros fichiers de /var/log », et insérez la commande proposée dans le terminal. Rien ne s’exécute avant que vous appuyiez sur Entrée.</li>
<li><b>Apple Intelligence ou Claude.</b> Sur les appareils avec Apple Intelligence, les requêtes sont traitées sur l’appareil. Sinon, Claude fonctionne avec votre propre clé d’API, directement de votre appareil vers Anthropic.</li>
<li><b>Agents IA sur le serveur.</b> Un hôte peut lancer Claude Code ou Codex dès la connexion. Avec tmux, l’agent continue de travailler pendant que vous êtes déconnecté.</li>
</ul>
<p class="muted">L’assistant IA fait partie d’iTerminal Pro ; lancer des agents est gratuit.</p>

<h2>Et aussi dans iTerminal</h2>
<ul>
<li><b>Des sessions qui tiennent</b> : intégration de tmux et reconnexion automatique.</li>
<li><b>Gestionnaire de fichiers SFTP</b> à deux panneaux, glisser-déposer (y compris depuis le Finder), éditeur de code avec coloration syntaxique et aperçu rapide des images et PDF.</li>
<li><b>Un seul achat pour iPhone, iPad et Mac</b> ; hôtes, snippets et clés se synchronisent via iCloud.</li>
<li><b>Sessions SSH en onglets</b>, écran partagé, saisie diffusée vers plusieurs serveurs.</li>
<li><b>Snippets, historique des commandes</b>, recherche dans la sortie, déclencheurs, journaux de session et relecture instantanée.</li>
<li><b>Redirection de ports, hôtes de rebond</b> (ProxyJump) et import de <code>~/.ssh/config</code>.</li>
<li><b>Terminal local sur Mac</b> : votre propre shell de connexion (zsh, bash, fish) dans un onglet, à côté de vos sessions SSH.</li>
<li><b>Clés SSH</b> (ed25519, RSA, ECDSA) stockées dans le trousseau, protection par Face ID / Touch ID, vérification des hôtes connus.</li>
<li>Thèmes, polices (JetBrains Mono, Fira Code), 14 langues.</li>
</ul>

<h2>Obtenir iTerminal</h2>
<div class="cards">
<div class="card"><h3>iPhone et iPad</h3><p>Sur l’App Store. Gratuit pour commencer, Pro par abonnement ou achat unique.</p><p class="muted">Bientôt sur l’App Store.</p></div>
<div class="card"><h3>Mac App Store</h3><p>Version en sandbox, achats via votre compte Apple, partagés avec l’iPhone et l’iPad.</p><p class="muted">Bientôt sur le Mac App Store.</p></div>
<div class="card"><h3>Mac, depuis ce site</h3><p>Signée et notarisée par Apple, avec un accès complet à votre Mac dans le terminal local. Pro avec une clé de licence.</p><p class="muted">Téléchargement bientôt disponible.</p></div>
</div>
<p>Gratuit jusqu’à deux sessions simultanées. <a href="@B@pricing/">Voir ce qu’apporte Pro et son prix →</a></p>

<h2>Confidentialité</h2>
<p>Pas de compte, pas d’analyse, pas de pistage. Vos serveurs, mots de passe et clés restent sur vos appareils et dans votre propre iCloud. <a href="@B@privacy/">Politique de confidentialité</a></p>
''')

PAGES['pricing/'] = ('Tarifs d’iTerminal', 'iTerminal est gratuit pour commencer. iTerminal Pro : 2,99 $ par mois, 19,99 $ par an ou 39,99 $ une fois.', '''
<h1>Tarifs</h1>
<p class="muted">iTerminal est gratuit pour commencer. Pro débloque tout.</p>

<div class="cards">
<div class="card"><h3>Gratuit</h3><div class="price">$0</div><p class="muted">pour toujours</p>
<ul><li>Jusqu’à 2 sessions simultanées</li><li>SSH, SFTP, clés, hôtes connus</li><li>Terminal local sur Mac</li><li>Jusqu’à 5 snippets, thèmes intégrés</li></ul></div>
<div class="card"><h3>Pro mensuel</h3><div class="price">$2.99</div><p class="muted">par mois, renouvelé automatiquement</p></div>
<div class="card"><h3>Pro annuel</h3><div class="price">$19.99</div><p class="muted">par an, renouvelé automatiquement</p></div>
<div class="card"><h3>Pro à vie</h3><div class="price">$39.99</div><p class="muted">achat unique, sans abonnement</p></div>
</div>
<p class="muted">Prix en dollars américains. Les prix locaux et les taxes (TVA, taxe de vente) sont affichés au paiement et peuvent varier selon le pays.</p>

<h2>Ce que comprend Pro</h2>
<ul>
<li>Sessions simultanées illimitées</li>
<li>Écran partagé : deux terminaux à la fois</li>
<li>Gestionnaire de fichiers à deux panneaux et enregistrement des fichiers dans l’éditeur de code</li>
<li>Redirection de ports et hôtes de rebond</li>
<li>Synchronisation iCloud des hôtes, snippets et clés</li>
<li>Tous les thèmes, polices et vos propres thèmes de couleurs</li>
<li>Snippets illimités</li>
<li>Saisie diffusée vers plusieurs serveurs</li>
<li>Déclencheurs : surligner et notifier selon la sortie</li>
<li>Assistant IA : explique la sortie, suggère des commandes</li>
<li>Dispositions enregistrées d’onglets et de divisions</li>
<li>Journaux de session et relecture instantanée</li>
<li>Gestionnaire de mots de passe</li>
<li>Chaque nouvelle fonctionnalité Pro dès sa sortie</li>
</ul>

<h2>Où acheter</h2>
<p><b>App Store (iPhone, iPad, Mac App Store) :</b> achat dans l’app. Apple gère le paiement, les renouvellements et la résiliation ; un achat fonctionne sur tous vos appareils Apple avec le même compte Apple.</p>
<p><b>Version Mac depuis ce site :</b> achetez sur ce site et recevez une clé de licence à saisir dans l’app. Notre processus de commande est assuré par notre revendeur en ligne Paddle.com. Paddle.com est le Merchant of Record pour toutes les commandes passées sur notre site. Paddle traite toutes les demandes du service client et gère les retours. Vous pouvez résilier un abonnement à tout moment via le lien de votre e-mail de reçu ; Pro reste actif jusqu’à la fin de la période payée.</p>
<p>Voir les <a href="@B@terms/">Conditions</a> et la <a href="@B@refund/">Politique de remboursement</a>. Questions : <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['terms/'] = ('Conditions d’utilisation d’iTerminal', 'Conditions d’utilisation et de licence d’iTerminal et d’iTerminal Pro.', '''
<h1>Conditions d’utilisation</h1>
<p class="muted">iTerminal pour Mac, iPhone et iPad · Dernière mise à jour : 12 décembre 2026</p>

<p>Ces conditions s’appliquent à iTerminal et iTerminal Pro (« l’app »), développés par Dmitriy Ussov, développeur indépendant au Kazakhstan, sous le nom d’iTerminal (« nous »). En téléchargeant, en installant ou en utilisant l’app, vous les acceptez. Si vous ne les acceptez pas, n’utilisez pas l’app.</p>

<h2>1. Versions de l’App Store</h2>
<p>Si vous avez obtenu l’app sur l’App Store ou le Mac App Store, le <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Contrat de licence utilisateur final des applications sous licence</a> d’Apple s’applique, ainsi que ces conditions dans la mesure où elles ne le contredisent pas. Apple gère les achats, renouvellements, résiliations et remboursements.</p>

<h2>2. Version du site et licence</h2>
<p>Pour la version Mac téléchargée depuis ce site, nous vous accordons une licence personnelle, non exclusive et non transférable pour installer et utiliser l’app sur les Mac que vous possédez ou contrôlez. La version gratuite peut être utilisée sans clé de licence. Une clé de licence Pro débloque les fonctionnalités Pro pour la personne qui l’a achetée : dans la version Mac de ce site, sur ses Mac connectés à son propre compte iCloud, et sur 5 de ses propres Mac non connectés à iCloud au maximum. Dans les versions de l’App Store, la personne qui l’a achetée obtient Pro en s’y connectant avec l’adresse e-mail de l’achat. Vous ne pouvez pas revendre, partager publiquement, louer ou sous-licencier des clés de licence, ni supprimer ou contourner les vérifications de licence. L’app est concédée sous licence, et non vendue ; nous conservons tous les droits qui ne sont pas expressément accordés.</p>

<h2>3. Achats sur ce site</h2>
<p>Notre processus de commande est assuré par notre revendeur en ligne Paddle.com. Paddle.com est le Merchant of Record pour toutes les commandes passées sur notre site. Paddle traite toutes les demandes du service client et gère les retours. Les achats sur le site sont également soumis aux <a href="https://www.paddle.com/legal/checkout-buyer-terms">Conditions acheteur de Paddle</a>. Les prix sont affichés au paiement, taxes applicables comprises.</p>
<ul>
<li><b>Les abonnements</b> (mensuels ou annuels) se renouvellent automatiquement à la fin de chaque période jusqu’à leur résiliation. Vous pouvez résilier à tout moment via le lien de votre e-mail de reçu ou en nous écrivant ; Pro reste actif jusqu’à la fin de la période payée.</li>
<li><b>À vie</b> est un paiement unique pour Pro dans la version majeure actuelle et toutes les mises à jour que nous publions pour elle, aussi longtemps que nous proposons l’app.</li>
<li>Les remboursements sont décrits dans la <a href="@B@refund/">Politique de remboursement</a>.</li>
</ul>

<h2>4. Votre utilisation</h2>
<p>iTerminal se connecte à des serveurs et exécute les commandes que vous choisissez. Vous êtes responsable d’avoir l’autorisation d’accéder aux serveurs auxquels vous vous connectez, des commandes que vous exécutez et de la sécurité de vos mots de passe et clés. N’utilisez pas l’app pour enfreindre la loi ou accéder à des systèmes sans autorisation.</p>

<h2>5. Services tiers</h2>
<p>Les fonctionnalités facultatives utilisent des services que vous contrôlez : iCloud (Apple) pour la synchronisation et Anthropic si vous ajoutez votre propre clé d’API Claude pour l’assistant IA. Leurs propres conditions s’appliquent. Voir la <a href="@B@privacy/">Politique de confidentialité</a>.</p>

<h2>6. Mises à jour et modifications</h2>
<p>Nous pouvons mettre à jour l’app et modifier ou ajouter des fonctionnalités. Nous pouvons modifier ces conditions ; la version en vigueur figure toujours sur cette page, avec sa date. Si vous continuez à utiliser l’app après une modification, les nouvelles conditions s’appliquent.</p>

<h2>7. Absence de garantie</h2>
<p>L’app est fournie « en l’état » et « selon disponibilité », sans garantie d’aucune sorte, dans la mesure permise par la loi. Nous ne garantissons pas qu’elle fonctionnera sans erreur ni interruption. Sauvegardez toujours vos données importantes.</p>

<h2>8. Limitation de responsabilité</h2>
<p>Dans la mesure permise par la loi, nous ne sommes pas responsables des dommages indirects ou consécutifs, des pertes de données ou des pertes de profits résultant de l’utilisation de l’app, et notre responsabilité totale est limitée au montant que vous avez payé pour l’app au cours des 12 mois précédant la réclamation. Rien dans ces conditions ne limite les droits dont vous disposez en tant que consommateur et que la loi ne permet pas de limiter.</p>

<h2>9. Résiliation</h2>
<p>Votre licence prend fin si vous enfreignez ces conditions. Vous pouvez cesser d’utiliser l’app à tout moment en la supprimant.</p>

<h2>10. Droit applicable et contact</h2>
<p>Ces conditions sont régies par les lois de la République du Kazakhstan, sans préjudice des règles impératives de protection des consommateurs de votre pays. Questions : <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['refund/'] = ('Politique de remboursement d’iTerminal', 'Remboursements d’iTerminal Pro : 14 jours pour les commandes sur le site ; achats App Store via Apple.', '''
<h1>Politique de remboursement</h1>
<p class="muted">iTerminal Pro · Dernière mise à jour : 1er décembre 2026</p>

<h2>Achats sur ce site (version Mac)</h2>
<p>Si iTerminal Pro ne vous convient pas, vous pouvez obtenir un <b>remboursement intégral dans les 14 jours</b> suivant votre achat, sans justification. Cela s’applique au premier paiement d’un abonnement mensuel ou annuel et à l’achat à vie. Les paiements de renouvellement peuvent être remboursés dans les 14 jours suivant le renouvellement si vous n’avez pas utilisé Pro depuis.</p>
<p>Pour demander un remboursement, répondez à votre e-mail de reçu de Paddle, utilisez le lien qu’il contient ou écrivez à <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> depuis l’adresse utilisée pour l’achat. Notre processus de commande est assuré par notre revendeur en ligne Paddle.com, Merchant of Record pour toutes les commandes passées sur notre site, qui rembourse sur votre moyen de paiement d’origine. Après un remboursement, la clé de licence cesse de fonctionner.</p>
<p>La résiliation d’un abonnement arrête les renouvellements futurs ; Pro reste actif jusqu’à la fin de la période déjà payée.</p>

<h2>Achats sur l’App Store</h2>
<p>Apple gère les paiements et les remboursements des achats effectués dans l’app sur iPhone, iPad ou le Mac App Store. Demandez un remboursement à Apple sur <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Nous ne pouvons pas rembourser nous-mêmes les achats App Store.</p>

<p>Questions : <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['privacy/'] = ('Politique de confidentialité d’iTerminal', 'iTerminal ne collecte aucune donnée : pas de compte, pas d’analyse, pas de pistage.', '''
<h1>Politique de confidentialité</h1>
<p class="muted">iTerminal pour iPhone, iPad et Mac · Dernière mise à jour : 10 décembre 2026</p>
<p>iTerminal est un client SSH et SFTP. Il est conçu pour que vos données restent sur vos appareils.</p>
<p><b>Ce que nous collectons :</b> aucune donnée personnelle. iTerminal n’a ni service d’analyse, ni publicité, ni suivi, ni compte. L’app ne contacte le serveur du développeur que pour vérifier une licence Pro achetée sur ce site et, dans la version Mac de ce site, pour rechercher des mises à jour. Le serveur ne conserve aucune adresse IP.</p>
<p><b>Ce qui reste sur votre appareil :</b> les serveurs que vous ajoutez, les empreintes de serveurs de confiance et les réglages sont stockés dans la base de données de l’app. Les mots de passe et les clés privées sont stockés dans le trousseau. L’historique des commandes, les notes sur les serveurs, les journaux de session et la clé d’API Claude (si vous en ajoutez une) restent sur l’appareil ; la clé est conservée dans le trousseau.</p>
<p><b>Synchronisation iCloud facultative (iTerminal Pro) :</b> si vous l’activez, vos serveurs, snippets, noms de clés et empreintes de confiance sont stockés dans votre base de données iCloud privée (Apple CloudKit). Les mots de passe et les clés vont dans le trousseau iCloud, chiffrés de bout en bout, uniquement si vous activez aussi cette option. Le développeur n’a pas accès à vos données iCloud.</p>
<p><b>Connexions réseau :</b> l’app se connecte uniquement aux serveurs que vous saisissez, directement depuis votre appareil, et à Anthropic uniquement si vous utilisez l’assistant IA avec votre propre clé d’API Claude.</p>
<p><b>Mises à jour et téléchargements (version Mac de ce site) :</b> environ une fois par jour, l’app demande à notre serveur sur Cloudflare la liste des versions publiée sur ce site (hébergé sur GitHub Pages) et ne télécharge une nouvelle version que si vous l’acceptez ou avez activé l’installation automatique. La requête ne contient que le nom et la version de l’app. Le serveur compte ces vérifications par jour et par version de l’app, pour savoir à peu près combien de copies sont utilisées. Quand vous téléchargez l’app depuis ce site, le même serveur compte le téléchargement (la date et le nom du fichier) et vous redirige vers le fichier. Rien d’autre n’est conservé : ni adresse IP, ni identifiant. Comme tout hébergeur, Cloudflare et GitHub voient votre adresse IP. Vous pouvez désactiver la recherche de mises à jour dans Réglages → À propos.</p>
<p><b>Assistant IA (facultatif, iTerminal Pro) :</b> avec Apple Intelligence, les requêtes sont traitées sur votre appareil. Si vous ajoutez votre propre clé d’API Claude, la sortie du terminal ou la tâche que vous demandez est envoyée depuis votre appareil directement à Anthropic, sous votre compte Anthropic, uniquement lorsque vous utilisez l’assistant. Anthropic traite ces données selon sa propre <a href="https://www.anthropic.com/legal/privacy">politique de confidentialité</a>. Le développeur ne reçoit rien.</p>
<p><b>Claude Code et « Demander dans Claude » (facultatif) :</b> si vous choisissez Claude Code, la demande et la sortie du terminal dont elle a besoin sont transmises au programme Claude Code sur votre serveur (ou sur votre Mac, dans la version de ce site), qui les envoie à Anthropic sous votre propre compte Claude. « Demander dans Claude » vous montre d’abord la demande pour que vous la vérifiiez et la modifiiez, puis la copie et ouvre l’app Claude ou claude.ai : rien ne quitte votre appareil tant que vous ne l’y collez pas et n’appuyez pas sur Envoyer. La sortie du terminal n’est jamais placée dans un lien.</p>
<p><b>Achats sur l’App Store :</b> Apple traite les abonnements et les achats. Le développeur ne reçoit ni données de paiement ni informations personnelles.</p>
<p><b>Achats sur ce site (version Mac) :</b> les commandes sont traitées par notre revendeur Paddle.com, le Merchant of Record, selon la <a href="https://www.paddle.com/legal/privacy">politique de confidentialité de Paddle</a>. Paddle collecte vos données de paiement ; nous ne les voyons jamais. Paddle nous transmet ce dont nous avons besoin pour fournir et prendre en charge votre licence : votre nom, votre adresse e-mail, votre pays, ce que vous avez acheté et la clé de licence. Nous les utilisons uniquement pour cela et pour répondre à vos demandes d’assistance. L’app envoie la clé de licence et un code anonyme (un hachage à sens unique de votre identifiant d’utilisateur iCloud ou, sur un Mac non connecté à iCloud, d’un identifiant matériel) à notre serveur de licences chez Cloudflare. Le serveur vérifie la clé auprès de Paddle et conserve ces codes avec le numéro de commande, afin de savoir avec quel compte iCloud et sur quels Mac l’achat est utilisé ; aucune autre donnée n’est envoyée. La clé est aussi conservée dans votre iCloud, pour que vos autres appareils obtiennent Pro.</p>
<p><b>Connexion à Pro dans les versions App Store (facultative) :</b> si vous avez acheté Pro sur ce site, vous pouvez vous y connecter dans les versions iPhone, iPad et Mac App Store avec l’adresse e-mail de votre achat. L’app envoie cette adresse à notre serveur de licences chez Cloudflare, qui recherche votre achat chez Paddle et vous envoie un code à usage unique via le service d’e-mail Resend (selon la <a href="https://resend.com/legal/privacy-policy">politique de confidentialité de Resend</a>). Le serveur ne conserve aucune copie de l’adresse : seulement une empreinte à sens unique, avec l’heure des codes de la dernière journée, pour limiter le nombre d’e-mails envoyés. Une fois le code saisi, le serveur conserve le code anonyme de votre compte iCloud (ou de l’appareil, sans iCloud) avec le numéro de commande, comme décrit ci-dessus. Les adresses IP servent uniquement à limiter les requêtes et ne sont pas conservées.</p>
<p><b>Terminal local sur Mac :</b> les commandes et la sortie restent sur votre Mac et ne sont jamais envoyées ailleurs par l’app.</p>
<p><b>Enfants :</b> l’app ne collecte sciemment aucune information auprès de quiconque, enfants compris.</p>
<p><b>Suppression des données :</b> supprimez les hôtes et les clés dans l’app, ou supprimez l’app pour tout effacer de l’appareil. Les données de votre iCloud peuvent être supprimées dans les réglages de synchronisation de l’app ou dans vos réglages iCloud.</p>
<p><b>Modifications et contact :</b> si cette politique change, la nouvelle version sera publiée sur cette page. Questions : <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['support/'] = ('Assistance iTerminal', 'Aide et contact pour iTerminal sur Mac, iPhone et iPad.', '''
<h1>Assistance</h1>
<p class="muted">iTerminal pour iPhone, iPad et Mac</p>
<p>Écrivez à <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>. Indiquez votre appareil, la version du système et la version d’iTerminal (Réglages → À propos), et ce que vous avez essayé. N’envoyez jamais de mots de passe ni de clés privées.</p>
<p>L’app dispose d’une aide intégrée dans toutes les langues prises en charge : sur iPhone et iPad dans Réglages → Aide, sur Mac dans le menu Aide (⌘?).</p>
<h2>Questions fréquentes</h2>
<p><b>La session se déconnecte quand je change d’app sur iPhone.</b> iOS suspend rapidement les apps en arrière-plan et le serveur ferme la connexion. À votre retour, iTerminal se reconnecte. Activez « Démarrer dans tmux » dans les réglages de l’hôte pour que vos programmes continuent de tourner.</p>
<p><b>Le serveur refuse ma clé RSA.</b> Les versions récentes d’OpenSSH désactivent les anciennes signatures ssh-rsa. Créez une clé ed25519 dans Clés et ajoutez-la au serveur.</p>
<p><b>Comment résilier un abonnement ?</b> App Store : dans Réglages → votre nom → Abonnements sur iPhone ou iPad, ou dans l’app App Store sur Mac. Site (version Mac) : via le lien de votre e-mail de reçu de Paddle, ou écrivez-nous.</p>
<p><b>Comment obtenir un remboursement ?</b> Voir la <a href="@B@refund/">Politique de remboursement</a>.</p>
<p><b>Comment restaurer un achat ?</b> Ouvrez iTerminal Pro dans les réglages et touchez « Restaurer les achats », avec le même compte Apple. Version de ce site (Mac) : collez la clé de licence ou le numéro de commande dans Réglages → iTerminal Pro.</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Télécharger pour Mac'
DOWNLOAD_NOTE = 'Version {v} · macOS 15 ou version ultérieure · Apple Silicon et Intel'
BUY = 'Acheter'
BUYNOTE = 'Ces boutons concernent la version Mac de ce site. Sur iPhone, iPad et dans le Mac App Store, achetez dans l’app. Pro acheté ici fonctionne aussi dans ces versions : dans l’app, touchez « Vous avez déjà iTerminal Pro ? Se connecter » et saisissez l’adresse e-mail de votre achat.'
PLANS = ['Mensuel', 'Annuel', 'À vie']
THANKS = {
    'loading': 'Récupération de votre clé de licence…',
    'pending': 'Votre paiement est encore en cours de confirmation. Nouvel essai dans quelques secondes…',
    'key': 'Votre clé de licence',
    'copy': 'Copier la clé',
    'copied': 'Copiée',
    'open': 'Ouvrir dans iTerminal',
    'plan': 'Formule',
    'how': 'Cliquez sur « Ouvrir dans iTerminal », ou collez la clé dans iTerminal → Réglages → iTerminal Pro. Conservez la clé et le numéro de commande {txn} : l’un ou l’autre réactive Pro.',
    'sub': 'L’abonnement se renouvelle automatiquement. Résiliez-le à tout moment via le lien de l’e-mail de reçu de Paddle ; Pro reste actif jusqu’à la fin de la période payée.',
    'noorder': 'Ce lien ne contient pas de numéro de commande. Si vous avez payé, écrivez-nous en joignant votre e-mail de reçu.',
    'error': 'Impossible de récupérer votre clé pour le moment. Votre paiement est en sécurité : écrivez à iterminal@usov.kz avec le numéro de commande {txn} et nous vous enverrons la clé.',
}

PAGES['thanks/'] = ('Merci pour votre achat d’iTerminal Pro', 'Votre clé de licence iTerminal Pro.', '''
<h1>Merci !</h1>
<p class="muted">Votre achat d’iTerminal Pro</p>
<div id="license" class="note"><noscript>Activez JavaScript pour voir votre clé de licence, ou écrivez à iterminal@usov.kz.</noscript></div>
''')
