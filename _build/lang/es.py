HTML_LANG = 'es'
NAME = 'Español'
LANGUAGE = 'Idioma'
NAV = ['iTerminal', 'Precios', 'Términos', 'Reembolsos', 'Privacidad', 'Soporte']
FOOT = ['Términos', 'Política de reembolso', 'Política de privacidad']
NOTE = 'Esta traducción es solo informativa. La versión jurídicamente vinculante es la <a href="@EN@">versión en inglés</a>.'
PAGES = {}

PAGES[''] = ('iTerminal: SSH, SFTP y un terminal local para Mac, iPhone y iPad', 'iTerminal es un cliente SSH y SFTP con terminal local en el Mac: pestañas, pantalla dividida, claves SSH en el llavero, tmux, reenvío de puertos y sincronización con iCloud.', '''
<h1>iTerminal</h1>
<p class="muted">SSH, SFTP y un terminal local para Mac, iPhone y iPad</p>
<p>iTerminal es una app de terminal para desarrolladores y administradores de sistemas. Conéctate a tus servidores por SSH, gestiona sus archivos por SFTP y, en el Mac, trabaja también en una shell local en la misma ventana, con pestañas y pantalla dividida.</p>

<h2>Escribe como en un editor</h2>
<p>En un terminal normal, corregir un error al principio de un comando largo obliga a pulsar la flecha una y otra vez. En iTerminal la línea de comandos funciona casi como un campo de texto.</p>
<ul>
<li><b>Cursor con un clic.</b> Haz clic en el comando que estás escribiendo (en iPhone y iPad, tócalo) y el cursor salta allí. Funciona en bash, zsh, fish, Python y otros programas con línea editable.</li>
<li><b>Borrar la selección.</b> Selecciona parte del comando y pulsa Retroceso: se borra toda la selección de una vez.</li>
<li><b>Dictado por voz.</b> Dicta un comando o cualquier texto, corrígelo si hace falta y luego insértalo o ejecútalo al instante. La voz se reconoce en el dispositivo cuando el idioma lo permite; si no, con el reconocimiento de voz de Apple. El micrófono está en la barra de teclas de iPhone y iPad; en el Mac, ⌥⌘V.</li>
<li><b>Sugerencias del historial.</b> Mientras escribes, iTerminal propone el resto del comando a partir del historial de este servidor: toca la sugerencia o pulsa ⌘→.</li>
<li><b>Barra de teclas en iPhone y iPad:</b> Esc, Tab, Ctrl, Alt, flechas, ^C y otros atajos, símbolos, fragmentos, pegar y una cuadrícula completa de teclas.</li>
</ul>
<p class="muted">Todo esto está en la versión gratuita.</p>

<h2>Asistente de IA en el terminal</h2>
<ul>
<li><b>Explica la salida.</b> Un error críptico o un log largo: un toque y el asistente explica lo que pasó a partir de las últimas pantallas de la sesión.</li>
<li><b>Sugiere un comando.</b> Describe la tarea con tus palabras, por ejemplo «encuentra los 10 archivos más grandes en /var/log», e inserta el comando sugerido en el terminal. No se ejecuta nada hasta que pulses Intro.</li>
<li><b>Apple Intelligence o Claude.</b> En dispositivos con Apple Intelligence, las solicitudes se procesan en el propio dispositivo. Si no, Claude funciona con tu propia clave de API, directamente desde tu dispositivo a Anthropic.</li>
<li><b>Agentes de IA en el servidor.</b> Un host puede iniciar Claude Code o Codex justo después de conectarse. Con tmux, el agente sigue trabajando mientras estás desconectado.</li>
</ul>
<p class="muted">El asistente de IA forma parte de iTerminal Pro; iniciar agentes es gratis.</p>

<h2>Más en iTerminal</h2>
<ul>
<li><b>Sesiones que no se pierden</b>: integración con tmux y reconexión automática.</li>
<li><b>Gestor de archivos SFTP</b> con dos paneles, arrastrar y soltar (también desde el Finder), un editor de código con resaltado de sintaxis y vista rápida de imágenes y PDF.</li>
<li><b>Una sola compra para iPhone, iPad y Mac</b>; hosts, fragmentos y claves se sincronizan con iCloud.</li>
<li><b>Sesiones SSH en pestañas</b>, pantalla dividida y envío de la entrada a varios servidores a la vez.</li>
<li><b>Fragmentos, historial de comandos</b>, búsqueda en la salida, disparadores, registros de sesión y reproducción instantánea.</li>
<li><b>Reenvío de puertos, hosts de salto</b> (ProxyJump) e importación de <code>~/.ssh/config</code>.</li>
<li><b>Terminal local en el Mac</b>: tu propia shell de inicio de sesión (zsh, bash, fish) en una pestaña, junto a tus sesiones SSH.</li>
<li><b>Claves SSH</b> (ed25519, RSA, ECDSA) guardadas en el llavero, protección con Face ID / Touch ID y comprobación de hosts conocidos.</li>
<li>Temas, fuentes (JetBrains Mono, Fira Code), 14 idiomas.</li>
</ul>

<h2>Consigue iTerminal</h2>
<div class="cards">
<div class="card"><h3>iPhone y iPad</h3><p>En el App Store. Gratis para empezar, Pro con suscripción o compra única.</p><p class="muted">Pronto en el App Store.</p></div>
<div class="card"><h3>Mac App Store</h3><p>Versión en sandbox, compras con tu Apple Account, compartidas con iPhone y iPad.</p><p class="muted">Pronto en el Mac App Store.</p></div>
<div class="card"><h3>Mac, desde esta web</h3><p>Firmada y notarizada por Apple, con acceso completo a tu Mac en el terminal local. Pro con clave de licencia.</p><p class="muted">Descarga disponible pronto.</p></div>
</div>
<p>Gratis con hasta dos sesiones a la vez. <a href="@B@pricing/">Mira qué añade Pro y cuánto cuesta →</a></p>

<h2>Privacidad</h2>
<p>Sin cuentas, sin analíticas, sin rastreo. Tus servidores, contraseñas y claves se quedan en tus dispositivos y en tu propio iCloud. <a href="@B@privacy/">Política de privacidad</a></p>
''')

PAGES['pricing/'] = ('Precios de iTerminal', 'iTerminal es gratis para empezar. iTerminal Pro: 2,99 $ al mes, 19,99 $ al año o 39,99 $ una sola vez.', '''
<h1>Precios</h1>
<p class="muted">iTerminal es gratis para empezar. Pro lo desbloquea todo.</p>

<div class="cards">
<div class="card"><h3>Gratis</h3><div class="price">$0</div><p class="muted">para siempre</p>
<ul><li>Hasta 2 sesiones a la vez</li><li>SSH, SFTP, claves, hosts conocidos</li><li>Terminal local en el Mac</li><li>Hasta 5 fragmentos, temas integrados</li></ul></div>
<div class="card"><h3>Pro mensual</h3><div class="price">$2.99</div><p class="muted">al mes, se renueva automáticamente</p></div>
<div class="card"><h3>Pro anual</h3><div class="price">$19.99</div><p class="muted">al año, se renueva automáticamente</p></div>
<div class="card"><h3>Pro de por vida</h3><div class="price">$39.99</div><p class="muted">compra única, sin suscripción</p></div>
</div>
<p class="muted">Precios en dólares estadounidenses. Los precios locales y los impuestos (IVA, impuesto sobre las ventas) se muestran al pagar y pueden variar según el país.</p>

<h2>Qué incluye Pro</h2>
<ul>
<li>Sesiones simultáneas ilimitadas</li>
<li>Pantalla dividida: dos terminales a la vez</li>
<li>Gestor de archivos de dos paneles y guardado de archivos en el editor de código</li>
<li>Reenvío de puertos y hosts de salto</li>
<li>Sincronización con iCloud de hosts, fragmentos y claves</li>
<li>Todos los temas, fuentes y tus propios temas de color</li>
<li>Fragmentos ilimitados</li>
<li>Envío de la entrada a varios servidores</li>
<li>Disparadores: resaltar y avisar según la salida</li>
<li>Asistente de IA: explica la salida y sugiere comandos</li>
<li>Disposiciones guardadas de pestañas y divisiones</li>
<li>Registros de sesión y reproducción instantánea</li>
<li>Gestor de contraseñas</li>
<li>Cada nueva función Pro en cuanto salga</li>
</ul>

<h2>Dónde comprar</h2>
<p><b>App Store (iPhone, iPad, Mac App Store):</b> compra dentro de la app. Apple gestiona el pago, las renovaciones y la cancelación; una compra sirve en todos tus dispositivos Apple con la misma Apple Account.</p>
<p><b>Versión para Mac desde esta web:</b> compra en esta web y recibe una clave de licencia para introducirla en la app. Nuestro proceso de pedidos lo lleva a cabo nuestro revendedor en línea Paddle.com. Paddle.com es el Merchant of Record de todos los pedidos de nuestra web. Paddle atiende todas las consultas de los clientes y gestiona las devoluciones. Puedes cancelar la suscripción en cualquier momento desde el enlace del correo con tu recibo; Pro sigue activo hasta el final del periodo pagado.</p>
<p>Consulta los <a href="@B@terms/">Términos</a> y la <a href="@B@refund/">Política de reembolso</a>. Preguntas: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['terms/'] = ('Términos de uso de iTerminal', 'Términos de uso y de licencia de iTerminal e iTerminal Pro.', '''
<h1>Términos de uso</h1>
<p class="muted">iTerminal para Mac, iPhone y iPad · Última actualización: 12 de diciembre de 2026</p>

<p>Estos términos se aplican a iTerminal e iTerminal Pro («la app»), creados por Dmitriy Ussov, desarrollador individual en Kazajistán, con el nombre comercial iTerminal («nosotros»). Al descargar, instalar o usar la app, los aceptas. Si no estás de acuerdo, no uses la app.</p>

<h2>1. Versiones del App Store</h2>
<p>Si obtuviste la app en el App Store o en el Mac App Store, se aplica el <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Contrato de licencia de usuario final de aplicaciones con licencia</a> de Apple, junto con estos términos en lo que no lo contradigan. Apple gestiona las compras, renovaciones, cancelaciones y reembolsos.</p>

<h2>2. Versión de la web y licencia</h2>
<p>Para la versión para Mac descargada de esta web te concedemos una licencia personal, no exclusiva e intransferible para instalar y usar la app en los Mac que poseas o controles. La versión gratuita puede usarse sin clave de licencia. Una clave de licencia Pro desbloquea las funciones Pro para la persona que la compró: en la versión para Mac de esta web, en sus Mac con sesión iniciada en su propia cuenta de iCloud y en hasta 5 de sus propios Mac sin sesión iniciada en iCloud. En las versiones del App Store, quien la compró obtiene Pro iniciando sesión allí con el correo de la compra. No puedes revender, compartir públicamente, alquilar ni sublicenciar claves de licencia, ni eliminar o eludir las comprobaciones de licencia. La app se licencia, no se vende; nos reservamos todos los derechos no concedidos expresamente.</p>

<h2>3. Compras en esta web</h2>
<p>Nuestro proceso de pedidos lo lleva a cabo nuestro revendedor en línea Paddle.com. Paddle.com es el Merchant of Record de todos los pedidos de nuestra web. Paddle atiende todas las consultas de los clientes y gestiona las devoluciones. Las compras en la web también están sujetas a los <a href="https://www.paddle.com/legal/checkout-buyer-terms">Términos para compradores de Paddle</a>. Los precios se muestran al pagar, con los impuestos aplicables.</p>
<ul>
<li><b>Las suscripciones</b> (mensuales o anuales) se renuevan automáticamente al final de cada periodo hasta que se cancelan. Puedes cancelarlas en cualquier momento desde el enlace del correo con tu recibo o escribiéndonos; Pro sigue activo hasta el final del periodo pagado.</li>
<li><b>De por vida</b> es un pago único por Pro en la versión principal actual y en todas las actualizaciones que publiquemos para ella, mientras ofrezcamos la app.</li>
<li>Los reembolsos se describen en la <a href="@B@refund/">Política de reembolso</a>.</li>
</ul>

<h2>4. Tu uso</h2>
<p>iTerminal se conecta a servidores y ejecuta los comandos que eliges. Eres responsable de tener permiso para acceder a los servidores a los que te conectas, de los comandos que ejecutas y de mantener seguras tus contraseñas y claves. No uses la app para infringir la ley ni para acceder a sistemas sin autorización.</p>

<h2>5. Servicios de terceros</h2>
<p>Las funciones opcionales usan servicios que tú controlas: iCloud (Apple) para la sincronización y Anthropic si añades tu propia clave de la API de Claude para el asistente de IA. A ellos se aplican sus propios términos. Consulta la <a href="@B@privacy/">Política de privacidad</a>.</p>

<h2>6. Actualizaciones y cambios</h2>
<p>Podemos actualizar la app y cambiar o añadir funciones. Podemos cambiar estos términos; la versión vigente está siempre en esta página, con su fecha. Si sigues usando la app después de un cambio, se aplican los nuevos términos.</p>

<h2>7. Sin garantía</h2>
<p>La app se ofrece «tal cual» y «según disponibilidad», sin garantías de ningún tipo, en la medida en que la ley lo permita. No garantizamos que funcione sin errores ni interrupciones. Haz siempre copias de seguridad de tus datos importantes.</p>

<h2>8. Limitación de responsabilidad</h2>
<p>En la medida en que la ley lo permita, no somos responsables de daños indirectos o consecuentes, pérdida de datos o lucro cesante derivados del uso de la app, y nuestra responsabilidad total se limita al importe que pagaste por la app en los 12 meses anteriores a la reclamación. Nada en estos términos limita los derechos que tengas como consumidor y que la ley no permita limitar.</p>

<h2>9. Terminación</h2>
<p>Tu licencia termina si incumples estos términos. Puedes dejar de usar la app en cualquier momento eliminándola.</p>

<h2>10. Ley aplicable y contacto</h2>
<p>Estos términos se rigen por las leyes de la República de Kazajistán, sin perjuicio de las normas imperativas de protección del consumidor de tu país. Preguntas: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['refund/'] = ('Política de reembolso de iTerminal', 'Reembolsos de iTerminal Pro: 14 días para pedidos en la web; compras en el App Store a través de Apple.', '''
<h1>Política de reembolso</h1>
<p class="muted">iTerminal Pro · Última actualización: 1 de diciembre de 2026</p>

<h2>Compras en esta web (versión para Mac)</h2>
<p>Si iTerminal Pro no te convence, puedes obtener un <b>reembolso completo en un plazo de 14 días</b> desde la compra, sin preguntas. Esto se aplica al primer pago de una suscripción mensual o anual y a la compra de por vida. Los pagos de renovación pueden reembolsarse en un plazo de 14 días desde la renovación si no has usado Pro desde entonces.</p>
<p>Para pedir un reembolso, responde al correo con tu recibo de Paddle, usa el enlace que contiene o escribe a <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> desde la dirección con la que compraste. Nuestro proceso de pedidos lo lleva a cabo nuestro revendedor en línea Paddle.com, Merchant of Record de todos los pedidos de nuestra web, que devuelve el importe al método de pago original. Después de un reembolso, la clave de licencia deja de funcionar.</p>
<p>Cancelar una suscripción detiene las renovaciones futuras; Pro sigue activo hasta el final del periodo que ya pagaste.</p>

<h2>Compras en el App Store</h2>
<p>Apple gestiona los pagos y reembolsos de las compras hechas en la app en iPhone, iPad o el Mac App Store. Pide el reembolso a Apple en <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Nosotros no podemos reembolsar compras del App Store.</p>

<p>Preguntas: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['privacy/'] = ('Política de privacidad de iTerminal', 'iTerminal no recopila datos: sin cuentas, sin analíticas, sin rastreo.', '''
<h1>Política de privacidad</h1>
<p class="muted">iTerminal para iPhone, iPad y Mac · Última actualización: 10 de diciembre de 2026</p>
<p>iTerminal es un cliente SSH y SFTP. Está diseñado para que tus datos se queden en tus dispositivos.</p>
<p><b>Qué recopilamos:</b> ningún dato personal. iTerminal no tiene servicios de analítica, publicidad, rastreo ni cuentas. La app solo se comunica con el servidor del desarrollador para comprobar una licencia Pro comprada en este sitio y, en la versión para Mac de este sitio, para buscar actualizaciones. El servidor no guarda direcciones IP.</p>
<p><b>Qué se queda en tu dispositivo:</b> los servidores que añades, las huellas de servidor de confianza y los ajustes se guardan en la base de datos de la app. Las contraseñas y claves privadas se guardan en el llavero. El historial de comandos, las notas de servidores, los registros de sesión y la clave de la API de Claude (si añades una) se quedan en el dispositivo; la clave se guarda en el llavero.</p>
<p><b>Sincronización opcional con iCloud (iTerminal Pro):</b> si la activas, tus servidores, fragmentos, nombres de claves y huellas de confianza se guardan en tu base de datos privada de iCloud (Apple CloudKit). Las contraseñas y claves van al Llavero de iCloud, con cifrado de extremo a extremo, solo si también activas eso. El desarrollador no tiene acceso a tus datos de iCloud.</p>
<p><b>Conexiones de red:</b> la app se conecta solo a los servidores que introduces, directamente desde tu dispositivo, y a Anthropic solo si usas el asistente de IA con tu propia clave de la API de Claude.</p>
<p><b>Actualizaciones y descargas (versión para Mac de este sitio):</b> aproximadamente una vez al día la app pide a nuestro servidor en Cloudflare la lista de versiones publicada en este sitio (alojado en GitHub Pages) y solo descarga una versión nueva si lo aceptas o has activado la instalación automática. La solicitud contiene solo el nombre y la versión de la app. El servidor cuenta estas comprobaciones por día y versión de la app, para saber aproximadamente cuántas copias se usan. Cuando descargas la app de este sitio, el mismo servidor cuenta la descarga (la fecha y el nombre del archivo) y te lleva al archivo. No se guarda nada más: ni dirección IP ni identificador. Cloudflare y GitHub, como cualquier alojamiento web, ven tu dirección IP. Puedes desactivar la búsqueda de actualizaciones en Ajustes → Acerca de.</p>
<p><b>Asistente de IA (opcional, iTerminal Pro):</b> con Apple Intelligence, las solicitudes se procesan en tu dispositivo. Si añades tu propia clave de la API de Claude, la salida del terminal o la tarea sobre la que preguntas se envía desde tu dispositivo directamente a Anthropic, con tu cuenta de Anthropic, solo cuando usas el asistente. Anthropic trata esos datos según su propia <a href="https://www.anthropic.com/legal/privacy">política de privacidad</a>. El desarrollador no recibe nada.</p>
<p><b>Claude Code y «Preguntar en Claude» (opcional):</b> si eliges Claude Code, la solicitud y la salida del terminal que necesita van al programa Claude Code de tu servidor (o de tu Mac, en la versión de este sitio web), que las envía a Anthropic con tu propia cuenta de Claude. «Preguntar en Claude» primero te muestra la solicitud para que la revises y edites, después la copia y abre la app de Claude o claude.ai: nada sale de tu dispositivo hasta que la pegues allí y pulses Enviar. La salida del terminal nunca se pone en un enlace.</p>
<p><b>Compras en el App Store:</b> Apple procesa las suscripciones y compras. El desarrollador no recibe datos de pago ni información personal.</p>
<p><b>Compras en esta web (versión para Mac):</b> los pedidos los procesa nuestro revendedor Paddle.com, el Merchant of Record, según la <a href="https://www.paddle.com/legal/privacy">política de privacidad de Paddle</a>. Paddle recopila tus datos de pago; nosotros nunca los vemos. Paddle comparte con nosotros lo necesario para entregar y dar soporte a tu licencia: tu nombre, dirección de correo, país, lo que compraste y la clave de licencia. Solo lo usamos para eso y para responder a tus solicitudes de soporte. La app envía la clave de licencia y un código anónimo (un hash unidireccional de tu identificador de usuario de iCloud o, en un Mac sin sesión iniciada en iCloud, de un identificador de hardware) a nuestro servidor de licencias en Cloudflare. El servidor comprueba la clave con Paddle y guarda estos códigos junto al número de pedido para saber con qué cuenta de iCloud y en qué Mac se usa la compra; no se envía ningún otro dato. La clave también se guarda en tu iCloud para que tus otros dispositivos tengan Pro.</p>
<p><b>Inicio de sesión en Pro en las versiones del App Store (opcional):</b> si compraste Pro en este sitio web, puedes iniciar sesión en las versiones para iPhone, iPad y Mac App Store con el correo de tu compra. La app envía ese correo a nuestro servidor de licencias en Cloudflare, que busca tu compra en Paddle y te envía un código de un solo uso mediante el servicio de correo Resend (según la <a href="https://resend.com/legal/privacy-policy">política de privacidad de Resend</a>). El servidor no guarda una copia del correo: solo un hash unidireccional, con las horas de los códigos del último día, para limitar cuántos correos se envían. Cuando introduces el código, el servidor guarda el código anónimo de tu cuenta de iCloud (o del dispositivo, sin iCloud) con el número de pedido, como se describe arriba. Las direcciones IP solo se usan para limitar solicitudes y no se guardan.</p>
<p><b>Terminal local en el Mac:</b> los comandos y la salida se quedan en tu Mac y la app nunca los envía a ningún sitio.</p>
<p><b>Menores:</b> la app no recopila a sabiendas información de nadie, incluidos los menores.</p>
<p><b>Eliminar datos:</b> elimina hosts y claves en la app, o elimina la app para borrarlo todo del dispositivo. Los datos de tu iCloud pueden eliminarse en los ajustes de sincronización de la app o en los ajustes de iCloud.</p>
<p><b>Cambios y contacto:</b> si esta política cambia, la nueva versión se publicará en esta página. Preguntas: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['support/'] = ('Soporte de iTerminal', 'Ayuda y contacto de iTerminal para Mac, iPhone y iPad.', '''
<h1>Soporte</h1>
<p class="muted">iTerminal para iPhone, iPad y Mac</p>
<p>Escribe a <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>. Indica tu dispositivo, la versión del sistema y la versión de iTerminal (Ajustes → Acerca de), y qué has probado. Nunca envíes contraseñas ni claves privadas.</p>
<p>La app tiene ayuda integrada en todos los idiomas compatibles: en iPhone y iPad en Ajustes → Ayuda, y en el Mac en el menú Ayuda (⌘?).</p>
<h2>Preguntas frecuentes</h2>
<p><b>La sesión se desconecta cuando cambio de app en el iPhone.</b> iOS pausa las apps en segundo plano al poco tiempo y el servidor cierra la conexión. Cuando vuelves, iTerminal se reconecta. Activa «Iniciar en tmux» en los ajustes del host para que tus programas sigan ejecutándose.</p>
<p><b>El servidor rechaza mi clave RSA.</b> Las versiones nuevas de OpenSSH desactivan las firmas ssh-rsa antiguas. Crea una clave ed25519 en Claves y añádela al servidor.</p>
<p><b>¿Cómo cancelo una suscripción?</b> App Store: en Ajustes → tu nombre → Suscripciones en el iPhone o iPad, o en la app App Store en el Mac. Web (versión para Mac): con el enlace del correo con tu recibo de Paddle, o escríbenos.</p>
<p><b>¿Cómo obtengo un reembolso?</b> Consulta la <a href="@B@refund/">Política de reembolso</a>.</p>
<p><b>¿Cómo restauro una compra?</b> Abre iTerminal Pro en Ajustes y toca «Restaurar compras», con la misma Apple Account. Versión de este sitio web (Mac): pega la clave de licencia o el número de pedido en Ajustes → iTerminal Pro.</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Descargar para Mac'
DOWNLOAD_NOTE = 'Versión {v} · macOS 15 o posterior · Apple Silicon e Intel'
BUY = 'Comprar'
BUYNOTE = 'Estos botones son para la versión para Mac de este sitio web. En iPhone, iPad y el Mac App Store, compra dentro de la app. El Pro comprado aquí también funciona en esas versiones: en la app, toca «¿Ya tienes iTerminal Pro? Inicia sesión» e introduce el correo de tu compra.'
PLANS = ['Mensual', 'Anual', 'De por vida']
THANKS = {
    'loading': 'Obteniendo tu clave de licencia…',
    'pending': 'Tu pago aún se está confirmando. Lo intentaremos de nuevo en unos segundos…',
    'key': 'Tu clave de licencia',
    'copy': 'Copiar clave',
    'copied': 'Copiada',
    'open': 'Abrir en iTerminal',
    'plan': 'Plan',
    'how': 'Haz clic en «Abrir en iTerminal» o pega la clave en iTerminal → Ajustes → iTerminal Pro. Guarda la clave y el número de pedido {txn}: cualquiera de los dos vuelve a activar Pro.',
    'sub': 'La suscripción se renueva automáticamente. Cancélala cuando quieras con el enlace del correo de recibo de Paddle; Pro sigue activo hasta el final del periodo pagado.',
    'noorder': 'Este enlace no tiene número de pedido. Si ya pagaste, escríbenos e incluye tu correo de recibo.',
    'error': 'No pudimos obtener tu clave ahora mismo. Tu pago está a salvo: escribe a iterminal@usov.kz con el número de pedido {txn} y te enviaremos la clave.',
}

PAGES['thanks/'] = ('Gracias por comprar iTerminal Pro', 'Tu clave de licencia de iTerminal Pro.', '''
<h1>¡Gracias!</h1>
<p class="muted">Tu compra de iTerminal Pro</p>
<div id="license" class="note"><noscript>Activa JavaScript para ver tu clave de licencia, o escribe a iterminal@usov.kz.</noscript></div>
''')
