HTML_LANG = 'zh-Hant'
NAME = '繁體中文'
LANGUAGE = '語言'
NAV = ['iTerminal', '價格', '條款', '退款', '隱私權', '支援']
FOOT = ['使用條款', '退款政策', '隱私權政策']
NOTE = '此譯文僅供參考，具法律效力的是<a href="@EN@">英文版本</a>。'
PAGES = {}

PAGES[''] = ('iTerminal — 適用於 Mac、iPhone 和 iPad 的 SSH、SFTP 與本機終端機', 'iTerminal 是在 Mac 上還有本機終端機的 SSH 和 SFTP 用戶端：分頁、分割畫面、儲存在鑰匙圈的 SSH 密鑰、tmux、連接埠轉送與 iCloud 同步。', '''
<h1>iTerminal</h1>
<p class="muted">適用於 Mac、iPhone 和 iPad 的 SSH、SFTP 與本機終端機</p>
<p>iTerminal 是為開發者和系統管理員打造的終端機 App。透過 SSH 連線到伺服器、透過 SFTP 管理檔案；在 Mac 上，還能在同一個視窗中使用本機 Shell，支援分頁和分割畫面。</p>

<h2>像編輯器一樣輸入</h2>
<p>在一般終端機裡，要修正長指令開頭的錯字，只能一再按方向鍵。在 iTerminal 中，命令列用起來幾乎就像一個文字欄位。</p>
<ul>
<li><b>點按移動游標。</b>在正在輸入的指令中按一下（在 iPhone 和 iPad 上點一下），游標就會跳到那裡。適用於 bash、zsh、fish、Python 及其他可編輯行的程式。</li>
<li><b>刪除所選內容。</b>選取指令的一部分並按退格鍵，所選內容會一次刪除。</li>
<li><b>語音輸入。</b>說出指令或任何文字，需要時修改，然後插入或直接執行。語言支援時在裝置上辨識語音，否則使用 Apple 的語音辨識。麥克風位於 iPhone 和 iPad 的按鍵列；在 Mac 上按 ⌥⌘V。</li>
<li><b>歷史建議。</b>輸入時，iTerminal 會根據此伺服器的歷史記錄建議指令的其餘部分：點一下建議或按 ⌘→。</li>
<li><b>iPhone 和 iPad 上的按鍵列：</b>Esc、Tab、Ctrl、Alt、方向鍵、^C 等快速鍵、符號、程式碼片段、貼上，以及完整的按鍵格。</li>
</ul>
<p class="muted">以上功能免費版皆可使用。</p>

<h2>終端機裡的 AI 助理</h2>
<ul>
<li><b>解釋輸出。</b>看不懂的錯誤或很長的記錄，點一下，助理就會根據工作階段最近的畫面說明發生了什麼事。</li>
<li><b>建議指令。</b>用自己的話描述工作，例如「找出 /var/log 中最大的 10 個檔案」，然後把建議的指令插入終端機。在你按下 Return 鍵之前不會執行任何內容。</li>
<li><b>Apple Intelligence 或 Claude。</b>在支援 Apple Intelligence 的裝置上，請求會在裝置上處理。否則使用你自己的 API 密鑰呼叫 Claude，直接從你的裝置傳送到 Anthropic。</li>
<li><b>伺服器上的 AI 代理程式。</b>主機可在登入後立即啟動 Claude Code 或 Codex。搭配 tmux，即使你中斷連線，代理程式也會繼續工作。</li>
</ul>
<p class="muted">AI 助理屬於 iTerminal Pro；啟動代理程式免費。</p>

<h2>iTerminal 的更多功能</h2>
<ul>
<li><b>不中斷的工作階段</b>：tmux 整合與自動重新連線。</li>
<li><b>SFTP 檔案管理器</b>：雙欄、拖放（也可從 Finder 拖入）、具語法標示的程式碼編輯器，以及圖片和 PDF 快速預覽。</li>
<li><b>一次購買，iPhone、iPad 和 Mac 通用</b>，主機、程式碼片段和密鑰透過 iCloud 同步。</li>
<li><b>分頁中的 SSH 工作階段</b>、分割畫面、同時對多台伺服器輸入。</li>
<li><b>程式碼片段、指令記錄</b>、輸出搜尋、觸發器、工作階段記錄與即時重播。</li>
<li><b>連接埠轉送、跳板主機</b>（ProxyJump）以及匯入 <code>~/.ssh/config</code>。</li>
<li><b>Mac 上的本機終端機</b>：在 SSH 工作階段旁的分頁中使用你自己的登入 Shell（zsh、bash、fish）。</li>
<li><b>SSH 密鑰</b>（ed25519、RSA、ECDSA）儲存在鑰匙圈，支援 Face ID / Touch ID 保護與已知主機檢查。</li>
<li>主題、字體（JetBrains Mono、Fira Code）、14 種語言。</li>
</ul>

<h2>取得 iTerminal</h2>
<div class="cards">
<div class="card"><h3>iPhone 和 iPad</h3><p>在 App Store 取得。免費開始使用，Pro 可訂閱或一次購買。</p><p class="muted">即將在 App Store 推出。</p></div>
<div class="card"><h3>Mac App Store</h3><p>沙盒版本，透過 Apple 帳號購買，與 iPhone 和 iPad 共用。</p><p class="muted">即將在 Mac App Store 推出。</p></div>
<div class="card"><h3>Mac，從本網站下載</h3><p>經 Apple 簽署並公證，本機終端機可完整存取你的 Mac。Pro 使用授權碼。</p><p class="muted">即將開放下載。</p></div>
</div>
<p>最多同時 2 個工作階段可免費使用。<a href="@B@pricing/">查看 Pro 的功能與價格 →</a></p>

<h2>隱私權</h2>
<p>沒有帳號、沒有分析、沒有追蹤。你的伺服器、密碼和密鑰只會留在你的裝置和你自己的 iCloud。<a href="@B@privacy/">隱私權政策</a></p>
''')

PAGES['pricing/'] = ('iTerminal 價格', 'iTerminal 可免費開始使用。iTerminal Pro：每月 $2.99、每年 $19.99，或一次 $39.99。', '''
<h1>價格</h1>
<p class="muted">iTerminal 可免費開始使用。Pro 解鎖所有功能。</p>

<div class="cards">
<div class="card"><h3>免費</h3><div class="price">$0</div><p class="muted">永久免費</p>
<ul><li>最多同時 2 個工作階段</li><li>SSH、SFTP、密鑰、已知主機</li><li>Mac 上的本機終端機</li><li>最多 5 個程式碼片段，內建主題</li></ul></div>
<div class="card"><h3>Pro 月訂閱</h3><div class="price">$2.99</div><p class="muted">每月，自動續訂</p></div>
<div class="card"><h3>Pro 年訂閱</h3><div class="price">$19.99</div><p class="muted">每年，自動續訂</p></div>
<div class="card"><h3>Pro 永久</h3><div class="price">$39.99</div><p class="muted">一次購買，無需訂閱</p></div>
</div>
<p class="muted">價格以美元計。當地價格與稅金（加值稅、銷售稅）會在結帳時顯示，可能因國家或地區而異。</p>

<h2>Pro 包含</h2>
<ul>
<li>不限數量的同時工作階段</li>
<li>分割畫面：同時使用兩個終端機</li>
<li>雙欄檔案管理器，以及在程式碼編輯器中儲存檔案</li>
<li>連接埠轉送與跳板主機</li>
<li>透過 iCloud 同步主機、程式碼片段和密鑰</li>
<li>所有主題、字體和自訂配色主題</li>
<li>不限數量的程式碼片段</li>
<li>同時對多台伺服器輸入</li>
<li>觸發器：依輸出標示並通知</li>
<li>AI 助理：解釋輸出、建議指令</li>
<li>儲存分頁和分割畫面的版面配置</li>
<li>工作階段記錄與即時重播</li>
<li>密碼管理器</li>
<li>日後推出的每項 Pro 新功能</li>
</ul>

<h2>購買方式</h2>
<p><b>App Store（iPhone、iPad、Mac App Store）：</b>在 App 內購買。付款、續訂和取消由 Apple 處理；一次購買即可在使用同一 Apple 帳號的所有 Apple 裝置上使用。</p>
<p><b>本網站的 Mac 版：</b>在本網站購買，你會收到一組要在 App 中輸入的授權碼。我們的訂購流程由我們的線上經銷商 Paddle.com 負責。Paddle.com 是本網站所有訂單的登記商家（Merchant of Record）。Paddle 負責處理所有客戶詢問與退貨。你可以隨時透過收據郵件中的連結取消訂閱；Pro 會維持到已付費期間結束。</p>
<p>請參閱<a href="@B@terms/">使用條款</a>和<a href="@B@refund/">退款政策</a>。問題：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['terms/'] = ('iTerminal 使用條款', 'iTerminal 和 iTerminal Pro 的使用條款與授權條款。', '''
<h1>使用條款</h1>
<p class="muted">適用於 Mac、iPhone 和 iPad 的 iTerminal · 最後更新：2026 年 12 月 12 日</p>

<p>本條款適用於由哈薩克個人開發者 Dmitriy Ussov 以 iTerminal 名義開發的 iTerminal 和 iTerminal Pro（「本 App」）（「我們」）。下載、安裝或使用本 App，即表示你同意本條款。如果你不同意，請勿使用本 App。</p>

<h2>1. App Store 版本</h2>
<p>如果你從 App Store 或 Mac App Store 取得本 App，則適用 Apple 的<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">授權應用程式終端使用者授權合約</a>，本條款在不與其牴觸的範圍內一併適用。購買、續訂、取消與退款由 Apple 處理。</p>

<h2>2. 網站版本與授權</h2>
<p>對於從本網站下載的 Mac 版，我們授予你個人、非專屬、不可轉讓的授權，可在你擁有或管理的 Mac 上安裝並使用本 App。免費版本無需授權碼即可使用。Pro 授權碼可為購買者本人解鎖 Pro 功能：僅限本網站的 Mac 版，適用於登入其本人 iCloud 帳號的自有 Mac，以及其自有的、未登入 iCloud 的最多 5 台 Mac。在 App Store 版本中，購買者使用購買時的電子郵件登入即可取得 Pro。你不得轉售、公開分享、出租或再授權授權碼，也不得移除或規避授權檢查。本 App 為授權使用而非出售；未明確授予的一切權利均由我們保留。</p>

<h2>3. 在本網站購買</h2>
<p>我們的訂購流程由我們的線上經銷商 Paddle.com 負責。Paddle.com 是本網站所有訂單的登記商家（Merchant of Record）。Paddle 負責處理所有客戶詢問與退貨。在本網站的購買亦須遵守 <a href="https://www.paddle.com/legal/checkout-buyer-terms">Paddle 買方條款</a>。價格於結帳時顯示，含適用稅金。</p>
<ul>
<li><b>訂閱</b>（月或年）會在每個週期結束時自動續訂，直到取消為止。你可以隨時透過收據郵件中的連結或聯絡我們取消；Pro 會維持到已付費期間結束。</li>
<li><b>永久</b>是一次性付款，只要我們仍提供本 App，即可在目前的主要版本及我們為其推出的所有更新中使用 Pro。</li>
<li>退款說明請見<a href="@B@refund/">退款政策</a>。</li>
</ul>

<h2>4. 你的使用</h2>
<p>iTerminal 會連線到伺服器並執行你選擇的指令。你須確保有權存取所連線的伺服器，並對你執行的指令以及密碼和密鑰的安全負責。請勿使用本 App 違反法律或未經授權存取系統。</p>

<h2>5. 第三方服務</h2>
<p>選用功能會使用由你掌控的服務：用於同步的 iCloud（Apple），以及在你為 AI 助理加入自己的 Claude API 密鑰時使用的 Anthropic。這些服務適用其各自的條款。請參閱<a href="@B@privacy/">隱私權政策</a>。</p>

<h2>6. 更新與變更</h2>
<p>我們可能更新本 App，並變更或新增功能。我們可能修改本條款；最新版本一律附上日期公布於本頁。如果你在變更後繼續使用本 App，即適用新條款。</p>

<h2>7. 不提供保證</h2>
<p>在法律允許的範圍內，本 App 依「現狀」及「現有」提供，不附任何形式的保證。我們不保證本 App 不會出錯或中斷。請務必備份重要資料。</p>

<h2>8. 責任限制</h2>
<p>在法律允許的範圍內，我們不對因使用本 App 而產生的間接或衍生性損害、資料遺失或利潤損失負責，且我們的全部責任以你在提出求償前 12 個月內為本 App 支付的金額為上限。本條款的任何內容均不限制你作為消費者依法不得限制的權利。</p>

<h2>9. 終止</h2>
<p>如果你違反本條款，你的授權即告終止。你可以隨時刪除本 App 以停止使用。</p>

<h2>10. 準據法與聯絡方式</h2>
<p>本條款受哈薩克共和國法律管轄，但不影響你所在國家的強制性消費者保護規定。問題：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['refund/'] = ('iTerminal 退款政策', 'iTerminal Pro 退款：網站訂單 14 天內；App Store 購買透過 Apple 處理。', '''
<h1>退款政策</h1>
<p class="muted">iTerminal Pro · 最後更新：2026 年 12 月 1 日</p>

<h2>在本網站購買（Mac 版）</h2>
<p>如果 iTerminal Pro 不適合你，你可以在購買後 <b>14 天內取得全額退款</b>，無需說明理由。這適用於月訂閱或年訂閱的首次付款以及永久購買。續訂付款若在續訂後未曾使用 Pro，可在續訂後 14 天內退款。</p>
<p>如需退款，請回覆 Paddle 寄出的收據郵件、使用其中的連結，或用購買時的電子郵件地址寫信至 <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>。我們的訂購流程由我們的線上經銷商 Paddle.com 負責，它是本網站所有訂單的登記商家（Merchant of Record），會將款項退回你原本的付款方式。退款後，授權碼將會失效。</p>
<p>取消訂閱會停止之後的續訂；Pro 會維持到已付費期間結束。</p>

<h2>在 App Store 購買</h2>
<p>在 iPhone、iPad 或 Mac App Store 上於 App 內進行的購買，其付款與退款由 Apple 處理。請至 <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> 向 Apple 申請退款。我們無法自行為 App Store 購買辦理退款。</p>

<p>問題：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['privacy/'] = ('iTerminal 隱私權政策', 'iTerminal 不蒐集任何資料：沒有帳號、沒有分析、沒有追蹤。', '''
<h1>隱私權政策</h1>
<p class="muted">適用於 iPhone、iPad 和 Mac 的 iTerminal · 最後更新：2026 年 12 月 10 日</p>
<p>iTerminal 是 SSH 和 SFTP 用戶端，設計上讓你的資料留在你的裝置上。</p>
<p><b>我們收集什麼：</b>不收集任何個人資料。iTerminal 沒有分析服務、廣告、追蹤和帳號。App 只在驗證本網站購買的 Pro 授權時，以及本網站提供的 Mac 版檢查更新時，才會連線到開發者的伺服器。伺服器不會儲存 IP 位址。</p>
<p><b>留在你裝置上的內容：</b>你加入的伺服器、受信任的伺服器指紋和設定儲存在 App 的資料庫中。密碼和私鑰儲存在鑰匙圈。指令記錄、伺服器備註、工作階段記錄以及 Claude API 密鑰（如果你有加入）都留在裝置上；該密鑰儲存在鑰匙圈。</p>
<p><b>選用的 iCloud 同步（iTerminal Pro）：</b>開啟後，你的伺服器、程式碼片段、密鑰名稱和受信任指紋會儲存在你的私人 iCloud 資料庫（Apple CloudKit）。只有在你也開啟該選項時，密碼和密鑰才會以端對端加密存入 iCloud 鑰匙圈。開發者無法存取你的 iCloud 資料。</p>
<p><b>網路連線：</b>本 App 只會從你的裝置直接連線到你輸入的伺服器；只有當你使用自己的 Claude API 密鑰使用 AI 助理時，才會連線到 Anthropic。</p>
<p><b>更新和下載（本網站提供的 Mac 版）：</b>App 大約每天一次向我們位於 Cloudflare 的伺服器請求本網站（託管於 GitHub Pages）發佈的版本列表，只有在你同意或開啟了自動安裝時才會下載新版本。請求只包含 App 的名稱和版本號碼。伺服器按日期和 App 版本統計這些檢查次數，以大致了解有多少份在使用。當你從本網站下載 App 時，同一伺服器會統計這次下載（日期和檔案名稱），然後把你轉到檔案。除此之外不會儲存任何內容：沒有 IP 位址，也沒有識別碼。與任何網站託管服務一樣，Cloudflare 和 GitHub 能看到你的 IP 位址。你可以在「設定」→「關於」中關閉更新檢查。</p>
<p><b>AI 助理（選用，iTerminal Pro）：</b>使用 Apple Intelligence 時，請求會在你的裝置上處理。如果你加入自己的 Claude API 密鑰，只有在你使用助理時，終端機輸出或你詢問的任務才會以你的 Anthropic 帳號從裝置直接傳送給 Anthropic。Anthropic 依其自身的<a href="https://www.anthropic.com/legal/privacy">隱私權政策</a>處理這些資料。開發者不會收到任何內容。</p>
<p><b>Claude Code 和「在 Claude 中提問」（選用）：</b>如果你選擇 Claude Code，請求及其所需的終端機輸出會交給你伺服器上（或本網站版本中你 Mac 上）的 Claude Code 程式，由它以你自己的 Claude 帳號傳送給 Anthropic。「在 Claude 中提問」會先顯示請求讓你檢查和編輯，然後拷貝它並開啟 Claude App 或 claude.ai：在你貼上並點一下傳送之前，任何內容都不會離開你的裝置。終端機輸出絕不會放進連結。</p>
<p><b>在 App Store 購買：</b>訂閱與購買由 Apple 處理。開發者不會收到付款資訊或個人資訊。</p>
<p><b>在本網站購買（Mac 版）：</b>訂單由我們的經銷商、登記商家（Merchant of Record）Paddle.com 依 <a href="https://www.paddle.com/legal/privacy">Paddle 隱私權政策</a>處理。付款資訊由 Paddle 蒐集，我們永遠不會看到。Paddle 會與我們分享提供及支援你的授權所需的資訊：你的姓名、電子郵件地址、國家或地區、購買內容和授權碼。我們僅將其用於此目的及回覆你的支援請求。本 App 會將授權碼和一個匿名代碼（你的 iCloud 使用者識別碼的單向雜湊；在未登入 iCloud 的 Mac 上則為硬體識別碼的單向雜湊）傳送到我們位於 Cloudflare 的授權伺服器。伺服器透過 Paddle 驗證授權碼，並將這些代碼與訂單編號一併保存，用於了解該購買項目用於哪個 iCloud 帳號和哪些 Mac；不會傳送其他任何資料。授權碼也會保存在你的 iCloud 中，讓你的其他裝置取得 Pro。</p>
<p><b>在 App Store 版本中登入 Pro（選用）：</b>如果你在本網站購買了 Pro，可以在 iPhone、iPad 和 Mac App Store 版本中使用購買時的電子郵件登入。App 會將該電子郵件傳送到我們位於 Cloudflare 的授權伺服器，伺服器在 Paddle 中查找你的購買紀錄，並透過郵件服務 Resend 寄送一次性驗證碼（適用 <a href="https://resend.com/legal/privacy-policy">Resend 隱私權政策</a>）。伺服器不保存電子郵件的副本，只保存其單向雜湊以及最近一天內驗證碼的寄送時間，用於限制郵件數量。輸入驗證碼後，伺服器會依上文所述，將你的 iCloud 帳號（未登入 iCloud 時為裝置）的匿名代碼與訂單編號一併保存。IP 位址僅用於限制請求次數，不會被保存。</p>
<p><b>Mac 上的本機終端機：</b>指令和輸出會留在你的 Mac 上，本 App 不會將其傳送到任何地方。</p>
<p><b>兒童：</b>本 App 不會刻意蒐集任何人的資訊，包括兒童。</p>
<p><b>刪除資料：</b>在 App 中刪除主機和密鑰，或刪除 App 以清除裝置上的所有內容。iCloud 中的資料可在 App 的同步設定或你的 iCloud 設定中刪除。</p>
<p><b>變更與聯絡：</b>如本政策有所變更，新版本將公布於本頁。問題：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['support/'] = ('iTerminal 支援', '適用於 Mac、iPhone 和 iPad 的 iTerminal 說明與聯絡方式。', '''
<h1>支援</h1>
<p class="muted">適用於 iPhone、iPad 和 Mac 的 iTerminal</p>
<p>請寫信至 <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>。請註明你的裝置、系統版本和 iTerminal 版本（設定 → 關於），以及你嘗試過的操作。切勿寄送密碼或私鑰。</p>
<p>App 內建所有支援語言的說明：在 iPhone 和 iPad 上位於 設定 → 輔助說明，在 Mac 上位於「輔助說明」選單（⌘?）。</p>
<h2>常見問題</h2>
<p><b>在 iPhone 上切換 App 時工作階段中斷。</b>iOS 會在短時間後暫停背景 App，伺服器隨即關閉連線。回到 App 時，iTerminal 會重新連線。在主機設定中開啟「在 tmux 中啟動」，可讓你的程式繼續執行。</p>
<p><b>伺服器拒絕我的 RSA 密鑰。</b>新版 OpenSSH 停用了舊的 ssh-rsa 簽章。請在「密鑰」中建立 ed25519 密鑰並加入伺服器。</p>
<p><b>如何取消訂閱？</b>App Store：在 iPhone 或 iPad 的 設定 → 你的名稱 → 訂閱項目，或在 Mac 的 App Store App 中。網站（Mac 版）：使用 Paddle 收據郵件中的連結，或寫信給我們。</p>
<p><b>如何申請退款？</b>請參閱<a href="@B@refund/">退款政策</a>。</p>
<p><b>如何回復購買項目？</b>在設定中打開 iTerminal Pro，使用同一個 Apple 帳號點一下「回復購買項目」。本網站版本（Mac）：在設定 → iTerminal Pro 中貼上授權碼或訂單編號。</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = '下載 Mac 版'
DOWNLOAD_NOTE = '版本 {v} · macOS 15 或以上版本 · Apple 晶片與 Intel'
BUY = '購買'
BUYNOTE = '這些按鈕適用於本網站的 Mac 版本。在 iPhone、iPad 和 Mac App Store 版本中，請在 App 內購買。在此購買的 Pro 也適用於這些版本：在 App 中點一下「已有 iTerminal Pro？登入」，然後輸入購買時使用的電子郵件。'
PLANS = ['按月', '按年', '終身']
THANKS = {
    'loading': '正在取得授權碼…',
    'pending': '付款仍在確認中。幾秒後將重試…',
    'key': '你的授權碼',
    'copy': '拷貝授權碼',
    'copied': '已拷貝',
    'open': '在 iTerminal 中打開',
    'plan': '方案',
    'how': '點一下「在 iTerminal 中打開」，或將授權碼貼到 iTerminal → 設定 → iTerminal Pro。請保存授權碼和訂單編號 {txn}：任一個都可以再次啟用 Pro。',
    'sub': '訂閱會自動續訂。你可以隨時透過 Paddle 收據郵件中的連結取消；Pro 會保留到已付費期間結束。',
    'noorder': '此連結中沒有訂單編號。如果你已付款，請附上收據郵件與我們聯絡。',
    'error': '目前無法取得你的授權碼。你的付款是安全的：請寫信至 iterminal@usov.kz 並附上訂單編號 {txn}，我們會把授權碼寄給你。',
}

PAGES['thanks/'] = ('感謝購買 iTerminal Pro', '你的 iTerminal Pro 授權碼。', '''
<h1>謝謝！</h1>
<p class="muted">你購買的 iTerminal Pro</p>
<div id="license" class="note"><noscript>請啟用 JavaScript 查看授權碼，或寫信至 iterminal@usov.kz。</noscript></div>
''')
