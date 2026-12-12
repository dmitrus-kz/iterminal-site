HTML_LANG = 'pt-BR'
NAME = 'Português (Brasil)'
LANGUAGE = 'Idioma'
NAV = ['iTerminal', 'Preços', 'Termos', 'Reembolsos', 'Privacidade', 'Suporte']
FOOT = ['Termos', 'Política de reembolso', 'Política de privacidade']
NOTE = 'Esta tradução é apenas informativa. A versão juridicamente vinculante é a <a href="@EN@">versão em inglês</a>.'
PAGES = {}

PAGES[''] = ('iTerminal: SSH, SFTP e um terminal local para Mac, iPhone e iPad', 'O iTerminal é um cliente SSH e SFTP com terminal local no Mac: abas, tela dividida, chaves SSH nas Chaves, tmux, encaminhamento de portas e sincronização com o iCloud.', '''
<h1>iTerminal</h1>
<p class="muted">SSH, SFTP e um terminal local para Mac, iPhone e iPad</p>
<p>O iTerminal é um app de terminal para desenvolvedores e administradores de sistemas. Conecte-se aos seus servidores por SSH, gerencie os arquivos deles por SFTP e, no Mac, trabalhe também em um shell local na mesma janela, com abas e tela dividida.</p>

<h2>Digite como num editor</h2>
<p>Num terminal comum, corrigir um erro no começo de um comando longo exige apertar a seta várias e várias vezes. No iTerminal a linha de comando funciona quase como um campo de texto.</p>
<ul>
<li><b>Cursor com um clique.</b> Clique no comando que você está digitando (no iPhone e iPad, toque nele) e o cursor vai para lá. Funciona no bash, zsh, fish, Python e outros programas com linha editável.</li>
<li><b>Apagar a seleção.</b> Selecione parte do comando e aperte Backspace: toda a seleção é apagada de uma vez.</li>
<li><b>Ditado por voz.</b> Dite um comando ou qualquer texto, corrija se precisar e depois insira ou execute na hora. A fala é reconhecida no dispositivo quando o idioma permite; caso contrário, pelo reconhecimento de fala da Apple. O microfone fica na barra de teclas do iPhone e iPad; no Mac, ⌥⌘V.</li>
<li><b>Sugestões do histórico.</b> Enquanto você digita, o iTerminal sugere o resto do comando a partir do histórico deste servidor: toque na sugestão ou aperte ⌘→.</li>
<li><b>Barra de teclas no iPhone e iPad:</b> Esc, Tab, Ctrl, Alt, setas, ^C e outros atalhos, símbolos, snippets, colar e uma grade completa de teclas.</li>
</ul>
<p class="muted">Tudo isso está na versão gratuita.</p>

<h2>Assistente de IA no terminal</h2>
<ul>
<li><b>Explica a saída.</b> Um erro enigmático ou um log longo: um toque e o assistente explica o que aconteceu com base nas últimas telas da sessão.</li>
<li><b>Sugere um comando.</b> Descreva a tarefa com suas palavras, por exemplo “encontre os 10 maiores arquivos em /var/log”, e insira o comando sugerido no terminal. Nada é executado até você apertar Enter.</li>
<li><b>Apple Intelligence ou Claude.</b> Em dispositivos com Apple Intelligence, os pedidos são processados no próprio dispositivo. Caso contrário, o Claude funciona com a sua chave de API, direto do seu dispositivo para a Anthropic.</li>
<li><b>Agentes de IA no servidor.</b> Um host pode iniciar o Claude Code ou o Codex logo após o login. Com tmux, o agente continua trabalhando enquanto você está desconectado.</li>
</ul>
<p class="muted">O assistente de IA faz parte do iTerminal Pro; iniciar agentes é grátis.</p>

<h2>E mais no iTerminal</h2>
<ul>
<li><b>Sessões que não caem</b>: integração com tmux e reconexão automática.</li>
<li><b>Gerenciador de arquivos SFTP</b> com dois painéis, arrastar e soltar (inclusive do Finder), editor de código com realce de sintaxe e visualização rápida de imagens e PDFs.</li>
<li><b>Uma só compra para iPhone, iPad e Mac</b>; hosts, snippets e chaves sincronizados pelo iCloud.</li>
<li><b>Sessões SSH em abas</b>, tela dividida e envio da digitação para vários servidores ao mesmo tempo.</li>
<li><b>Snippets, histórico de comandos</b>, busca na saída, gatilhos, registros de sessão e repetição instantânea.</li>
<li><b>Encaminhamento de portas, jump hosts</b> (ProxyJump) e importação do <code>~/.ssh/config</code>.</li>
<li><b>Terminal local no Mac</b>: seu próprio shell de login (zsh, bash, fish) em uma aba, ao lado das sessões SSH.</li>
<li><b>Chaves SSH</b> (ed25519, RSA, ECDSA) guardadas nas Chaves, proteção com Face ID / Touch ID e verificação de hosts conhecidos.</li>
<li>Temas, fontes (JetBrains Mono, Fira Code), 14 idiomas.</li>
</ul>

<h2>Baixe o iTerminal</h2>
<div class="cards">
<div class="card"><h3>iPhone e iPad</h3><p>Na App Store. Grátis para começar, Pro por assinatura ou compra única.</p><p class="muted">Em breve na App Store.</p></div>
<div class="card"><h3>Mac App Store</h3><p>Versão em sandbox, compras pela sua Apple Account, compartilhadas com iPhone e iPad.</p><p class="muted">Em breve na Mac App Store.</p></div>
<div class="card"><h3>Mac, por este site</h3><p>Assinada e autenticada pela Apple, com acesso total ao seu Mac no terminal local. Pro com chave de licença.</p><p class="muted">Download em breve.</p></div>
</div>
<p>Grátis com até duas sessões ao mesmo tempo. <a href="@B@pricing/">Veja o que o Pro oferece e quanto custa →</a></p>

<h2>Privacidade</h2>
<p>Sem contas, sem análises, sem rastreamento. Seus servidores, senhas e chaves ficam nos seus dispositivos e no seu próprio iCloud. <a href="@B@privacy/">Política de privacidade</a></p>
''')

PAGES['pricing/'] = ('Preços do iTerminal', 'O iTerminal é grátis para começar. iTerminal Pro: US$ 2,99 por mês, US$ 19,99 por ano ou US$ 39,99 uma vez.', '''
<h1>Preços</h1>
<p class="muted">O iTerminal é grátis para começar. O Pro libera tudo.</p>

<div class="cards">
<div class="card"><h3>Grátis</h3><div class="price">$0</div><p class="muted">para sempre</p>
<ul><li>Até 2 sessões ao mesmo tempo</li><li>SSH, SFTP, chaves, hosts conhecidos</li><li>Terminal local no Mac</li><li>Até 5 snippets, temas integrados</li></ul></div>
<div class="card"><h3>Pro mensal</h3><div class="price">$2.99</div><p class="muted">por mês, renovação automática</p></div>
<div class="card"><h3>Pro anual</h3><div class="price">$19.99</div><p class="muted">por ano, renovação automática</p></div>
<div class="card"><h3>Pro vitalício</h3><div class="price">$39.99</div><p class="muted">compra única, sem assinatura</p></div>
</div>
<p class="muted">Preços em dólares americanos. Preços locais e impostos (IVA, imposto sobre vendas) aparecem no pagamento e podem variar conforme o país.</p>

<h2>O que o Pro inclui</h2>
<ul>
<li>Sessões simultâneas ilimitadas</li>
<li>Tela dividida: dois terminais ao mesmo tempo</li>
<li>Gerenciador de arquivos com dois painéis e salvamento de arquivos no editor de código</li>
<li>Encaminhamento de portas e jump hosts</li>
<li>Sincronização com o iCloud de hosts, snippets e chaves</li>
<li>Todos os temas, fontes e seus próprios temas de cores</li>
<li>Snippets ilimitados</li>
<li>Envio da digitação para vários servidores</li>
<li>Gatilhos: destacar e notificar com base na saída</li>
<li>Assistente de IA: explica a saída, sugere comandos</li>
<li>Layouts salvos de abas e divisões</li>
<li>Registros de sessão e repetição instantânea</li>
<li>Gerenciador de senhas</li>
<li>Cada novo recurso Pro assim que for lançado</li>
</ul>

<h2>Onde comprar</h2>
<p><b>App Store (iPhone, iPad, Mac App Store):</b> compre dentro do app. A Apple cuida do pagamento, das renovações e do cancelamento; uma compra vale em todos os seus dispositivos Apple com a mesma Apple Account.</p>
<p><b>Versão para Mac deste site:</b> compre neste site e receba uma chave de licença para digitar no app. Nosso processo de pedidos é conduzido pelo nosso revendedor on-line Paddle.com. A Paddle.com é a Merchant of Record de todos os pedidos do nosso site. A Paddle atende todas as dúvidas dos clientes e cuida das devoluções. Você pode cancelar a assinatura a qualquer momento pelo link no e-mail do recibo; o Pro continua ativo até o fim do período pago.</p>
<p>Veja os <a href="@B@terms/">Termos</a> e a <a href="@B@refund/">Política de reembolso</a>. Dúvidas: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['terms/'] = ('Termos de uso do iTerminal', 'Termos de uso e de licença do iTerminal e do iTerminal Pro.', '''
<h1>Termos de uso</h1>
<p class="muted">iTerminal para Mac, iPhone e iPad · Última atualização: 12 de dezembro de 2026</p>

<p>Estes termos se aplicam ao iTerminal e ao iTerminal Pro (“o app”), criados por Dmitriy Ussov, desenvolvedor individual no Cazaquistão, sob o nome iTerminal (“nós”). Ao baixar, instalar ou usar o app, você concorda com eles. Se não concordar, não use o app.</p>

<h2>1. Versões da App Store</h2>
<p>Se você obteve o app na App Store ou na Mac App Store, aplica-se o <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Contrato de Licença do Usuário Final de Aplicativos Licenciados</a> da Apple, junto com estes termos no que não o contrariarem. Compras, renovações, cancelamentos e reembolsos são feitos pela Apple.</p>

<h2>2. Versão do site e licença</h2>
<p>Para a versão para Mac baixada deste site, concedemos a você uma licença pessoal, não exclusiva e intransferível para instalar e usar o app nos Macs que você possui ou controla. A versão gratuita pode ser usada sem chave de licença. Uma chave de licença Pro libera os recursos Pro para a pessoa que a comprou: na versão para Mac deste site, nos seus Macs conectados à sua própria conta do iCloud e em até 5 dos seus próprios Macs que não estejam conectados ao iCloud. Nas versões da App Store, quem comprou recebe o Pro ao entrar nelas com o e-mail da compra. Você não pode revender, compartilhar publicamente, alugar ou sublicenciar chaves de licença, nem remover ou burlar as verificações de licença. O app é licenciado, não vendido; reservamos todos os direitos não concedidos expressamente.</p>

<h2>3. Compras neste site</h2>
<p>Nosso processo de pedidos é conduzido pelo nosso revendedor on-line Paddle.com. A Paddle.com é a Merchant of Record de todos os pedidos do nosso site. A Paddle atende todas as dúvidas dos clientes e cuida das devoluções. As compras no site também estão sujeitas aos <a href="https://www.paddle.com/legal/checkout-buyer-terms">Termos do Comprador da Paddle</a>. Os preços aparecem no pagamento, com os impostos aplicáveis.</p>
<ul>
<li><b>As assinaturas</b> (mensais ou anuais) são renovadas automaticamente ao fim de cada período até serem canceladas. Você pode cancelar a qualquer momento pelo link no e-mail do recibo ou escrevendo para nós; o Pro continua ativo até o fim do período pago.</li>
<li><b>Vitalício</b> é um pagamento único pelo Pro na versão principal atual e em todas as atualizações que lançarmos para ela, enquanto oferecermos o app.</li>
<li>Os reembolsos estão descritos na <a href="@B@refund/">Política de reembolso</a>.</li>
</ul>

<h2>4. Seu uso</h2>
<p>O iTerminal se conecta a servidores e executa os comandos que você escolhe. Você é responsável por ter permissão para acessar os servidores aos quais se conecta, pelos comandos que executa e por manter suas senhas e chaves seguras. Não use o app para violar a lei ou acessar sistemas sem autorização.</p>

<h2>5. Serviços de terceiros</h2>
<p>Recursos opcionais usam serviços que você controla: o iCloud (Apple) para sincronização e a Anthropic, se você adicionar sua própria chave da API do Claude para o assistente de IA. Aplicam-se os termos deles. Veja a <a href="@B@privacy/">Política de privacidade</a>.</p>

<h2>6. Atualizações e alterações</h2>
<p>Podemos atualizar o app e alterar ou adicionar recursos. Podemos alterar estes termos; a versão em vigor está sempre nesta página, com a data. Se você continuar usando o app depois de uma alteração, valem os novos termos.</p>

<h2>7. Sem garantia</h2>
<p>O app é fornecido “no estado em que se encontra” e “conforme disponível”, sem garantias de qualquer tipo, na medida permitida por lei. Não garantimos que ele funcione sem erros ou interrupções. Sempre faça backup dos seus dados importantes.</p>

<h2>8. Limitação de responsabilidade</h2>
<p>Na medida permitida por lei, não somos responsáveis por danos indiretos ou consequenciais, perda de dados ou lucros cessantes decorrentes do uso do app, e nossa responsabilidade total se limita ao valor que você pagou pelo app nos 12 meses anteriores à reclamação. Nada nestes termos limita direitos do consumidor que a lei não permite limitar.</p>

<h2>9. Rescisão</h2>
<p>Sua licença termina se você violar estes termos. Você pode parar de usar o app a qualquer momento, apagando-o.</p>

<h2>10. Lei aplicável e contato</h2>
<p>Estes termos são regidos pelas leis da República do Cazaquistão, sem prejuízo das normas obrigatórias de proteção ao consumidor do seu país. Dúvidas: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['refund/'] = ('Política de reembolso do iTerminal', 'Reembolsos do iTerminal Pro: 14 dias para pedidos no site; compras na App Store pela Apple.', '''
<h1>Política de reembolso</h1>
<p class="muted">iTerminal Pro · Última atualização: 1º de dezembro de 2026</p>

<h2>Compras neste site (versão para Mac)</h2>
<p>Se o iTerminal Pro não servir para você, é possível obter um <b>reembolso total em até 14 dias</b> após a compra, sem precisar explicar o motivo. Isso vale para o primeiro pagamento de uma assinatura mensal ou anual e para a compra vitalícia. Pagamentos de renovação podem ser reembolsados em até 14 dias após a renovação, se você não tiver usado o Pro desde então.</p>
<p>Para pedir o reembolso, responda ao e-mail do recibo da Paddle, use o link que está nele ou escreva para <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> a partir do e-mail usado na compra. Nosso processo de pedidos é conduzido pelo nosso revendedor on-line Paddle.com, Merchant of Record de todos os pedidos do nosso site, que devolve o valor na forma de pagamento original. Depois do reembolso, a chave de licença deixa de funcionar.</p>
<p>Cancelar uma assinatura interrompe as renovações futuras; o Pro continua ativo até o fim do período já pago.</p>

<h2>Compras na App Store</h2>
<p>A Apple cuida dos pagamentos e reembolsos das compras feitas no app no iPhone, iPad ou na Mac App Store. Peça o reembolso à Apple em <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Nós mesmos não podemos reembolsar compras da App Store.</p>

<p>Dúvidas: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['privacy/'] = ('Política de privacidade do iTerminal', 'O iTerminal não coleta dados: sem contas, sem análises, sem rastreamento.', '''
<h1>Política de privacidade</h1>
<p class="muted">iTerminal para iPhone, iPad e Mac · Última atualização: 10 de dezembro de 2026</p>
<p>O iTerminal é um cliente SSH e SFTP. Ele foi feito para que seus dados fiquem nos seus dispositivos.</p>
<p><b>O que coletamos:</b> nenhum dado pessoal. O iTerminal não tem serviços de análise, publicidade, rastreamento nem contas. O app só se comunica com o servidor do desenvolvedor para verificar uma licença Pro comprada neste site e, na versão para Mac deste site, para buscar atualizações. O servidor não guarda endereços IP.</p>
<p><b>O que fica no seu dispositivo:</b> os servidores que você adiciona, as impressões digitais de servidores confiáveis e os ajustes são guardados no banco de dados do app. Senhas e chaves privadas ficam nas Chaves. Histórico de comandos, notas de servidores, registros de sessão e a chave da API do Claude (se você adicionar uma) ficam no dispositivo; a chave é guardada nas Chaves.</p>
<p><b>Sincronização opcional com o iCloud (iTerminal Pro):</b> se você ativá-la, seus servidores, snippets, nomes de chaves e impressões digitais confiáveis são guardados no seu banco de dados privado do iCloud (Apple CloudKit). Senhas e chaves vão para as Chaves do iCloud, com criptografia de ponta a ponta, só se você ativar isso também. O desenvolvedor não tem acesso aos seus dados do iCloud.</p>
<p><b>Conexões de rede:</b> o app se conecta apenas aos servidores que você informa, diretamente do seu dispositivo, e à Anthropic somente se você usar o assistente de IA com a sua própria chave da API do Claude.</p>
<p><b>Atualizações e downloads (versão para Mac deste site):</b> cerca de uma vez por dia o app pede ao nosso servidor no Cloudflare a lista de versões publicada neste site (hospedado no GitHub Pages) e só baixa uma nova versão se você concordar ou tiver ativado a instalação automática. A solicitação contém apenas o nome e a versão do app. O servidor conta essas verificações por dia e versão do app, para saber aproximadamente quantas cópias estão em uso. Quando você baixa o app deste site, o mesmo servidor conta o download (a data e o nome do arquivo) e leva você ao arquivo. Nada mais é guardado: nem endereço IP, nem identificador. O Cloudflare e o GitHub, como qualquer hospedagem, veem seu endereço IP. Você pode desativar a busca de atualizações em Ajustes → Sobre.</p>
<p><b>Assistente de IA (opcional, iTerminal Pro):</b> com o Apple Intelligence, as solicitações são processadas no seu dispositivo. Se você adicionar sua própria chave da API do Claude, a saída do terminal ou a tarefa sobre a qual você pergunta é enviada do seu dispositivo diretamente para a Anthropic, na sua conta da Anthropic, somente quando você usa o assistente. A Anthropic trata esses dados de acordo com a própria <a href="https://www.anthropic.com/legal/privacy">política de privacidade</a>. O desenvolvedor não recebe nada.</p>
<p><b>Claude Code e “Perguntar no Claude” (opcionais):</b> se você escolher o Claude Code, o pedido e a saída do terminal de que ele precisa vão para o programa Claude Code no seu servidor (ou no seu Mac, na versão deste site), que os envia à Anthropic com a sua própria conta do Claude. “Perguntar no Claude” primeiro mostra o pedido para você conferir e editar, depois o copia e abre o app Claude ou o claude.ai: nada sai do seu dispositivo até você colá-lo lá e tocar em Enviar. A saída do terminal nunca é colocada em um link.</p>
<p><b>Compras na App Store:</b> a Apple processa assinaturas e compras. O desenvolvedor não recebe dados de pagamento nem informações pessoais.</p>
<p><b>Compras neste site (versão para Mac):</b> os pedidos são processados pelo nosso revendedor Paddle.com, a Merchant of Record, de acordo com a <a href="https://www.paddle.com/legal/privacy">política de privacidade da Paddle</a>. A Paddle coleta seus dados de pagamento; nós nunca os vemos. A Paddle compartilha conosco o necessário para entregar e dar suporte à sua licença: seu nome, endereço de e-mail, país, o que você comprou e a chave de licença. Usamos isso apenas para esse fim e para responder aos seus pedidos de suporte. O app envia a chave de licença e um código anônimo (um hash unidirecional do seu identificador de usuário do iCloud ou, em um Mac não conectado ao iCloud, de um identificador de hardware) ao nosso servidor de licenças na Cloudflare. O servidor verifica a chave com a Paddle e guarda esses códigos junto com o número do pedido, para saber com qual conta do iCloud e em quais Macs a compra é usada; nenhum outro dado é enviado. A chave também fica guardada no seu iCloud, para que seus outros dispositivos recebam o Pro.</p>
<p><b>Entrar no Pro nas versões da App Store (opcional):</b> se você comprou o Pro neste site, pode entrar nele nas versões para iPhone, iPad e Mac App Store com o e-mail da sua compra. O app envia esse e-mail ao nosso servidor de licenças na Cloudflare, que procura sua compra na Paddle e envia um código de uso único pelo serviço de e-mail Resend (conforme a <a href="https://resend.com/legal/privacy-policy">política de privacidade da Resend</a>). O servidor não guarda cópia do e-mail: só um hash de mão única, com os horários dos códigos do último dia, para limitar quantos e-mails são enviados. Depois que você digita o código, o servidor guarda o código anônimo da sua conta do iCloud (ou do dispositivo, sem iCloud) com o número do pedido, como descrito acima. Endereços IP são usados apenas para limitar solicitações e não são guardados.</p>
<p><b>Terminal local no Mac:</b> comandos e saída ficam no seu Mac e nunca são enviados a lugar algum pelo app.</p>
<p><b>Crianças:</b> o app não coleta intencionalmente informações de ninguém, incluindo crianças.</p>
<p><b>Apagar dados:</b> apague hosts e chaves no app, ou apague o app para remover tudo do dispositivo. Os dados no seu iCloud podem ser removidos nos ajustes de sincronização do app ou nos ajustes do iCloud.</p>
<p><b>Alterações e contato:</b> se esta política mudar, a nova versão será publicada nesta página. Dúvidas: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['support/'] = ('Suporte do iTerminal', 'Ajuda e contato do iTerminal para Mac, iPhone e iPad.', '''
<h1>Suporte</h1>
<p class="muted">iTerminal para iPhone, iPad e Mac</p>
<p>Escreva para <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>. Informe seu dispositivo, a versão do sistema e a versão do iTerminal (Ajustes → Sobre) e o que você já tentou. Nunca envie senhas ou chaves privadas.</p>
<p>O app tem ajuda integrada em todos os idiomas compatíveis: no iPhone e iPad em Ajustes → Ajuda, e no Mac no menu Ajuda (⌘?).</p>
<h2>Perguntas frequentes</h2>
<p><b>A sessão cai quando troco de app no iPhone.</b> O iOS pausa os apps em segundo plano depois de pouco tempo, e o servidor fecha a conexão. Quando você volta, o iTerminal se reconecta. Ative “Iniciar no tmux” nos ajustes do host para que seus programas continuem rodando.</p>
<p><b>O servidor recusa minha chave RSA.</b> As versões novas do OpenSSH desativam as assinaturas ssh-rsa antigas. Crie uma chave ed25519 em Chaves e adicione-a ao servidor.</p>
<p><b>Como cancelo uma assinatura?</b> App Store: em Ajustes → seu nome → Assinaturas no iPhone ou iPad, ou no app App Store no Mac. Site (versão para Mac): pelo link no e-mail do recibo da Paddle, ou escreva para nós.</p>
<p><b>Como peço reembolso?</b> Veja a <a href="@B@refund/">Política de reembolso</a>.</p>
<p><b>Como restauro uma compra?</b> Abra o iTerminal Pro nos ajustes e toque em “Restaurar compras”, com a mesma Apple Account. Versão deste site (Mac): cole a chave de licença ou o número do pedido em Ajustes → iTerminal Pro.</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Baixar para Mac'
DOWNLOAD_NOTE = 'Versão {v} · macOS 15 ou posterior · Apple Silicon e Intel'
BUY = 'Comprar'
BUYNOTE = 'Estes botões são para a versão para Mac deste site. No iPhone, iPad e na Mac App Store, compre dentro do app. O Pro comprado aqui também funciona nessas versões: no app, toque em “Já tem o iTerminal Pro? Entrar” e digite o e-mail da sua compra.'
PLANS = ['Mensal', 'Anual', 'Vitalício']
THANKS = {
    'loading': 'Obtendo sua chave de licença…',
    'pending': 'Seu pagamento ainda está sendo confirmado. Tentando de novo em alguns segundos…',
    'key': 'Sua chave de licença',
    'copy': 'Copiar chave',
    'copied': 'Copiada',
    'open': 'Abrir no iTerminal',
    'plan': 'Plano',
    'how': 'Clique em “Abrir no iTerminal” ou cole a chave em iTerminal → Ajustes → iTerminal Pro. Guarde a chave e o número do pedido {txn}: qualquer um deles reativa o Pro.',
    'sub': 'A assinatura é renovada automaticamente. Cancele quando quiser pelo link no e-mail de recibo da Paddle; o Pro continua até o fim do período pago.',
    'noorder': 'Este link não tem número de pedido. Se você já pagou, escreva para nós e inclua o e-mail de recibo.',
    'error': 'Não foi possível obter sua chave agora. Seu pagamento está seguro: escreva para iterminal@usov.kz com o número do pedido {txn} e enviaremos a chave.',
}

PAGES['thanks/'] = ('Obrigado por comprar o iTerminal Pro', 'Sua chave de licença do iTerminal Pro.', '''
<h1>Obrigado!</h1>
<p class="muted">Sua compra do iTerminal Pro</p>
<div id="license" class="note"><noscript>Ative o JavaScript para ver sua chave de licença, ou escreva para iterminal@usov.kz.</noscript></div>
''')
