HTML_LANG = 'zh-Hans'
NAME = '简体中文'
LANGUAGE = '语言'
NAV = ['iTerminal', '价格', '条款', '退款', '隐私', '支持']
FOOT = ['使用条款', '退款政策', '隐私政策']
NOTE = '此译文仅供参考，具有法律效力的是<a href="@EN@">英文版本</a>。'
PAGES = {}

PAGES[''] = ('iTerminal — 适用于 Mac、iPhone 和 iPad 的 SSH、SFTP 与本地终端', 'iTerminal 是一款在 Mac 上还带本地终端的 SSH 和 SFTP 客户端：标签页、分屏、存储在钥匙串中的 SSH 密钥、tmux、端口转发和 iCloud 同步。', '''
<h1>iTerminal</h1>
<p class="muted">适用于 Mac、iPhone 和 iPad 的 SSH、SFTP 与本地终端</p>
<p>iTerminal 是为开发者和系统管理员打造的终端应用。通过 SSH 连接服务器，通过 SFTP 管理文件；在 Mac 上，还可以在同一窗口中使用本地 Shell，支持标签页和分屏。</p>

<h2>像编辑器一样输入</h2>
<p>在普通终端里，要改正长命令开头的错字，只能一遍遍按方向键。在 iTerminal 中，命令行用起来几乎就像一个文本框。</p>
<ul>
<li><b>点击移动光标。</b>在正在输入的命令中点击（在 iPhone 和 iPad 上轻点），光标就会跳到那里。适用于 bash、zsh、fish、Python 及其他可编辑行的程序。</li>
<li><b>删除所选内容。</b>选中命令的一部分并按退格键，所选内容会一次删除。</li>
<li><b>语音输入。</b>说出命令或任意文字，需要时修改，然后插入或直接运行。语言支持时在设备上识别语音，否则使用 Apple 的语音识别。麦克风位于 iPhone 和 iPad 的按键栏；在 Mac 上按 ⌥⌘V。</li>
<li><b>历史建议。</b>输入时，iTerminal 会根据此服务器的历史记录建议命令的剩余部分：轻点建议或按 ⌘→。</li>
<li><b>iPhone 和 iPad 上的按键栏：</b>Esc、Tab、Ctrl、Alt、方向键、^C 等快捷键、符号、代码片段、粘贴，以及完整的按键网格。</li>
</ul>
<p class="muted">以上功能免费版均可使用。</p>

<h2>终端里的 AI 助手</h2>
<ul>
<li><b>解释输出。</b>看不懂的错误或很长的日志，轻点一下，助手就会根据会话最近的屏幕内容解释发生了什么。</li>
<li><b>建议命令。</b>用自己的话描述任务，例如“找出 /var/log 中最大的 10 个文件”，然后把建议的命令插入终端。在你按下回车键之前不会运行任何内容。</li>
<li><b>Apple 智能或 Claude。</b>在支持 Apple 智能的设备上，请求在设备上处理。否则使用你自己的 API 密钥调用 Claude，直接从你的设备发送到 Anthropic。</li>
<li><b>服务器上的 AI 代理。</b>主机可以在登录后立即启动 Claude Code 或 Codex。配合 tmux，即使你断开连接，代理也会继续工作。</li>
</ul>
<p class="muted">AI 助手属于 iTerminal Pro；启动代理免费。</p>

<h2>iTerminal 的更多功能</h2>
<ul>
<li><b>不中断的会话</b>：tmux 集成和自动重新连接。</li>
<li><b>SFTP 文件管理器</b>：双栏、拖放（也可从访达拖入）、带语法高亮的代码编辑器，以及图片和 PDF 快速预览。</li>
<li><b>一次购买，iPhone、iPad 和 Mac 通用</b>，主机、代码片段和密钥通过 iCloud 同步。</li>
<li><b>标签页中的 SSH 会话</b>、分屏、同时向多台服务器输入。</li>
<li><b>代码片段、命令历史</b>、输出搜索、触发器、会话日志和即时回放。</li>
<li><b>端口转发、跳板主机</b>（ProxyJump）以及导入 <code>~/.ssh/config</code>。</li>
<li><b>Mac 上的本地终端</b>：在 SSH 会话旁的标签页中使用你自己的登录 Shell（zsh、bash、fish）。</li>
<li><b>SSH 密钥</b>（ed25519、RSA、ECDSA）存储在钥匙串中，支持面容 ID / 触控 ID 保护和已知主机校验。</li>
<li>主题、字体（JetBrains Mono、Fira Code）、14 种语言。</li>
</ul>

<h2>获取 iTerminal</h2>
<div class="cards">
<div class="card"><h3>iPhone 和 iPad</h3><p>在 App Store 获取。免费开始使用，Pro 可订阅或一次性购买。</p><p class="muted">即将登陆 App Store。</p></div>
<div class="card"><h3>Mac App Store</h3><p>沙盒版本，通过 Apple 账户购买，与 iPhone 和 iPad 共享。</p><p class="muted">即将登陆 Mac App Store。</p></div>
<div class="card"><h3>Mac，从本网站下载</h3><p>经 Apple 签名和公证，本地终端可完全访问你的 Mac。Pro 使用许可证密钥。</p><p class="muted">即将提供下载。</p></div>
</div>
<p>最多同时 2 个会话免费使用。<a href="@B@pricing/">查看 Pro 的功能和价格 →</a></p>

<h2>隐私</h2>
<p>无账户、无分析、无跟踪。你的服务器、密码和密钥只保存在你的设备和你自己的 iCloud 中。<a href="@B@privacy/">隐私政策</a></p>
''')

PAGES['pricing/'] = ('iTerminal 价格', 'iTerminal 可免费开始使用。iTerminal Pro：每月 $2.99、每年 $19.99，或一次性 $39.99。', '''
<h1>价格</h1>
<p class="muted">iTerminal 可免费开始使用。Pro 解锁全部功能。</p>

<div class="cards">
<div class="card"><h3>免费</h3><div class="price">$0</div><p class="muted">永久免费</p>
<ul><li>最多同时 2 个会话</li><li>SSH、SFTP、密钥、已知主机</li><li>Mac 上的本地终端</li><li>最多 5 个代码片段，内置主题</li></ul></div>
<div class="card"><h3>Pro 月度</h3><div class="price">$2.99</div><p class="muted">每月，自动续订</p></div>
<div class="card"><h3>Pro 年度</h3><div class="price">$19.99</div><p class="muted">每年，自动续订</p></div>
<div class="card"><h3>Pro 永久</h3><div class="price">$39.99</div><p class="muted">一次性购买，无需订阅</p></div>
</div>
<p class="muted">价格以美元计。当地价格和税费（增值税、销售税）在结账时显示，可能因国家或地区而异。</p>

<h2>Pro 包含</h2>
<ul>
<li>不限数量的同时会话</li>
<li>分屏：同时使用两个终端</li>
<li>双栏文件管理器，以及在代码编辑器中保存文件</li>
<li>端口转发和跳板主机</li>
<li>通过 iCloud 同步主机、代码片段和密钥</li>
<li>所有主题、字体以及自定义配色主题</li>
<li>不限数量的代码片段</li>
<li>同时向多台服务器输入</li>
<li>触发器：根据输出高亮和通知</li>
<li>AI 助手：解释输出、建议命令</li>
<li>保存标签页和分屏布局</li>
<li>会话日志和即时回放</li>
<li>密码管理器</li>
<li>今后推出的每一项 Pro 新功能</li>
</ul>

<h2>购买方式</h2>
<p><b>App Store（iPhone、iPad、Mac App Store）：</b>在应用内购买。付款、续订和取消由 Apple 处理；一次购买可在使用同一 Apple 账户的所有 Apple 设备上使用。</p>
<p><b>本网站的 Mac 版：</b>在本网站购买，你将获得一个在应用中输入的许可证密钥。我们的订单流程由我们的在线经销商 Paddle.com 负责。Paddle.com 是本网站所有订单的记录商家（Merchant of Record）。Paddle 负责处理所有客户咨询和退货。你可以随时通过收据邮件中的链接取消订阅；Pro 在已付费期间结束前保持有效。</p>
<p>请参阅<a href="@B@terms/">使用条款</a>和<a href="@B@refund/">退款政策</a>。问题：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['terms/'] = ('iTerminal 使用条款', 'iTerminal 和 iTerminal Pro 的使用条款与许可条款。', '''
<h1>使用条款</h1>
<p class="muted">适用于 Mac、iPhone 和 iPad 的 iTerminal · 最后更新：2026 年 12 月 12 日</p>

<p>本条款适用于由哈萨克斯坦个人开发者 Dmitriy Ussov 以 iTerminal 名义开发的 iTerminal 和 iTerminal Pro（"本应用"）（"我们"）。下载、安装或使用本应用即表示你同意本条款。如果你不同意，请不要使用本应用。</p>

<h2>1. App Store 版本</h2>
<p>如果你从 App Store 或 Mac App Store 获取本应用，则适用 Apple 的<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">许可应用程序最终用户许可协议</a>，本条款在不与其冲突的范围内同时适用。购买、续订、取消和退款由 Apple 处理。</p>

<h2>2. 网站版本与许可</h2>
<p>对于从本网站下载的 Mac 版，我们授予你一项个人的、非独占的、不可转让的许可，允许你在你拥有或控制的 Mac 上安装和使用本应用。免费版本无需许可证密钥即可使用。Pro 许可证密钥为购买者本人解锁 Pro 功能：仅限本网站的 Mac 版，适用于登录其本人 iCloud 账户的自有 Mac，以及其自有的、未登录 iCloud 的最多 5 台 Mac。在 App Store 版本中，购买者使用购买时的邮箱登录即可获得 Pro。你不得转售、公开分享、出租或再许可许可证密钥，也不得移除或绕过许可证检查。本应用是许可使用而非出售；未明确授予的所有权利均由我们保留。</p>

<h2>3. 在本网站购买</h2>
<p>我们的订单流程由我们的在线经销商 Paddle.com 负责。Paddle.com 是本网站所有订单的记录商家（Merchant of Record）。Paddle 负责处理所有客户咨询和退货。在本网站的购买还须遵守 <a href="https://www.paddle.com/legal/checkout-buyer-terms">Paddle 买家条款</a>。价格在结账时显示，含适用税费。</p>
<ul>
<li><b>订阅</b>（月度或年度）在每个周期结束时自动续订，直至取消。你可以随时通过收据邮件中的链接或联系我们取消；Pro 在已付费期间结束前保持有效。</li>
<li><b>永久</b>是一次性付款，可在我们提供本应用期间，于当前主要版本及我们为其发布的所有更新中使用 Pro。</li>
<li>退款说明见<a href="@B@refund/">退款政策</a>。</li>
</ul>

<h2>4. 你的使用</h2>
<p>iTerminal 会连接服务器并执行你选择的命令。你需要确保自己有权访问所连接的服务器，并对你执行的命令以及密码和密钥的安全负责。请勿使用本应用违反法律或未经授权访问系统。</p>

<h2>5. 第三方服务</h2>
<p>可选功能使用由你控制的服务：用于同步的 iCloud（Apple），以及在你为 AI 助手添加自己的 Claude API 密钥时使用的 Anthropic。这些服务适用其各自的条款。请参阅<a href="@B@privacy/">隐私政策</a>。</p>

<h2>6. 更新与变更</h2>
<p>我们可能会更新本应用，并更改或添加功能。我们可能会修改本条款；最新版本始终附日期发布在本页面。如果你在变更后继续使用本应用，即适用新条款。</p>

<h2>7. 免责声明</h2>
<p>在法律允许的范围内，本应用按"原样"和"现有"状态提供，不附带任何形式的保证。我们不保证本应用无错误或不中断。请务必备份重要数据。</p>

<h2>8. 责任限制</h2>
<p>在法律允许的范围内，我们不对因使用本应用而产生的间接或后果性损害、数据丢失或利润损失承担责任，且我们的全部责任以你在提出索赔前 12 个月内为本应用支付的金额为限。本条款中的任何内容均不限制你作为消费者依法不可限制的权利。</p>

<h2>9. 终止</h2>
<p>如果你违反本条款，你的许可即告终止。你可以随时删除本应用以停止使用。</p>

<h2>10. 适用法律与联系方式</h2>
<p>本条款受哈萨克斯坦共和国法律管辖，但不影响你所在国家的强制性消费者保护规定。问题：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['refund/'] = ('iTerminal 退款政策', 'iTerminal Pro 退款：网站订单 14 天内；App Store 购买通过 Apple 处理。', '''
<h1>退款政策</h1>
<p class="muted">iTerminal Pro · 最后更新：2026 年 12 月 1 日</p>

<h2>在本网站购买（Mac 版）</h2>
<p>如果 iTerminal Pro 不适合你，你可以在购买后 <b>14 天内获得全额退款</b>，无需说明理由。这适用于月度或年度订阅的首次付款以及永久购买。续订付款如果在续订后未使用过 Pro，可在续订后 14 天内退款。</p>
<p>如需退款，请回复 Paddle 发送的收据邮件、使用其中的链接，或用购买时的邮箱写信至 <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>。我们的订单流程由我们的在线经销商 Paddle.com 负责，它是本网站所有订单的记录商家（Merchant of Record），会将款项退回你的原付款方式。退款后，许可证密钥将失效。</p>
<p>取消订阅会停止之后的续订；Pro 在已付费期间结束前保持有效。</p>

<h2>在 App Store 购买</h2>
<p>在 iPhone、iPad 或 Mac App Store 上于应用内进行的购买，其付款和退款由 Apple 处理。请在 <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> 向 Apple 申请退款。我们无法自行为 App Store 购买办理退款。</p>

<p>问题：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['privacy/'] = ('iTerminal 隐私政策', 'iTerminal 不收集任何数据：无账户、无分析、无跟踪。', '''
<h1>隐私政策</h1>
<p class="muted">适用于 iPhone、iPad 和 Mac 的 iTerminal · 最后更新：2026 年 12 月 10 日</p>
<p>iTerminal 是一款 SSH 和 SFTP 客户端，其设计让你的数据始终留在你的设备上。</p>
<p><b>我们收集什么：</b>不收集任何个人数据。iTerminal 没有分析服务、广告、跟踪和账户。App 只在验证本网站购买的 Pro 许可证时，以及本网站提供的 Mac 版检查更新时，才会连接开发者的服务器。服务器不保存 IP 地址。</p>
<p><b>保存在你设备上的内容：</b>你添加的服务器、受信任的服务器指纹和设置保存在应用的数据库中。密码和私钥保存在钥匙串中。命令历史、服务器备注、会话日志以及 Claude API 密钥（如果你添加了）保留在设备上；该密钥保存在钥匙串中。</p>
<p><b>可选的 iCloud 同步（iTerminal Pro）：</b>开启后，你的服务器、代码片段、密钥名称和受信任指纹会保存在你的私有 iCloud 数据库（Apple CloudKit）中。只有在你也开启相应选项时，密码和密钥才会以端到端加密的方式存入 iCloud 钥匙串。开发者无法访问你的 iCloud 数据。</p>
<p><b>网络连接：</b>本应用只会从你的设备直接连接你输入的服务器；只有当你使用自己的 Claude API 密钥使用 AI 助手时，才会连接 Anthropic。</p>
<p><b>更新和下载（本网站提供的 Mac 版）：</b>App 大约每天一次向我们位于 Cloudflare 的服务器请求本网站（托管于 GitHub Pages）发布的版本列表，只有在你同意或开启了自动安装时才会下载新版本。请求只包含 App 的名称和版本号。服务器按日期和 App 版本统计这些检查次数，以大致了解有多少份在使用。当你从本网站下载 App 时，同一服务器会统计这次下载（日期和文件名），然后把你转到文件。除此之外不保存任何内容：没有 IP 地址，也没有标识符。与任何网站托管服务一样，Cloudflare 和 GitHub 能看到你的 IP 地址。你可以在“设置”→“关于”中关闭更新检查。</p>
<p><b>AI 助手（可选，iTerminal Pro）：</b>使用 Apple 智能时，请求在你的设备上处理。如果你添加了自己的 Claude API 密钥，只有在你使用助手时，终端输出或你询问的任务才会以你的 Anthropic 账户从设备直接发送给 Anthropic。Anthropic 按照其自身的<a href="https://www.anthropic.com/legal/privacy">隐私政策</a>处理这些数据。开发者不会收到任何内容。</p>
<p><b>Claude Code 和“在 Claude 中提问”（可选）：</b>如果你选择 Claude Code，请求及其所需的终端输出会交给你服务器上（或本网站版本中你 Mac 上）的 Claude Code 程序，由它以你自己的 Claude 账户发送给 Anthropic。“在 Claude 中提问”会先显示请求供你检查和编辑，然后复制它并打开 Claude 应用或 claude.ai：在你粘贴并点按发送之前，任何内容都不会离开你的设备。终端输出绝不会放进链接。</p>
<p><b>在 App Store 购买：</b>订阅和购买由 Apple 处理。开发者不会收到付款信息或个人信息。</p>
<p><b>在本网站购买（Mac 版）：</b>订单由我们的经销商、记录商家（Merchant of Record）Paddle.com 按照 <a href="https://www.paddle.com/legal/privacy">Paddle 隐私政策</a>处理。付款信息由 Paddle 收集，我们从不会看到。Paddle 会与我们共享提供和支持你的许可证所需的信息：你的姓名、电子邮件地址、国家或地区、购买内容和许可证密钥。我们仅将其用于此目的以及回复你的支持请求。本应用会将许可证密钥和一个匿名代码（你的 iCloud 用户标识符的单向哈希；在未登录 iCloud 的 Mac 上则为硬件标识符的单向哈希）发送到我们位于 Cloudflare 的许可证服务器。服务器通过 Paddle 验证密钥，并将这些代码与订单号一起保存，用于了解该购买用于哪个 iCloud 账户和哪些 Mac；不会发送其他任何数据。密钥还会保存在你的 iCloud 中，以便你的其他设备获得 Pro。</p>
<p><b>在 App Store 版本中登录 Pro（可选）：</b>如果你在本网站购买了 Pro，可以在 iPhone、iPad 和 Mac App Store 版本中使用购买时的邮箱登录。App 会把该邮箱发送到我们位于 Cloudflare 的许可证服务器，服务器在 Paddle 中查找你的购买记录，并通过邮件服务 Resend 发送一次性验证码（适用 <a href="https://resend.com/legal/privacy-policy">Resend 隐私政策</a>）。服务器不保存邮箱的副本，只保存其单向哈希以及最近一天内验证码的发送时间，用于限制邮件数量。输入验证码后，服务器会按上文所述，将你的 iCloud 账户（未登录 iCloud 时为设备）的匿名代码与订单号一起保存。IP 地址仅用于限制请求次数，不会被保存。</p>
<p><b>Mac 上的本地终端：</b>命令和输出保留在你的 Mac 上，本应用不会将其发送到任何地方。</p>
<p><b>儿童：</b>本应用不会有意收集任何人的信息，包括儿童。</p>
<p><b>删除数据：</b>在应用中删除主机和密钥，或删除应用以清除设备上的全部内容。iCloud 中的数据可在应用的同步设置或你的 iCloud 设置中删除。</p>
<p><b>变更与联系：</b>如本政策有变更，新版本将发布在本页面。问题：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['support/'] = ('iTerminal 支持', '适用于 Mac、iPhone 和 iPad 的 iTerminal 帮助与联系方式。', '''
<h1>支持</h1>
<p class="muted">适用于 iPhone、iPad 和 Mac 的 iTerminal</p>
<p>请写信至 <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>。请注明你的设备、系统版本和 iTerminal 版本（设置 → 关于），以及你尝试过的操作。切勿发送密码或私钥。</p>
<p>应用内置所有支持语言的帮助：在 iPhone 和 iPad 上位于 设置 → 帮助，在 Mac 上位于"帮助"菜单（⌘?）。</p>
<h2>常见问题</h2>
<p><b>在 iPhone 上切换应用时会话断开。</b>iOS 会在短时间后暂停后台应用，服务器随之关闭连接。返回时 iTerminal 会重新连接。在主机设置中开启"在 tmux 中启动"，可让你的程序继续运行。</p>
<p><b>服务器拒绝我的 RSA 密钥。</b>新版 OpenSSH 停用了旧的 ssh-rsa 签名。请在"密钥"中创建 ed25519 密钥并将其添加到服务器。</p>
<p><b>如何取消订阅？</b>App Store：在 iPhone 或 iPad 的 设置 → 你的姓名 → 订阅 中，或在 Mac 的 App Store 应用中。网站（Mac 版）：使用 Paddle 收据邮件中的链接，或写信给我们。</p>
<p><b>如何申请退款？</b>请参阅<a href="@B@refund/">退款政策</a>。</p>
<p><b>如何恢复购买？</b>在设置中打开 iTerminal Pro，使用同一 Apple 账户轻点"恢复购买"。本网站版本（Mac）：在设置 → iTerminal Pro 中粘贴许可证密钥或订单号。</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = '下载 Mac 版'
DOWNLOAD_NOTE = '版本 {v} · macOS 15 或更高版本 · Apple 芯片和 Intel'
BUY = '购买'
BUYNOTE = '这些按钮适用于本网站的 Mac 版本。在 iPhone、iPad 和 Mac App Store 版本中，请在 App 内购买。在此购买的 Pro 也适用于这些版本：在 App 中轻点“已有 iTerminal Pro？登录”，然后输入购买时使用的邮箱。'
PLANS = ['按月', '按年', '终身']
THANKS = {
    'loading': '正在获取许可证密钥…',
    'pending': '付款仍在确认中。几秒后将重试…',
    'key': '你的许可证密钥',
    'copy': '复制密钥',
    'copied': '已复制',
    'open': '在 iTerminal 中打开',
    'plan': '方案',
    'how': '点击“在 iTerminal 中打开”，或将密钥粘贴到 iTerminal → 设置 → iTerminal Pro。请保存密钥和订单号 {txn}：任意一个都可以再次激活 Pro。',
    'sub': '订阅会自动续期。你可以随时通过 Paddle 收据邮件中的链接取消；Pro 会保留到已付费周期结束。',
    'noorder': '此链接中没有订单号。如果你已付款，请附上收据邮件联系我们。',
    'error': '暂时无法获取你的密钥。你的付款是安全的：请写信至 iterminal@usov.kz 并附上订单号 {txn}，我们会把密钥发给你。',
}

PAGES['thanks/'] = ('感谢购买 iTerminal Pro', '你的 iTerminal Pro 许可证密钥。', '''
<h1>谢谢！</h1>
<p class="muted">你购买的 iTerminal Pro</p>
<div id="license" class="note"><noscript>请启用 JavaScript 查看许可证密钥，或写信至 iterminal@usov.kz。</noscript></div>
''')
