HTML_LANG = 'ko'
NAME = '한국어'
LANGUAGE = '언어'
NAV = ['iTerminal', '가격', '이용 약관', '환불', '개인정보', '지원']
FOOT = ['이용 약관', '환불 정책', '개인정보 처리방침']
NOTE = '이 번역은 참고용입니다. 법적 효력은 <a href="@EN@">영어 버전</a>에 있습니다.'
PAGES = {}

PAGES[''] = ('iTerminal — Mac, iPhone, iPad용 SSH, SFTP 및 로컬 터미널', 'iTerminal은 Mac에서 로컬 터미널도 쓸 수 있는 SSH 및 SFTP 클라이언트입니다. 탭, 화면 분할, 키체인에 저장되는 SSH 키, tmux, 포트 포워딩, iCloud 동기화.', '''
<h1>iTerminal</h1>
<p class="muted">Mac, iPhone, iPad용 SSH, SFTP 및 로컬 터미널</p>
<p>iTerminal은 개발자와 시스템 관리자를 위한 터미널 앱입니다. SSH로 서버에 접속하고, SFTP로 파일을 관리하고, Mac에서는 같은 윈도우에서 로컬 셸도 사용할 수 있습니다. 탭과 화면 분할을 지원합니다.</p>

<h2>편집기처럼 입력</h2>
<p>일반 터미널에서는 긴 명령어 앞부분의 오타를 고치려면 화살표 키를 여러 번 눌러야 합니다. iTerminal의 명령줄은 거의 텍스트 필드처럼 동작합니다.</p>
<ul>
<li><b>클릭으로 커서 이동.</b> 입력 중인 명령어를 클릭하면(iPhone과 iPad에서는 탭) 커서가 그 위치로 이동합니다. bash, zsh, fish, Python 등 줄 편집이 되는 프로그램에서 작동합니다.</li>
<li><b>선택 영역 삭제.</b> 명령어의 일부를 선택하고 Backspace를 누르면 선택한 부분이 한 번에 지워집니다.</li>
<li><b>음성으로 입력.</b> 명령어나 원하는 텍스트를 말하고, 필요하면 고친 뒤 삽입하거나 바로 실행합니다. 언어가 지원하면 음성은 기기에서 인식되고, 그렇지 않으면 Apple 음성 인식이 사용됩니다. 마이크는 iPhone과 iPad의 키 막대에 있고, Mac에서는 ⌥⌘V입니다.</li>
<li><b>기록 기반 제안.</b> 입력하는 동안 이 서버의 기록에서 명령어의 나머지를 제안합니다. 제안을 탭하거나 ⌘→를 누르세요.</li>
<li><b>iPhone과 iPad의 키 막대:</b> Esc, Tab, Ctrl, Alt, 화살표, ^C 등 단축키, 기호, 스니펫, 붙여넣기, 전체 키 그리드.</li>
</ul>
<p class="muted">모두 무료 버전에 포함되어 있습니다.</p>

<h2>터미널 속 AI 어시스턴트</h2>
<ul>
<li><b>출력 설명.</b> 알 수 없는 오류나 긴 로그도 한 번 탭하면 세션의 최근 화면을 바탕으로 무슨 일이 있었는지 설명합니다.</li>
<li><b>명령어 제안.</b> “/var/log에서 가장 큰 파일 10개 찾기”처럼 작업을 말로 설명하고, 제안된 명령어를 터미널에 삽입하세요. Enter를 누르기 전에는 아무것도 실행되지 않습니다.</li>
<li><b>Apple Intelligence 또는 Claude.</b> Apple Intelligence를 지원하는 기기에서는 요청이 기기에서 처리됩니다. 그 밖에는 나의 API 키로 Claude를 사용하며, 기기에서 Anthropic으로 직접 전송됩니다.</li>
<li><b>서버의 AI 에이전트.</b> 호스트는 로그인 직후 Claude Code나 Codex를 실행할 수 있습니다. tmux를 쓰면 연결이 끊긴 동안에도 에이전트가 계속 작업합니다.</li>
</ul>
<p class="muted">AI 어시스턴트는 iTerminal Pro에 포함되며, 에이전트 실행은 무료입니다.</p>

<h2>iTerminal의 다른 기능</h2>
<ul>
<li><b>끊기지 않는 세션</b>: tmux 연동과 자동 재연결.</li>
<li><b>SFTP 파일 관리자</b>: 두 개의 패널, 드래그 앤 드롭(Finder에서도), 구문 강조 코드 편집기, 이미지와 PDF 빠른 미리보기.</li>
<li><b>iPhone, iPad, Mac에서 한 번의 구입</b>으로 사용하고, 호스트·스니펫·키는 iCloud로 동기화.</li>
<li><b>탭으로 여는 SSH 세션</b>, 화면 분할, 여러 서버에 동시 입력.</li>
<li><b>스니펫, 명령 기록</b>, 출력 검색, 트리거, 세션 로그, 즉시 재생.</li>
<li><b>포트 포워딩, 점프 호스트</b>(ProxyJump), <code>~/.ssh/config</code> 가져오기.</li>
<li><b>Mac의 로컬 터미널</b>: 내 로그인 셸(zsh, bash, fish)을 SSH 세션 옆 탭에서.</li>
<li><b>SSH 키</b>(ed25519, RSA, ECDSA)를 키체인에 보관, Face ID / Touch ID 보호, 알려진 호스트 확인.</li>
<li>테마, 글꼴(JetBrains Mono, Fira Code), 14개 언어.</li>
</ul>

<h2>iTerminal 받기</h2>
<div class="cards">
<div class="card"><h3>iPhone 및 iPad</h3><p>App Store에서. 무료로 시작하고, Pro는 구독 또는 일회성 구입으로.</p><p class="muted">곧 App Store에 출시됩니다.</p></div>
<div class="card"><h3>Mac App Store</h3><p>샌드박스 버전. Apple 계정으로 구입하며 iPhone, iPad와 공유됩니다.</p><p class="muted">곧 Mac App Store에 출시됩니다.</p></div>
<div class="card"><h3>Mac, 이 웹사이트에서</h3><p>Apple의 서명 및 공증을 받았고, 로컬 터미널에서 Mac에 완전히 접근할 수 있습니다. Pro는 라이선스 키로.</p><p class="muted">곧 다운로드할 수 있습니다.</p></div>
</div>
<p>동시에 2개 세션까지 무료. <a href="@B@pricing/">Pro의 기능과 가격 보기 →</a></p>

<h2>개인정보 보호</h2>
<p>계정 없음, 분석 없음, 추적 없음. 서버, 암호, 키는 내 기기와 내 iCloud에만 남습니다. <a href="@B@privacy/">개인정보 처리방침</a></p>
''')

PAGES['pricing/'] = ('iTerminal 가격', 'iTerminal은 무료로 시작할 수 있습니다. iTerminal Pro: 월 $2.99, 연 $19.99 또는 한 번 $39.99.', '''
<h1>가격</h1>
<p class="muted">iTerminal은 무료로 시작할 수 있습니다. Pro는 모든 기능을 엽니다.</p>

<div class="cards">
<div class="card"><h3>무료</h3><div class="price">$0</div><p class="muted">영구 무료</p>
<ul><li>동시에 최대 2개 세션</li><li>SSH, SFTP, 키, 알려진 호스트</li><li>Mac의 로컬 터미널</li><li>스니펫 최대 5개, 기본 테마</li></ul></div>
<div class="card"><h3>Pro 월간</h3><div class="price">$2.99</div><p class="muted">매월, 자동 갱신</p></div>
<div class="card"><h3>Pro 연간</h3><div class="price">$19.99</div><p class="muted">매년, 자동 갱신</p></div>
<div class="card"><h3>Pro 평생</h3><div class="price">$39.99</div><p class="muted">일회성 구입, 구독 없음</p></div>
</div>
<p class="muted">가격은 미국 달러 기준입니다. 현지 가격과 세금(부가가치세, 판매세)은 결제 시 표시되며 국가에 따라 다를 수 있습니다.</p>

<h2>Pro에 포함된 기능</h2>
<ul>
<li>무제한 동시 세션</li>
<li>화면 분할: 터미널 두 개를 동시에</li>
<li>두 패널 파일 관리자 및 코드 편집기에서 파일 저장</li>
<li>포트 포워딩과 점프 호스트</li>
<li>호스트, 스니펫, 키의 iCloud 동기화</li>
<li>모든 테마와 글꼴, 나만의 색상 테마</li>
<li>무제한 스니펫</li>
<li>여러 서버에 동시 입력</li>
<li>트리거: 출력에 따라 강조 표시 및 알림</li>
<li>AI 어시스턴트: 출력 설명, 명령 제안</li>
<li>탭과 분할 레이아웃 저장</li>
<li>세션 로그와 즉시 재생</li>
<li>암호 관리자</li>
<li>앞으로 나올 모든 Pro 기능</li>
</ul>

<h2>구입 방법</h2>
<p><b>App Store(iPhone, iPad, Mac App Store):</b> 앱 안에서 구입합니다. 결제, 갱신, 취소는 Apple이 처리하며, 한 번 구입하면 같은 Apple 계정의 모든 Apple 기기에서 사용할 수 있습니다.</p>
<p><b>이 웹사이트의 Mac 버전:</b> 이 사이트에서 구입하면 앱에 입력할 라이선스 키를 받습니다. 주문 절차는 온라인 리셀러인 Paddle.com이 진행합니다. Paddle.com은 당사 웹사이트의 모든 주문에 대한 Merchant of Record(판매자)입니다. 모든 고객 문의와 반품은 Paddle이 처리합니다. 구독은 영수증 이메일의 링크로 언제든지 취소할 수 있으며, 결제한 기간이 끝날 때까지 Pro가 유지됩니다.</p>
<p><a href="@B@terms/">이용 약관</a>과 <a href="@B@refund/">환불 정책</a>을 참고하세요. 문의: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['terms/'] = ('iTerminal 이용 약관', 'iTerminal 및 iTerminal Pro의 이용 약관과 라이선스 조건.', '''
<h1>이용 약관</h1>
<p class="muted">Mac, iPhone, iPad용 iTerminal · 최종 업데이트: 2026년 12월 12일</p>

<p>본 약관은 카자흐스탄의 개인 개발자 Dmitriy Ussov가 iTerminal이라는 이름으로 제공하는 iTerminal 및 iTerminal Pro(이하 "앱")에 적용됩니다(이하 "당사"). 앱을 다운로드, 설치 또는 사용하면 본 약관에 동의하는 것입니다. 동의하지 않으면 앱을 사용하지 마세요.</p>

<h2>1. App Store 버전</h2>
<p>App Store 또는 Mac App Store에서 앱을 받은 경우 Apple의 <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">라이선스 응용 프로그램 최종 사용자 사용권 계약</a>이 적용되며, 본 약관은 그와 상충하지 않는 범위에서 함께 적용됩니다. 구입, 갱신, 취소, 환불은 Apple이 처리합니다.</p>

<h2>2. 웹사이트 버전과 라이선스</h2>
<p>이 웹사이트에서 다운로드한 Mac 버전에 대해, 당사는 귀하가 소유하거나 관리하는 Mac에 앱을 설치하고 사용할 수 있는 개인적, 비독점적, 양도 불가능한 라이선스를 부여합니다. 무료 버전은 라이선스 키 없이 사용할 수 있습니다. Pro 라이선스 키는 이를 구입한 본인에게, 이 웹사이트의 Mac 버전에서, 본인의 iCloud 계정으로 로그인한 본인의 Mac과 iCloud에 로그인하지 않은 본인 소유 Mac 최대 5대에서 Pro 기능을 활성화합니다. App Store 버전에서는 구입한 사람이 구입한 이메일로 로그인하면 Pro를 사용할 수 있습니다. 라이선스 키를 재판매, 공개 공유, 대여 또는 재라이선스하거나, 라이선스 확인을 제거하거나 우회해서는 안 됩니다. 앱은 판매가 아니라 사용 허가되며, 명시적으로 부여되지 않은 모든 권리는 당사에 있습니다.</p>

<h2>3. 이 웹사이트에서의 구입</h2>
<p>주문 절차는 온라인 리셀러인 Paddle.com이 진행합니다. Paddle.com은 당사 웹사이트의 모든 주문에 대한 Merchant of Record(판매자)입니다. 모든 고객 문의와 반품은 Paddle이 처리합니다. 웹사이트에서의 구입에는 <a href="https://www.paddle.com/legal/checkout-buyer-terms">Paddle 구매자 약관</a>도 적용됩니다. 가격은 결제 시 해당 세금을 포함해 표시됩니다.</p>
<ul>
<li><b>구독</b>(월간 또는 연간)은 취소할 때까지 각 기간이 끝날 때 자동으로 갱신됩니다. 영수증 이메일의 링크나 당사에 연락해 언제든지 취소할 수 있으며, 결제한 기간이 끝날 때까지 Pro가 유지됩니다.</li>
<li><b>평생</b>은 당사가 앱을 제공하는 동안, 현재 메이저 버전과 그 버전용으로 출시하는 모든 업데이트에서 Pro를 사용하기 위한 일회성 결제입니다.</li>
<li>환불은 <a href="@B@refund/">환불 정책</a>에 설명되어 있습니다.</li>
</ul>

<h2>4. 귀하의 사용</h2>
<p>iTerminal은 서버에 접속해 귀하가 선택한 명령을 실행합니다. 접속하는 서버에 대한 접근 권한, 실행하는 명령, 암호와 키의 안전한 보관은 귀하의 책임입니다. 법을 위반하거나 허가 없이 시스템에 접근하는 데 앱을 사용하지 마세요.</p>

<h2>5. 제3자 서비스</h2>
<p>선택 기능은 귀하가 관리하는 서비스를 사용합니다. 동기화에는 iCloud(Apple), AI 어시스턴트에 귀하의 Claude API 키를 추가한 경우에는 Anthropic입니다. 이들에는 각자의 약관이 적용됩니다. <a href="@B@privacy/">개인정보 처리방침</a>을 참고하세요.</p>

<h2>6. 업데이트 및 변경</h2>
<p>당사는 앱을 업데이트하고 기능을 변경하거나 추가할 수 있습니다. 본 약관을 변경할 수 있으며, 최신 버전은 항상 날짜와 함께 이 페이지에 게시됩니다. 변경 후에도 앱을 계속 사용하면 새 약관이 적용됩니다.</p>

<h2>7. 보증의 부인</h2>
<p>앱은 법이 허용하는 범위에서 어떠한 보증도 없이 "있는 그대로" 및 "이용 가능한 상태로" 제공됩니다. 오류나 중단 없이 작동한다고 보장하지 않습니다. 중요한 데이터는 항상 백업하세요.</p>

<h2>8. 책임의 제한</h2>
<p>법이 허용하는 범위에서 당사는 앱 사용으로 인한 간접적 또는 결과적 손해, 데이터 손실, 이익 손실에 대해 책임지지 않으며, 당사의 총 책임은 청구 전 12개월 동안 귀하가 앱에 지불한 금액으로 제한됩니다. 본 약관의 어떤 내용도 법적으로 제한할 수 없는 소비자의 권리를 제한하지 않습니다.</p>

<h2>9. 해지</h2>
<p>본 약관을 위반하면 라이선스가 종료됩니다. 앱을 삭제하여 언제든지 사용을 중단할 수 있습니다.</p>

<h2>10. 준거법 및 연락처</h2>
<p>본 약관은 귀하 국가의 강행적 소비자 보호 규정을 침해하지 않는 범위에서 카자흐스탄 공화국 법률을 따릅니다. 문의: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['refund/'] = ('iTerminal 환불 정책', 'iTerminal Pro 환불: 웹사이트 주문은 14일, App Store 구입은 Apple을 통해.', '''
<h1>환불 정책</h1>
<p class="muted">iTerminal Pro · 최종 업데이트: 2026년 12월 1일</p>

<h2>이 웹사이트에서의 구입(Mac 버전)</h2>
<p>iTerminal Pro가 맞지 않으면 구입 후 <b>14일 이내에 이유를 묻지 않고 전액 환불</b>받을 수 있습니다. 월간 또는 연간 구독의 첫 결제와 평생 구입에 적용됩니다. 갱신 결제는 갱신 후 Pro를 사용하지 않았다면 갱신일로부터 14일 이내에 환불받을 수 있습니다.</p>
<p>환불을 요청하려면 Paddle에서 받은 영수증 이메일에 회신하거나, 그 안의 링크를 사용하거나, 구입한 이메일 주소로 <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>에 연락하세요. 주문 절차는 당사 웹사이트의 모든 주문에 대한 Merchant of Record(판매자)인 온라인 리셀러 Paddle.com이 진행하며, 원래 결제 수단으로 환불합니다. 환불 후에는 라이선스 키가 작동하지 않습니다.</p>
<p>구독을 취소하면 이후 갱신이 중단되며, 이미 결제한 기간이 끝날 때까지 Pro가 유지됩니다.</p>

<h2>App Store에서의 구입</h2>
<p>iPhone, iPad 또는 Mac App Store에서 앱 안에서 구입한 항목의 결제와 환불은 Apple이 처리합니다. 환불은 <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>에서 Apple에 요청하세요. App Store 구입은 당사가 직접 환불할 수 없습니다.</p>

<p>문의: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['privacy/'] = ('iTerminal 개인정보 처리방침', 'iTerminal은 데이터를 수집하지 않습니다. 계정 없음, 분석 없음, 추적 없음.', '''
<h1>개인정보 처리방침</h1>
<p class="muted">iPhone, iPad, Mac용 iTerminal · 최종 업데이트: 2026년 12월 10일</p>
<p>iTerminal은 SSH 및 SFTP 클라이언트입니다. 데이터가 내 기기에 남도록 설계되었습니다.</p>
<p><b>수집하는 정보:</b> 개인 데이터는 수집하지 않습니다. iTerminal에는 분석 서비스, 광고, 추적, 계정이 없습니다. 앱은 이 웹사이트에서 구입한 Pro 라이선스를 확인할 때와 이 웹사이트의 Mac 버전에서 업데이트를 확인할 때만 개발자의 서버에 연결합니다. 서버는 IP 주소를 저장하지 않습니다.</p>
<p><b>기기에 남는 정보:</b> 추가한 서버, 신뢰하는 서버 지문, 설정은 앱의 데이터베이스에 저장됩니다. 암호와 개인 키는 키체인에 저장됩니다. 명령 기록, 서버 메모, 세션 로그, Claude API 키(추가한 경우)는 기기에 남으며, 키는 키체인에 보관됩니다.</p>
<p><b>선택 사항인 iCloud 동기화(iTerminal Pro):</b> 켜면 서버, 스니펫, 키 이름, 신뢰하는 지문이 나의 비공개 iCloud 데이터베이스(Apple CloudKit)에 저장됩니다. 암호와 키는 그 옵션도 켠 경우에만 종단간 암호화된 iCloud 키체인에 저장됩니다. 개발자는 iCloud 데이터에 접근할 수 없습니다.</p>
<p><b>네트워크 연결:</b> 앱은 내가 입력한 서버에만 기기에서 직접 연결하며, Anthropic에는 내 Claude API 키로 AI 어시스턴트를 사용할 때만 연결합니다.</p>
<p><b>업데이트 및 다운로드(이 웹사이트의 Mac 버전):</b> 앱은 하루에 한 번 정도 Cloudflare에 있는 당사 서버에 이 웹사이트(GitHub Pages에서 호스팅)에 게시된 버전 목록을 요청하며, 사용자가 동의했거나 자동 설치를 켠 경우에만 새 버전을 다운로드합니다. 요청에는 앱 이름과 버전만 포함됩니다. 서버는 사용 중인 사본 수를 대략 알기 위해 이 확인을 날짜와 앱 버전별로 셉니다. 이 웹사이트에서 앱을 다운로드하면 같은 서버가 다운로드(날짜와 파일 이름)를 세고 파일로 연결합니다. 그 밖에는 IP 주소도, 식별자도 저장하지 않습니다. 다른 웹 호스팅과 마찬가지로 Cloudflare와 GitHub는 IP 주소를 볼 수 있습니다. 업데이트 확인은 설정 → 정보에서 끌 수 있습니다.</p>
<p><b>AI 어시스턴트(선택 사항, iTerminal Pro):</b> Apple Intelligence를 사용하면 요청이 기기에서 처리됩니다. 내 Claude API 키를 추가하면, 어시스턴트를 사용할 때에만 터미널 출력이나 질문한 작업이 내 Anthropic 계정으로 기기에서 Anthropic에 직접 전송됩니다. Anthropic은 해당 데이터를 자체 <a href="https://www.anthropic.com/legal/privacy">개인정보 처리방침</a>에 따라 처리합니다. 개발자는 아무것도 받지 않습니다.</p>
<p><b>Claude Code와 'Claude에서 질문'(선택 사항):</b> Claude Code를 선택하면 요청과 필요한 터미널 출력이 서버(또는 이 웹사이트 버전에서는 Mac)의 Claude Code 프로그램으로 전달되고, 이 프로그램이 사용자 본인의 Claude 계정으로 Anthropic에 보냅니다. 'Claude에서 질문'은 먼저 요청을 확인하고 편집할 수 있도록 보여 준 다음, 복사하여 Claude 앱 또는 claude.ai를 엽니다. 그곳에 붙여 넣고 보내기를 누르기 전에는 기기에서 아무것도 나가지 않습니다. 터미널 출력은 절대 링크에 포함되지 않습니다.</p>
<p><b>App Store에서의 구입:</b> 구독과 구입은 Apple이 처리합니다. 개발자는 결제 정보나 개인 정보를 받지 않습니다.</p>
<p><b>이 웹사이트에서의 구입(Mac 버전):</b> 주문은 Merchant of Record(판매자)인 리셀러 Paddle.com이 <a href="https://www.paddle.com/legal/privacy">Paddle 개인정보 처리방침</a>에 따라 처리합니다. 결제 정보는 Paddle이 수집하며 당사는 볼 수 없습니다. Paddle은 라이선스 제공과 지원에 필요한 정보(이름, 이메일 주소, 국가, 구입 내역, 라이선스 키)를 당사와 공유합니다. 당사는 이 정보를 그 목적과 지원 문의 응답에만 사용합니다. 앱은 라이선스 키와 익명 코드(iCloud 사용자 식별자의 단방향 해시, iCloud에 로그인하지 않은 Mac에서는 하드웨어 식별자의 단방향 해시)를 Cloudflare에 있는 당사 라이선스 서버로 보냅니다. 서버는 Paddle을 통해 키를 확인하고, 구입이 어떤 iCloud 계정과 어떤 Mac에서 사용되는지 알기 위해 이 코드를 주문 번호와 함께 보관합니다. 그 밖의 데이터는 전송하지 않습니다. 다른 기기에서도 Pro를 사용할 수 있도록 키는 사용자의 iCloud에도 저장됩니다.</p>
<p><b>App Store 버전에서 Pro 로그인(선택 사항):</b> 이 웹사이트에서 Pro를 구입했다면 iPhone, iPad, Mac App Store 버전에서 구입한 이메일로 로그인할 수 있습니다. 앱은 이 이메일을 Cloudflare의 라이선스 서버로 보내고, 서버는 Paddle에서 구입 내역을 찾아 이메일 서비스 Resend를 통해 일회용 코드를 보냅니다(<a href="https://resend.com/legal/privacy-policy">Resend 개인정보 처리방침</a> 적용). 서버는 이메일 사본을 보관하지 않으며, 발송 횟수를 제한하기 위해 이메일의 단방향 해시와 최근 하루 동안의 코드 발송 시각만 보관합니다. 코드를 입력하면 서버는 위에서 설명한 대로 iCloud 계정(iCloud가 없으면 기기)의 익명 코드를 주문 번호와 함께 보관합니다. IP 주소는 요청 제한에만 사용되며 저장되지 않습니다.</p>
<p><b>Mac의 로컬 터미널:</b> 명령과 출력은 Mac에 남으며 앱이 어디로도 전송하지 않습니다.</p>
<p><b>아동:</b> 앱은 아동을 포함해 누구로부터도 고의로 정보를 수집하지 않습니다.</p>
<p><b>데이터 삭제:</b> 앱에서 호스트와 키를 삭제하거나, 앱을 삭제하면 기기에서 모든 데이터가 지워집니다. iCloud의 데이터는 앱의 동기화 설정이나 iCloud 설정에서 삭제할 수 있습니다.</p>
<p><b>변경 및 문의:</b> 이 방침이 변경되면 새 버전을 이 페이지에 게시합니다. 문의: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a></p>
''')

PAGES['support/'] = ('iTerminal 지원', 'Mac, iPhone, iPad용 iTerminal 도움말 및 문의.', '''
<h1>지원</h1>
<p class="muted">iPhone, iPad, Mac용 iTerminal</p>
<p><a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>로 연락하세요. 기기, 시스템 버전, iTerminal 버전(설정 → 정보)과 시도해 본 내용을 알려 주세요. 암호나 개인 키는 절대 보내지 마세요.</p>
<p>앱에는 지원하는 모든 언어로 된 도움말이 내장되어 있습니다. iPhone과 iPad에서는 설정 → 도움말, Mac에서는 도움말 메뉴(⌘?)에서 볼 수 있습니다.</p>
<h2>자주 묻는 질문</h2>
<p><b>iPhone에서 다른 앱으로 전환하면 세션이 끊깁니다.</b> iOS는 백그라운드 앱을 곧 일시 정지하고, 서버는 연결을 닫습니다. 돌아오면 iTerminal이 다시 연결합니다. 프로그램이 계속 실행되게 하려면 호스트 설정에서 'tmux에서 시작'을 켜세요.</p>
<p><b>서버가 RSA 키를 거부합니다.</b> 새 OpenSSH 버전은 오래된 ssh-rsa 서명을 사용하지 않습니다. 키에서 ed25519 키를 만들어 서버에 추가하세요.</p>
<p><b>구독은 어떻게 취소하나요?</b> App Store: iPhone 또는 iPad의 설정 → 사용자 이름 → 구독, 또는 Mac의 App Store 앱에서. 웹사이트(Mac 버전): Paddle에서 받은 영수증 이메일의 링크를 사용하거나 당사에 연락하세요.</p>
<p><b>환불은 어떻게 받나요?</b> <a href="@B@refund/">환불 정책</a>을 참고하세요.</p>
<p><b>구입 항목은 어떻게 복원하나요?</b> 설정에서 iTerminal Pro를 열고 같은 Apple 계정으로 '구입 항목 복원'을 탭하세요. 이 웹사이트 버전(Mac): 설정 → iTerminal Pro에 라이선스 키나 주문 번호를 붙여 넣으세요.</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Mac용 다운로드'
DOWNLOAD_NOTE = '버전 {v} · macOS 15 이상 · Apple Silicon 및 Intel'
BUY = '구매'
BUYNOTE = '이 버튼은 이 웹사이트의 Mac 버전용입니다. iPhone, iPad, Mac App Store 버전은 앱 안에서 구매하세요. 여기서 구입한 Pro는 그 버전들에서도 작동합니다. 앱에서 ‘이미 iTerminal Pro가 있나요? 로그인’을 탭하고 구입한 이메일을 입력하세요.'
PLANS = ['월간', '연간', '평생']
THANKS = {
    'loading': '라이선스 키를 가져오는 중…',
    'pending': '결제를 아직 확인하고 있습니다. 몇 초 후 다시 시도합니다…',
    'key': '라이선스 키',
    'copy': '키 복사',
    'copied': '복사됨',
    'open': 'iTerminal에서 열기',
    'plan': '요금제',
    'how': '"iTerminal에서 열기"를 클릭하거나 iTerminal → 설정 → iTerminal Pro에 키를 붙여 넣으세요. 키와 주문 번호 {txn}을(를) 보관하세요. 둘 중 하나로 Pro를 다시 활성화할 수 있습니다.',
    'sub': '구독은 자동으로 갱신됩니다. Paddle에서 받은 영수증 이메일의 링크로 언제든지 해지할 수 있으며, Pro는 결제한 기간이 끝날 때까지 유지됩니다.',
    'noorder': '이 링크에 주문 번호가 없습니다. 이미 결제했다면 영수증 이메일과 함께 문의해 주세요.',
    'error': '지금은 키를 가져올 수 없습니다. 결제는 안전합니다. 주문 번호 {txn}과(와) 함께 iterminal@usov.kz로 연락 주시면 키를 보내 드립니다.',
}

PAGES['thanks/'] = ('iTerminal Pro를 구매해 주셔서 감사합니다', 'iTerminal Pro 라이선스 키.', '''
<h1>감사합니다!</h1>
<p class="muted">iTerminal Pro 구매</p>
<div id="license" class="note"><noscript>라이선스 키를 보려면 JavaScript를 켜거나 iterminal@usov.kz로 연락하세요.</noscript></div>
''')
