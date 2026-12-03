HTML_LANG = 'ja'
NAME = '日本語'
LANGUAGE = '言語'
NAV = ['iTerminal', '価格', '利用規約', '返金', 'プライバシー', 'サポート']
FOOT = ['利用規約', '返金ポリシー', 'プライバシーポリシー']
NOTE = 'この翻訳は参考用です。法的に有効なのは<a href="@EN@">英語版</a>です。'
PAGES = {}

PAGES[''] = ('iTerminal — Mac、iPhone、iPad 向けの SSH、SFTP、ローカルターミナル', 'iTerminal は Mac でローカルターミナルも使える SSH / SFTP クライアントです。タブ、画面分割、キーチェーンに保存される SSH 鍵、tmux、ポートフォワーディング、iCloud 同期。', '''
<h1>iTerminal</h1>
<p class="muted">Mac、iPhone、iPad 向けの SSH、SFTP、ローカルターミナル</p>
<p>iTerminal は開発者とシステム管理者のためのターミナルアプリです。SSH でサーバに接続し、SFTP でファイルを管理し、Mac では同じウインドウでローカルシェルも使えます。タブと画面分割に対応しています。</p>

<h2>エディタのように入力</h2>
<p>普通のターミナルでは、長いコマンドの先頭にある打ち間違いを直すのに矢印キーを何度も押す必要があります。iTerminal のコマンドラインは、ほとんどテキストフィールドのように扱えます。</p>
<ul>
<li><b>クリックでカーソル移動。</b>入力中のコマンドをクリック（iPhone と iPad ではタップ）すると、カーソルがそこへ移動します。bash、zsh、fish、Python など、行を編集できるプログラムで使えます。</li>
<li><b>選択範囲を削除。</b>コマンドの一部を選択して Backspace を押すと、選択範囲がまとめて削除されます。</li>
<li><b>音声で入力。</b>コマンドや任意のテキストを話し、必要なら修正してから、挿入するかそのまま実行します。言語が対応していれば音声はデバイス上で認識され、それ以外は Apple の音声認識が使われます。マイクは iPhone と iPad のキーバーに、Mac では ⌥⌘V です。</li>
<li><b>履歴からの候補。</b>入力中に、このサーバーの履歴からコマンドの続きを提案します。候補をタップするか ⌘→ を押します。</li>
<li><b>iPhone と iPad のキーバー：</b>Esc、Tab、Ctrl、Alt、矢印、^C などのショートカット、記号、スニペット、ペースト、すべてのキーを並べたキーグリッド。</li>
</ul>
<p class="muted">これらはすべて無料版で使えます。</p>

<h2>ターミナルの AI アシスタント</h2>
<ul>
<li><b>出力を説明。</b>わかりにくいエラーや長いログも、ワンタップでセッションの直近の画面をもとに何が起きたかを説明します。</li>
<li><b>コマンドを提案。</b>「/var/log で大きいファイルを 10 個探して」のように作業を言葉で伝え、提案されたコマンドをターミナルに挿入します。Enter を押すまで何も実行されません。</li>
<li><b>Apple Intelligence または Claude。</b>Apple Intelligence 対応デバイスでは、リクエストはデバイス上で処理されます。それ以外では自分の API キーで Claude を使い、デバイスから Anthropic へ直接送信されます。</li>
<li><b>サーバー上の AI エージェント。</b>ホストはログイン直後に Claude Code や Codex を起動できます。tmux を使えば、接続が切れている間もエージェントは作業を続けます。</li>
</ul>
<p class="muted">AI アシスタントは iTerminal Pro に含まれます。エージェントの起動は無料です。</p>

<h2>iTerminal のその他の機能</h2>
<ul>
<li><b>切れないセッション</b>：tmux 連携と自動再接続。</li>
<li><b>SFTP ファイルマネージャ</b>：2 ペイン表示、ドラッグ＆ドロップ（Finder からも可）、シンタックスハイライト付きコードエディタ、画像や PDF のクイックプレビュー。</li>
<li><b>iPhone、iPad、Mac で 1 回の購入</b>。ホスト、スニペット、鍵は iCloud で同期。</li>
<li><b>タブで開く SSH セッション</b>、画面分割、複数サーバへの同時入力。</li>
<li><b>スニペット、コマンド履歴</b>、出力内検索、トリガ、セッションログ、インスタントリプレイ。</li>
<li><b>ポートフォワーディング、踏み台ホスト</b>（ProxyJump）、<code>~/.ssh/config</code> の読み込み。</li>
<li><b>Mac のローカルターミナル</b>：自分のログインシェル（zsh、bash、fish）を SSH セッションと並べてタブで。</li>
<li><b>SSH 鍵</b>（ed25519、RSA、ECDSA）をキーチェーンに保存、Face ID / Touch ID による保護、既知ホストの確認。</li>
<li>テーマ、フォント（JetBrains Mono、Fira Code）、14 言語。</li>
</ul>

<h2>iTerminal を入手</h2>
<div class="cards">
<div class="card"><h3>iPhone と iPad</h3><p>App Store から。無料で始められ、Pro はサブスクリプションまたは買い切り。</p><p class="muted">App Store で近日公開。</p></div>
<div class="card"><h3>Mac App Store</h3><p>サンドボックス版。購入は Apple Account で行い、iPhone や iPad と共有されます。</p><p class="muted">Mac App Store で近日公開。</p></div>
<div class="card"><h3>Mac（このサイトから）</h3><p>Apple による署名と公証済み。ローカルターミナルで Mac にフルアクセスできます。Pro はライセンスキーで。</p><p class="muted">ダウンロードは近日公開。</p></div>
</div>
<p>同時に 2 セッションまで無料。<a href="@B@pricing/">Pro の内容と価格を見る →</a></p>

<h2>プライバシー</h2>
<p>アカウントなし、解析なし、トラッキングなし。サーバ、パスワード、鍵はあなたのデバイスとあなた自身の iCloud に残ります。<a href="@B@privacy/">プライバシーポリシー</a></p>
''')

PAGES['pricing/'] = ('iTerminal の価格', 'iTerminal は無料で始められます。iTerminal Pro：月額 $2.99、年額 $19.99、または買い切り $39.99。', '''
<h1>価格</h1>
<p class="muted">iTerminal は無料で始められます。Pro ならすべての機能が使えます。</p>

<div class="cards">
<div class="card"><h3>無料</h3><div class="price">$0</div><p class="muted">ずっと無料</p>
<ul><li>同時に 2 セッションまで</li><li>SSH、SFTP、鍵、既知ホスト</li><li>Mac のローカルターミナル</li><li>スニペット 5 件まで、内蔵テーマ</li></ul></div>
<div class="card"><h3>Pro 月額</h3><div class="price">$2.99</div><p class="muted">毎月、自動更新</p></div>
<div class="card"><h3>Pro 年額</h3><div class="price">$19.99</div><p class="muted">毎年、自動更新</p></div>
<div class="card"><h3>Pro 買い切り</h3><div class="price">$39.99</div><p class="muted">1 回の購入、サブスクリプションなし</p></div>
</div>
<p class="muted">価格は米ドルです。現地価格と税（付加価値税、売上税）は支払い時に表示され、国によって異なる場合があります。</p>

<h2>Pro に含まれるもの</h2>
<ul>
<li>無制限の同時セッション</li>
<li>画面分割：2 つのターミナルを同時に</li>
<li>2 ペインのファイルマネージャとコードエディタでのファイル保存</li>
<li>ポートフォワーディングと踏み台ホスト</li>
<li>ホスト、スニペット、鍵の iCloud 同期</li>
<li>すべてのテーマとフォント、独自のカラーテーマ</li>
<li>無制限のスニペット</li>
<li>複数サーバへの同時入力</li>
<li>トリガ：出力に応じたハイライトと通知</li>
<li>AI アシスタント：出力の説明、コマンドの提案</li>
<li>タブと分割のレイアウト保存</li>
<li>セッションログとインスタントリプレイ</li>
<li>パスワードマネージャ</li>
<li>今後追加されるすべての Pro 機能</li>
</ul>

<h2>購入方法</h2>
<p><b>App Store（iPhone、iPad、Mac App Store）：</b>アプリ内で購入します。支払い、更新、解約は Apple が処理し、1 回の購入で同じ Apple Account のすべての Apple デバイスで使えます。</p>
<p><b>このサイトの Mac 版：</b>このサイトで購入すると、アプリに入力するライセンスキーが届きます。注文手続きはオンライン販売代理店の Paddle.com が行います。Paddle.com は当サイトのすべての注文における Merchant of Record（販売者）です。お客様からのお問い合わせと返品はすべて Paddle が対応します。サブスクリプションは領収書メールのリンクからいつでも解約でき、支払い済み期間の終わりまで Pro を利用できます。</p>
<p><a href="@B@terms/">利用規約</a>と<a href="@B@refund/">返金ポリシー</a>をご覧ください。お問い合わせ：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['terms/'] = ('iTerminal 利用規約', 'iTerminal と iTerminal Pro の利用規約とライセンス条件。', '''
<h1>利用規約</h1>
<p class="muted">Mac、iPhone、iPad 用 iTerminal · 最終更新日：2026 年 12 月 2 日</p>

<p>本規約は、カザフスタンの個人開発者 Dmitriy Ussov が iTerminal の名称で提供する iTerminal および iTerminal Pro（以下「本アプリ」）に適用されます（以下「当方」）。本アプリをダウンロード、インストール、または使用することで、本規約に同意したものとみなされます。同意しない場合は本アプリを使用しないでください。</p>

<h2>1. App Store 版</h2>
<p>App Store または Mac App Store から本アプリを入手した場合は、Apple の<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">ライセンスアプリケーションのエンドユーザ使用許諾契約</a>が適用され、本規約はそれに反しない範囲で適用されます。購入、更新、解約、返金は Apple が処理します。</p>

<h2>2. ウェブサイト版とライセンス</h2>
<p>このサイトからダウンロードした Mac 版について、当方はあなたが所有または管理する Mac に本アプリをインストールして使用するための、個人的、非独占的、譲渡不能なライセンスを付与します。無料版はライセンスキーなしで使用できます。Pro ライセンスキーは、購入した本人に対し、本人の iCloud アカウントでサインインしているすべてのデバイスと、iCloud にサインインしていない本人所有の Mac 最大 5 台で Pro 機能を有効にします。ライセンスキーの転売、公開、貸与、サブライセンス、およびライセンス確認の削除や回避は禁止します。本アプリは販売ではなく使用許諾されるものであり、明示的に付与されていない権利はすべて当方に帰属します。</p>

<h2>3. このサイトでの購入</h2>
<p>注文手続きはオンライン販売代理店の Paddle.com が行います。Paddle.com は当サイトのすべての注文における Merchant of Record（販売者）です。お客様からのお問い合わせと返品はすべて Paddle が対応します。サイトでの購入には <a href="https://www.paddle.com/legal/checkout-buyer-terms">Paddle の購入者規約</a>も適用されます。価格は支払い時に、適用される税を含めて表示されます。</p>
<ul>
<li><b>サブスクリプション</b>（月額または年額）は、解約されるまで各期間の終わりに自動更新されます。領収書メールのリンクから、または当方への連絡でいつでも解約でき、支払い済み期間の終わりまで Pro を利用できます。</li>
<li><b>買い切り</b>は、当方が本アプリを提供している限り、現行のメジャーバージョンとそのために当方がリリースするすべてのアップデートで Pro を利用するための 1 回限りの支払いです。</li>
<li>返金については<a href="@B@refund/">返金ポリシー</a>をご覧ください。</li>
</ul>

<h2>4. ご利用にあたって</h2>
<p>iTerminal はサーバに接続し、あなたが選んだコマンドを実行します。接続するサーバへのアクセス権限があること、実行するコマンド、パスワードと鍵の安全な管理については、あなたが責任を負います。法律に違反する目的や、許可なくシステムにアクセスする目的で本アプリを使用しないでください。</p>

<h2>5. 第三者サービス</h2>
<p>オプション機能は、あなたが管理するサービスを利用します。同期には iCloud（Apple）、AI アシスタントに自分の Claude API キーを追加した場合は Anthropic です。これらにはそれぞれの規約が適用されます。<a href="@B@privacy/">プライバシーポリシー</a>をご覧ください。</p>

<h2>6. アップデートと変更</h2>
<p>当方は本アプリをアップデートし、機能を変更または追加することがあります。本規約を変更することがあり、最新版は常に日付とともにこのページに掲載されます。変更後も本アプリを使い続けた場合、新しい規約が適用されます。</p>

<h2>7. 無保証</h2>
<p>本アプリは、法律で認められる範囲で、いかなる保証もなく「現状のまま」かつ「提供可能な範囲で」提供されます。エラーや中断なく動作することは保証しません。重要なデータは必ずバックアップしてください。</p>

<h2>8. 責任の制限</h2>
<p>法律で認められる範囲で、当方は本アプリの使用から生じる間接的または派生的な損害、データの損失、逸失利益について責任を負わず、当方の責任の総額は、請求前 12 か月間にあなたが本アプリに支払った金額を上限とします。本規約のいかなる内容も、法律上制限できない消費者としての権利を制限するものではありません。</p>

<h2>9. 終了</h2>
<p>本規約に違反した場合、ライセンスは終了します。本アプリを削除することで、いつでも使用をやめることができます。</p>

<h2>10. 準拠法と連絡先</h2>
<p>本規約は、お住まいの国の強行的な消費者保護規定を妨げることなく、カザフスタン共和国の法律に準拠します。お問い合わせ：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['refund/'] = ('iTerminal 返金ポリシー', 'iTerminal Pro の返金：サイトでの注文は 14 日以内、App Store での購入は Apple 経由。', '''
<h1>返金ポリシー</h1>
<p class="muted">iTerminal Pro · 最終更新日：2026 年 12 月 1 日</p>

<h2>このサイトでの購入（Mac 版）</h2>
<p>iTerminal Pro が合わなかった場合、購入から <b>14 日以内であれば理由を問わず全額返金</b>を受けられます。月額または年額サブスクリプションの初回支払いと、買い切りの購入が対象です。更新時の支払いは、更新後に Pro を使用していなければ、更新から 14 日以内に返金できます。</p>
<p>返金を希望する場合は、Paddle からの領収書メールに返信するか、メール内のリンクを使うか、購入時のメールアドレスから <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> へご連絡ください。注文手続きは、当サイトのすべての注文の Merchant of Record（販売者）であるオンライン販売代理店 Paddle.com が行い、元の支払い方法に返金します。返金後、ライセンスキーは使えなくなります。</p>
<p>サブスクリプションを解約すると今後の更新が止まり、支払い済みの期間の終わりまで Pro を利用できます。</p>

<h2>App Store での購入</h2>
<p>iPhone、iPad、Mac App Store のアプリ内で行った購入の支払いと返金は Apple が処理します。返金は <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> から Apple にリクエストしてください。App Store での購入を当方が直接返金することはできません。</p>

<p>お問い合わせ：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['privacy/'] = ('iTerminal プライバシーポリシー', 'iTerminal はデータを収集しません。アカウントなし、解析なし、トラッキングなし。', '''
<h1>プライバシーポリシー</h1>
<p class="muted">iPhone、iPad、Mac 用 iTerminal · 最終更新日：2026 年 12 月 2 日</p>
<p>iTerminal は SSH / SFTP クライアントです。あなたのデータがあなたのデバイスにとどまるように作られています。</p>
<p><b>収集する情報：</b>ありません。iTerminal には解析、広告、トラッキング、アカウントがありません。開発者はアプリが通信するサーバを運用していません。</p>
<p><b>デバイスに保存されるもの：</b>追加したサーバ、信頼済みサーバのフィンガープリント、設定はアプリのデータベースに保存されます。パスワードと秘密鍵はキーチェーンに保存されます。コマンド履歴、サーバのメモ、セッションログ、Claude API キー（追加した場合）はデバイスに残り、キーはキーチェーンに保管されます。</p>
<p><b>オプションの iCloud 同期（iTerminal Pro）：</b>オンにすると、サーバ、スニペット、鍵の名前、信頼済みフィンガープリントがあなたのプライベート iCloud データベース（Apple CloudKit）に保存されます。パスワードと鍵は、それもオンにした場合に限り、エンドツーエンドで暗号化された iCloud キーチェーンに保存されます。開発者はあなたの iCloud データにアクセスできません。</p>
<p><b>ネットワーク接続：</b>アプリはあなたが入力したサーバにのみ、デバイスから直接接続します。Anthropic には、自分の Claude API キーで AI アシスタントを使う場合にのみ接続します。</p>
<p><b>AI アシスタント（オプション、iTerminal Pro）：</b>Apple Intelligence の場合、リクエストはデバイス上で処理されます。自分の Claude API キーを追加した場合、ターミナルの出力や質問したタスクは、アシスタントを使うときにのみ、あなたの Anthropic アカウントでデバイスから Anthropic に直接送信されます。Anthropic はそのデータを自社の<a href="https://www.anthropic.com/legal/privacy">プライバシーポリシー</a>に従って取り扱います。開発者は何も受け取りません。</p>
<p><b>App Store での購入：</b>サブスクリプションと購入は Apple が処理します。開発者は支払い情報や個人情報を受け取りません。</p>
<p><b>このサイトでの購入（Mac 版）：</b>注文は Merchant of Record（販売者）である販売代理店 Paddle.com が、<a href="https://www.paddle.com/legal/privacy">Paddle のプライバシーポリシー</a>に従って処理します。支払い情報は Paddle が収集し、当方が目にすることはありません。Paddle は、ライセンスの提供とサポートに必要な情報（氏名、メールアドレス、国、購入内容、ライセンスキー）を当方と共有します。当方はこれをその目的とサポートへの回答にのみ使用します。アプリはライセンスキーと匿名コード（iCloud ユーザー識別子の一方向ハッシュ。iCloud にサインインしていない Mac ではハードウェア識別子の一方向ハッシュ）を Cloudflare 上の当方のライセンスサーバーに送信します。サーバーは Paddle でキーを確認し、購入がどの iCloud アカウントとどの Mac で使われているかを把握するために、このコードを注文番号とともに保存します。それ以外のデータは送信しません。キーは、お使いのほかのデバイスでも Pro を利用できるよう、お客様の iCloud にも保存されます。</p>
<p><b>Mac のローカルターミナル：</b>コマンドと出力は Mac に残り、アプリがどこかに送信することはありません。</p>
<p><b>お子様について：</b>本アプリは、お子様を含め、誰からも意図的に情報を収集しません。</p>
<p><b>データの削除：</b>アプリでホストと鍵を削除するか、アプリを削除するとデバイスからすべて消去されます。iCloud のデータは、アプリの同期設定または iCloud の設定から削除できます。</p>
<p><b>変更とお問い合わせ：</b>本ポリシーが変更された場合、新しい版をこのページに掲載します。お問い合わせ：<a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['support/'] = ('iTerminal サポート', 'Mac、iPhone、iPad 用 iTerminal のヘルプとお問い合わせ。', '''
<h1>サポート</h1>
<p class="muted">iPhone、iPad、Mac 用 iTerminal</p>
<p><a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> までご連絡ください。デバイス、システムのバージョン、iTerminal のバージョン（設定 → 情報）、試したことをお書きください。パスワードや秘密鍵は絶対に送らないでください。</p>
<p>アプリには対応するすべての言語のヘルプが内蔵されています。iPhone と iPad では 設定 → ヘルプ、Mac ではヘルプメニュー（⌘?）から開けます。</p>
<h2>よくある質問</h2>
<p><b>iPhone で別のアプリに切り替えるとセッションが切れます。</b>iOS はバックグラウンドのアプリを短時間で一時停止し、サーバが接続を閉じます。戻ると iTerminal は再接続します。プログラムを動かし続けるには、ホストの設定で「tmux で開始」をオンにしてください。</p>
<p><b>サーバが RSA 鍵を受け付けません。</b>新しい OpenSSH では古い ssh-rsa 署名が無効になっています。「鍵」で ed25519 鍵を作成し、サーバに追加してください。</p>
<p><b>サブスクリプションを解約するには？</b>App Store：iPhone または iPad の 設定 → ユーザ名 → サブスクリプション、または Mac の App Store アプリから。サイト（Mac 版）：Paddle からの領収書メールのリンクを使うか、当方にご連絡ください。</p>
<p><b>返金を受けるには？</b><a href="@B@refund/">返金ポリシー</a>をご覧ください。</p>
<p><b>購入を復元するには？</b>設定で iTerminal Pro を開き、同じ Apple Account で「購入を復元」をタップしてください。この Web サイト版（Mac）：設定 → iTerminal Pro にライセンスキーまたは注文番号を貼り付けてください。</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Mac 版をダウンロード'
DOWNLOAD_NOTE = 'バージョン {v} · macOS 15 以降 · Apple シリコン / Intel'
BUY = '購入'
BUYNOTE = 'これらのボタンはこの Web サイトの Mac 版用です。iPhone、iPad、Mac App Store 版ではアプリ内で購入してください。ここで購入した Pro は、同じ iCloud アカウントでサインインしているデバイスであれば、それらのバージョンでも使えます。'
PLANS = ['月額', '年額', '買い切り']
THANKS = {
    'loading': 'ライセンスキーを取得しています…',
    'pending': 'お支払いを確認中です。数秒後にもう一度試します…',
    'key': 'ライセンスキー',
    'copy': 'キーをコピー',
    'copied': 'コピーしました',
    'open': 'iTerminal で開く',
    'plan': 'プラン',
    'how': '「iTerminal で開く」をクリックするか、iTerminal → 設定 → iTerminal Pro にキーを貼り付けてください。キーと注文番号 {txn} は保管してください。どちらでも Pro を再び有効にできます。',
    'sub': 'サブスクリプションは自動更新されます。Paddle からの領収書メールのリンクからいつでも解約でき、Pro は支払い済み期間の終わりまで使えます。',
    'noorder': 'このリンクには注文番号がありません。お支払い済みの場合は、領収書メールを添えてご連絡ください。',
    'error': '現在キーを取得できませんでした。お支払いは失われません。注文番号 {txn} を添えて iterminal@usov.kz までご連絡いただければ、キーをお送りします。',
}

PAGES['thanks/'] = ('iTerminal Pro をご購入いただきありがとうございます', 'iTerminal Pro のライセンスキー。', '''
<h1>ありがとうございます！</h1>
<p class="muted">iTerminal Pro のご購入</p>
<div id="license" class="note"><noscript>ライセンスキーを表示するには JavaScript を有効にするか、iterminal@usov.kz までご連絡ください。</noscript></div>
''')
