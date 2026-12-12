HTML_LANG = 'tr'
NAME = 'Türkçe'
LANGUAGE = 'Dil'
NAV = ['iTerminal', 'Fiyatlar', 'Koşullar', 'İadeler', 'Gizlilik', 'Destek']
FOOT = ['Koşullar', 'İade Politikası', 'Gizlilik Politikası']
NOTE = 'Bu çeviri yalnızca bilgi amaçlıdır. Hukuken bağlayıcı olan <a href="@EN@">İngilizce sürümdür</a>.'
PAGES = {}

PAGES[''] = ('iTerminal: Mac, iPhone ve iPad için SSH, SFTP ve yerel terminal', 'iTerminal, Mac’te yerel terminali olan bir SSH ve SFTP istemcisidir: sekmeler, bölünmüş ekran, Anahtar Zinciri’nde SSH anahtarları, tmux, bağlantı noktası yönlendirme ve iCloud eşzamanlama.', '''
<h1>iTerminal</h1>
<p class="muted">Mac, iPhone ve iPad için SSH, SFTP ve yerel terminal</p>
<p>iTerminal, geliştiriciler ve sistem yöneticileri için bir terminal uygulamasıdır. Sunucularınıza SSH ile bağlanın, dosyalarını SFTP ile yönetin ve Mac’te aynı pencerede sekmeler ve bölünmüş ekranla yerel bir kabukta da çalışın.</p>

<h2>Düzenleyicideki gibi yazın</h2>
<p>Sıradan bir terminalde uzun bir komutun başındaki yazım hatasını düzeltmek için ok tuşuna defalarca basmanız gerekir. iTerminal’de komut satırı neredeyse bir metin alanı gibi çalışır.</p>
<ul>
<li><b>Tıklayarak imleç.</b> Yazdığınız komutun içine tıklayın (iPhone ve iPad’de dokunun), imleç oraya gider. bash, zsh, fish, Python ve düzenlenebilir satırı olan diğer programlarda çalışır.</li>
<li><b>Seçimi silme.</b> Komutun bir kısmını seçip Backspace’e basın: seçimin tamamı bir kerede silinir.</li>
<li><b>Sesle yazma.</b> Bir komutu ya da herhangi bir metni söyleyin, gerekirse düzeltin, sonra ekleyin veya hemen çalıştırın. Dil izin veriyorsa konuşma aygıtta tanınır, vermiyorsa Apple’ın konuşma tanıma hizmetiyle. Mikrofon iPhone ve iPad’de tuş çubuğunda; Mac’te ⌥⌘V.</li>
<li><b>Geçmişten öneriler.</b> Siz yazarken iTerminal, komutun devamını bu sunucunun geçmişinden önerir: öneriye dokunun veya ⌘→ tuşuna basın.</li>
<li><b>iPhone ve iPad’de tuş çubuğu:</b> Esc, Tab, Ctrl, Alt, oklar, ^C ve diğer kısayollar, simgeler, snippet’ler, yapıştırma ve tam tuş ızgarası.</li>
</ul>
<p class="muted">Bunların hepsi ücretsiz sürümde var.</p>

<h2>Terminalde yapay zekâ asistanı</h2>
<ul>
<li><b>Çıktıyı açıklar.</b> Anlaşılmaz bir hata ya da uzun bir günlük: bir dokunuşla asistan, oturumun son ekranlarına bakarak ne olduğunu açıklar.</li>
<li><b>Komut önerir.</b> Görevi kendi sözlerinizle anlatın, örneğin “/var/log içindeki en büyük 10 dosyayı bul”, ve önerilen komutu terminale ekleyin. Enter’a basana kadar hiçbir şey çalışmaz.</li>
<li><b>Apple Intelligence veya Claude.</b> Apple Intelligence olan aygıtlarda istekler aygıtın kendisinde işlenir. Aksi halde Claude kendi API anahtarınızla, doğrudan aygıtınızdan Anthropic’e çalışır.</li>
<li><b>Sunucuda yapay zekâ ajanları.</b> Bir ana makine, oturum açılır açılmaz Claude Code veya Codex’i başlatabilir. tmux ile bağlantınız kopukken de ajan çalışmaya devam eder.</li>
</ul>
<p class="muted">Yapay zekâ asistanı iTerminal Pro’ya dahildir; ajan başlatmak ücretsizdir.</p>

<h2>iTerminal’de ayrıca</h2>
<ul>
<li><b>Kopmayan oturumlar</b>: tmux entegrasyonu ve otomatik yeniden bağlanma.</li>
<li><b>SFTP dosya yöneticisi</b>: iki panel, sürükle ve bırak (Finder’dan da), sözdizimi vurgulamalı kod düzenleyici ve görüntüler ile PDF’ler için hızlı önizleme.</li>
<li><b>iPhone, iPad ve Mac için tek satın alma</b>; ana makineler, kod parçacıkları ve anahtarlar iCloud ile eşzamanlanır.</li>
<li><b>Sekmelerde SSH oturumları</b>, bölünmüş ekran, girdiyi aynı anda birden çok sunucuya gönderme.</li>
<li><b>Kod parçacıkları, komut geçmişi</b>, çıktıda arama, tetikleyiciler, oturum kayıtları ve anında yeniden oynatma.</li>
<li><b>Bağlantı noktası yönlendirme, atlama sunucuları</b> (ProxyJump) ve <code>~/.ssh/config</code> içe aktarma.</li>
<li><b>Mac’te yerel terminal</b>: kendi oturum açma kabuğunuz (zsh, bash, fish), SSH oturumlarınızın yanında bir sekmede.</li>
<li><b>SSH anahtarları</b> (ed25519, RSA, ECDSA) Anahtar Zinciri’nde, Face ID / Touch ID koruması, bilinen ana makine denetimi.</li>
<li>Temalar, yazı tipleri (JetBrains Mono, Fira Code), 14 dil.</li>
</ul>

<h2>iTerminal’i edinin</h2>
<div class="cards">
<div class="card"><h3>iPhone ve iPad</h3><p>App Store’dan. Başlamak ücretsiz, Pro abonelikle veya tek seferlik satın alımla.</p><p class="muted">Yakında App Store’da.</p></div>
<div class="card"><h3>Mac App Store</h3><p>Korumalı alanda çalışan sürüm, satın alımlar Apple Hesabınız üzerinden, iPhone ve iPad ile ortak.</p><p class="muted">Yakında Mac App Store’da.</p></div>
<div class="card"><h3>Mac, bu web sitesinden</h3><p>Apple tarafından imzalanmış ve onaylanmış, yerel terminalde Mac’inize tam erişim. Pro lisans anahtarıyla.</p><p class="muted">İndirme yakında.</p></div>
</div>
<p>Aynı anda en fazla iki oturumla ücretsiz. <a href="@B@pricing/">Pro’nun neler kattığını ve fiyatını görün →</a></p>

<h2>Gizlilik</h2>
<p>Hesap yok, analiz yok, izleme yok. Sunucularınız, parolalarınız ve anahtarlarınız aygıtlarınızda ve kendi iCloud’unuzda kalır. <a href="@B@privacy/">Gizlilik Politikası</a></p>
''')

PAGES['pricing/'] = ('iTerminal Fiyatları', 'iTerminal’e ücretsiz başlayın. iTerminal Pro: ayda 2,99 $, yılda 19,99 $ veya bir kez 39,99 $.', '''
<h1>Fiyatlar</h1>
<p class="muted">iTerminal’e ücretsiz başlayın. Pro her şeyin kilidini açar.</p>

<div class="cards">
<div class="card"><h3>Ücretsiz</h3><div class="price">$0</div><p class="muted">süresiz</p>
<ul><li>Aynı anda en fazla 2 oturum</li><li>SSH, SFTP, anahtarlar, bilinen ana makineler</li><li>Mac’te yerel terminal</li><li>En fazla 5 kod parçacığı, yerleşik temalar</li></ul></div>
<div class="card"><h3>Pro aylık</h3><div class="price">$2.99</div><p class="muted">aylık, otomatik yenilenir</p></div>
<div class="card"><h3>Pro yıllık</h3><div class="price">$19.99</div><p class="muted">yıllık, otomatik yenilenir</p></div>
<div class="card"><h3>Pro ömür boyu</h3><div class="price">$39.99</div><p class="muted">tek seferlik satın alım, abonelik yok</p></div>
</div>
<p class="muted">Fiyatlar ABD doları cinsindendir. Yerel fiyatlar ve vergiler (KDV, satış vergisi) ödeme sırasında gösterilir ve ülkeye göre değişebilir.</p>

<h2>Pro’ya neler dahil</h2>
<ul>
<li>Sınırsız eşzamanlı oturum</li>
<li>Bölünmüş ekran: aynı anda iki terminal</li>
<li>İki panelli dosya yöneticisi ve kod düzenleyicide dosya kaydetme</li>
<li>Bağlantı noktası yönlendirme ve atlama sunucuları</li>
<li>Ana makineler, kod parçacıkları ve anahtarlar için iCloud eşzamanlama</li>
<li>Tüm temalar, yazı tipleri ve kendi renk temalarınız</li>
<li>Sınırsız kod parçacığı</li>
<li>Girdiyi birden çok sunucuya gönderme</li>
<li>Tetikleyiciler: çıktıya göre vurgulama ve bildirim</li>
<li>Yapay zekâ asistanı: çıktıyı açıklar, komut önerir</li>
<li>Sekme ve bölme düzenlerini kaydetme</li>
<li>Oturum kayıtları ve anında yeniden oynatma</li>
<li>Parola yöneticisi</li>
<li>Çıktıkça her yeni Pro özelliği</li>
</ul>

<h2>Nereden satın alınır</h2>
<p><b>App Store (iPhone, iPad, Mac App Store):</b> uygulama içinden satın alın. Ödeme, yenileme ve iptal işlemlerini Apple yürütür; tek satın alım aynı Apple Hesabı’na sahip tüm Apple aygıtlarınızda geçerlidir.</p>
<p><b>Bu web sitesindeki Mac sürümü:</b> bu siteden satın alın ve uygulamaya gireceğiniz bir lisans anahtarı alın. Sipariş sürecimiz çevrimiçi satıcımız Paddle.com tarafından yürütülür. Paddle.com, sitemizdeki tüm siparişlerin Merchant of Record’udur. Tüm müşteri hizmetleri taleplerini Paddle karşılar ve iadeleri yönetir. Aboneliği istediğiniz zaman makbuz e-postanızdaki bağlantıdan iptal edebilirsiniz; Pro, ödenen dönemin sonuna kadar etkin kalır.</p>
<p><a href="@B@terms/">Koşullar</a> ve <a href="@B@refund/">İade Politikası</a> sayfalarına bakın. Sorular: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['terms/'] = ('iTerminal Kullanım Koşulları', 'iTerminal ve iTerminal Pro kullanım ve lisans koşulları.', '''
<h1>Kullanım Koşulları</h1>
<p class="muted">Mac, iPhone ve iPad için iTerminal · Son güncelleme: 12 Aralık 2026</p>

<p>Bu koşullar, Kazakistan’da bireysel bir geliştirici olan Dmitriy Ussov tarafından iTerminal adıyla geliştirilen iTerminal ve iTerminal Pro (“uygulama”) için geçerlidir (“biz”). Uygulamayı indirerek, yükleyerek veya kullanarak bu koşulları kabul etmiş olursunuz. Kabul etmiyorsanız uygulamayı kullanmayın.</p>

<h2>1. App Store sürümleri</h2>
<p>Uygulamayı App Store’dan veya Mac App Store’dan edindiyseniz Apple’ın <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Lisanslı Uygulama Son Kullanıcı Lisans Sözleşmesi</a> geçerlidir; bu koşullar da onunla çelişmediği ölçüde uygulanır. Satın alımlar, yenilemeler, iptaller ve iadeler Apple tarafından yürütülür.</p>

<h2>2. Web sitesi sürümü ve lisans</h2>
<p>Bu web sitesinden indirilen Mac sürümü için size, sahip olduğunuz veya kontrol ettiğiniz Mac’lerde uygulamayı yükleyip kullanmanız için kişisel, münhasır olmayan, devredilemez bir lisans veririz. Ücretsiz sürüm lisans anahtarı olmadan kullanılabilir. Pro lisans anahtarı, onu satın alan kişi için Pro özelliklerinin kilidini açar: bu web sitesindeki Mac sürümünde, kendi iCloud hesabıyla giriş yaptığı Mac’lerinde ve iCloud’a giriş yapılmamış, kendisine ait en fazla 5 Mac’te. App Store sürümlerinde satın alan kişi, satın alımın e-postasıyla orada giriş yaparak Pro’yu kullanır. Lisans anahtarlarını yeniden satamaz, herkese açık paylaşamaz, kiralayamaz veya alt lisanslayamazsınız; lisans denetimlerini kaldıramaz veya atlatamazsınız. Uygulama satılmaz, lisanslanır; açıkça verilmeyen tüm haklar bize aittir.</p>

<h2>3. Bu web sitesindeki satın alımlar</h2>
<p>Sipariş sürecimiz çevrimiçi satıcımız Paddle.com tarafından yürütülür. Paddle.com, sitemizdeki tüm siparişlerin Merchant of Record’udur. Tüm müşteri hizmetleri taleplerini Paddle karşılar ve iadeleri yönetir. Web sitesindeki satın alımlar ayrıca <a href="https://www.paddle.com/legal/checkout-buyer-terms">Paddle Alıcı Koşulları</a>’na tabidir. Fiyatlar ödeme sırasında geçerli vergilerle birlikte gösterilir.</p>
<ul>
<li><b>Abonelikler</b> (aylık veya yıllık) iptal edilene kadar her dönemin sonunda otomatik olarak yenilenir. Makbuz e-postanızdaki bağlantıdan veya bize yazarak istediğiniz zaman iptal edebilirsiniz; Pro, ödenen dönemin sonuna kadar etkin kalır.</li>
<li><b>Ömür boyu</b>, uygulamayı sunduğumuz sürece, mevcut ana sürümde ve onun için yayımladığımız tüm güncellemelerde Pro için tek seferlik bir ödemedir.</li>
<li>İadeler <a href="@B@refund/">İade Politikası</a>’nda açıklanmıştır.</li>
</ul>

<h2>4. Kullanımınız</h2>
<p>iTerminal sunuculara bağlanır ve sizin seçtiğiniz komutları çalıştırır. Bağlandığınız sunuculara erişim izninizin olmasından, çalıştırdığınız komutlardan ve parolalarınızla anahtarlarınızı güvende tutmaktan siz sorumlusunuz. Uygulamayı yasaları çiğnemek veya sistemlere yetkisiz erişmek için kullanmayın.</p>

<h2>5. Üçüncü taraf hizmetler</h2>
<p>İsteğe bağlı özellikler sizin kontrol ettiğiniz hizmetleri kullanır: eşzamanlama için iCloud (Apple) ve yapay zekâ asistanı için kendi Claude API anahtarınızı eklerseniz Anthropic. Bunlara kendi koşulları uygulanır. <a href="@B@privacy/">Gizlilik Politikası</a>’na bakın.</p>

<h2>6. Güncellemeler ve değişiklikler</h2>
<p>Uygulamayı güncelleyebilir, özellikleri değiştirebilir veya yenilerini ekleyebiliriz. Bu koşulları değiştirebiliriz; güncel sürüm her zaman tarihiyle birlikte bu sayfadadır. Bir değişiklikten sonra uygulamayı kullanmaya devam ederseniz yeni koşullar geçerli olur.</p>

<h2>7. Garanti yoktur</h2>
<p>Uygulama, yasaların izin verdiği ölçüde, hiçbir garanti olmaksızın “olduğu gibi” ve “mevcut olduğu şekliyle” sunulur. Hatasız veya kesintisiz çalışacağını garanti etmeyiz. Önemli verilerinizi her zaman yedekleyin.</p>

<h2>8. Sorumluluğun sınırlandırılması</h2>
<p>Yasaların izin verdiği ölçüde, uygulamanın kullanımından doğan dolaylı veya sonuç olarak ortaya çıkan zararlardan, veri kaybından veya kâr kaybından sorumlu değiliz ve toplam sorumluluğumuz, talepten önceki 12 ayda uygulama için ödediğiniz tutarla sınırlıdır. Bu koşullardaki hiçbir şey, yasa gereği sınırlanamayan tüketici haklarınızı sınırlamaz.</p>

<h2>9. Fesih</h2>
<p>Bu koşulları ihlal ederseniz lisansınız sona erer. Uygulamayı silerek istediğiniz zaman kullanmayı bırakabilirsiniz.</p>

<h2>10. Uygulanacak hukuk ve iletişim</h2>
<p>Bu koşullar, ülkenizin zorunlu tüketici koruma kurallarına halel getirmeksizin Kazakistan Cumhuriyeti yasalarına tabidir. Sorular: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['refund/'] = ('iTerminal İade Politikası', 'iTerminal Pro iadeleri: web sitesi siparişleri için 14 gün; App Store satın alımları Apple üzerinden.', '''
<h1>İade Politikası</h1>
<p class="muted">iTerminal Pro · Son güncelleme: 1 Aralık 2026</p>

<h2>Bu web sitesindeki satın alımlar (Mac sürümü)</h2>
<p>iTerminal Pro size uymadıysa satın alımdan sonraki <b>14 gün içinde, neden belirtmeden tam iade</b> alabilirsiniz. Bu, aylık veya yıllık aboneliğin ilk ödemesi ve ömür boyu satın alım için geçerlidir. Yenileme ödemeleri, yenilemeden sonra Pro’yu kullanmadıysanız yenilemeden itibaren 14 gün içinde iade edilebilir.</p>
<p>İade istemek için Paddle’dan gelen makbuz e-postanızı yanıtlayın, içindeki bağlantıyı kullanın veya satın aldığınız e-posta adresinden <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> adresine yazın. Sipariş sürecimiz, sitemizdeki tüm siparişlerin Merchant of Record’u olan çevrimiçi satıcımız Paddle.com tarafından yürütülür; iade, orijinal ödeme yönteminize yapılır. İadeden sonra lisans anahtarı çalışmaz.</p>
<p>Aboneliği iptal etmek gelecekteki yenilemeleri durdurur; Pro, ödediğiniz dönemin sonuna kadar etkin kalır.</p>

<h2>App Store’daki satın alımlar</h2>
<p>iPhone, iPad veya Mac App Store’da uygulama içinden yapılan satın alımların ödeme ve iadelerini Apple yürütür. Apple’dan iade istemek için <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> adresini kullanın. App Store satın alımlarını kendimiz iade edemeyiz.</p>

<p>Sorular: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['privacy/'] = ('iTerminal Gizlilik Politikası', 'iTerminal veri toplamaz: hesap yok, analiz yok, izleme yok.', '''
<h1>Gizlilik Politikası</h1>
<p class="muted">iPhone, iPad ve Mac için iTerminal · Son güncelleme: 10 Aralık 2026</p>
<p>iTerminal bir SSH ve SFTP istemcisidir. Verilerinizin aygıtlarınızda kalacağı şekilde tasarlanmıştır.</p>
<p><b>Neler topluyoruz:</b> hiçbir kişisel veri. iTerminal’de analiz hizmeti, reklam, izleme ve hesap yoktur. Uygulama geliştiricinin sunucusuna yalnızca bu sitede satın alınan Pro lisansını doğrulamak ve bu sitedeki Mac sürümünde güncellemeleri denetlemek için bağlanır. Sunucu IP adreslerini saklamaz.</p>
<p><b>Aygıtınızda ne kalır:</b> eklediğiniz sunucular, güvenilen sunucu parmak izleri ve ayarlar uygulamanın veritabanında saklanır. Parolalar ve özel anahtarlar Anahtar Zinciri’nde saklanır. Komut geçmişi, sunucu notları, oturum kayıtları ve Claude API anahtarı (eklerseniz) aygıtta kalır; anahtar Anahtar Zinciri’nde tutulur.</p>
<p><b>İsteğe bağlı iCloud eşzamanlama (iTerminal Pro):</b> açarsanız sunucularınız, kod parçacıklarınız, anahtar adlarınız ve güvenilen parmak izleriniz özel iCloud veritabanınızda (Apple CloudKit) saklanır. Parolalar ve anahtarlar, yalnızca bunu da açarsanız uçtan uca şifreli olarak iCloud Anahtar Zinciri’ne gider. Geliştiricinin iCloud verilerinize erişimi yoktur.</p>
<p><b>Ağ bağlantıları:</b> uygulama yalnızca girdiğiniz sunuculara, doğrudan aygıtınızdan bağlanır; Anthropic’e ise yalnızca yapay zekâ asistanını kendi Claude API anahtarınızla kullanırsanız bağlanır.</p>
<p><b>Güncellemeler ve indirmeler (bu sitedeki Mac sürümü):</b> uygulama yaklaşık günde bir kez Cloudflare üzerindeki sunucumuzdan bu sitede (GitHub Pages üzerinde barındırılır) yayımlanan sürüm listesini ister ve yeni bir sürümü yalnızca siz onayladığınızda veya otomatik yüklemeyi açtıysanız indirir. İstek yalnızca uygulamanın adını ve sürümünü içerir. Sunucu, yaklaşık kaç kopyanın kullanıldığını bilmek için bu denetimleri gün ve uygulama sürümüne göre sayar. Uygulamayı bu siteden indirdiğinizde aynı sunucu indirmeyi sayar (tarih ve dosya adı) ve sizi dosyaya yönlendirir. Başka hiçbir şey saklanmaz: ne IP adresi ne de tanımlayıcı. Cloudflare ve GitHub, her web barındırıcısı gibi IP adresinizi görür. Güncelleme denetimini Ayarlar → Hakkında bölümünden kapatabilirsiniz.</p>
<p><b>Yapay zekâ asistanı (isteğe bağlı, iTerminal Pro):</b> Apple Intelligence ile istekler aygıtınızda işlenir. Kendi Claude API anahtarınızı eklerseniz, terminal çıktısı veya sorduğunuz görev, yalnızca asistanı kullandığınızda, Anthropic hesabınız altında aygıtınızdan doğrudan Anthropic’e gönderilir. Anthropic bu verileri kendi <a href="https://www.anthropic.com/legal/privacy">gizlilik politikasına</a> göre işler. Geliştirici hiçbir şey almaz.</p>
<p><b>Claude Code ve “Claude’da sor” (isteğe bağlı):</b> Claude Code’u seçerseniz istek ve ihtiyaç duyduğu terminal çıktısı sunucunuzdaki (ya da bu web sitesindeki sürümde Mac’inizdeki) Claude Code programına gider; program bunları kendi Claude hesabınızla Anthropic’e gönderir. “Claude’da sor” önce isteği kontrol edip düzenlemeniz için gösterir, sonra kopyalar ve Claude uygulamasını ya da claude.ai’yi açar: siz oraya yapıştırıp Gönder’e basana kadar cihazınızdan hiçbir şey çıkmaz. Terminal çıktısı asla bir bağlantıya konmaz.</p>
<p><b>App Store’daki satın alımlar:</b> abonelikleri ve satın alımları Apple işler. Geliştirici ödeme bilgisi veya kişisel bilgi almaz.</p>
<p><b>Bu web sitesindeki satın alımlar (Mac sürümü):</b> siparişler, Merchant of Record olan satıcımız Paddle.com tarafından <a href="https://www.paddle.com/legal/privacy">Paddle’ın gizlilik politikasına</a> göre işlenir. Ödeme bilgilerinizi Paddle toplar; biz bunları asla görmeyiz. Paddle, lisansınızı teslim etmek ve desteklemek için gerekenleri bizimle paylaşır: adınız, e-posta adresiniz, ülkeniz, satın aldığınız ürün ve lisans anahtarı. Bunları yalnızca bu amaçla ve destek taleplerinizi yanıtlamak için kullanırız. Uygulama lisans anahtarını ve anonim bir kodu (iCloud kullanıcı tanımlayıcınızın veya iCloud’a giriş yapılmamış bir Mac’te bir donanım tanımlayıcısının tek yönlü özeti) Cloudflare’deki lisans sunucumuza gönderir. Sunucu anahtarı Paddle üzerinden doğrular ve satın alımın hangi iCloud hesabıyla ve hangi Mac’lerde kullanıldığını bilmek için bu kodları sipariş numarasıyla birlikte saklar; başka veri gönderilmez. Diğer aygıtlarınız da Pro’yu alsın diye anahtar ayrıca iCloud’unuzda saklanır.</p>
<p><b>App Store sürümlerinde Pro'ya giriş (isteğe bağlı):</b> Pro'yu bu web sitesinden satın aldıysanız iPhone, iPad ve Mac App Store sürümlerinde satın alımınızın e-postasıyla giriş yapabilirsiniz. Uygulama bu e-postayı Cloudflare'daki lisans sunucumuza gönderir; sunucu satın alımınızı Paddle'da bulur ve Resend e-posta hizmeti üzerinden size tek kullanımlık bir kod gönderir (<a href="https://resend.com/legal/privacy-policy">Resend gizlilik politikası</a> kapsamında). Sunucu e-postanın bir kopyasını saklamaz: gönderilen e-posta sayısını sınırlamak için yalnızca tek yönlü bir özetini ve son bir günün kod zamanlarını saklar. Kodu girdikten sonra sunucu, yukarıda açıklandığı gibi iCloud hesabınızın (iCloud yoksa aygıtın) anonim kodunu sipariş numarasıyla birlikte saklar. IP adresleri yalnızca istekleri sınırlamak için kullanılır ve saklanmaz.</p>
<p><b>Mac’te yerel terminal:</b> komutlar ve çıktı Mac’inizde kalır ve uygulama bunları hiçbir yere göndermez.</p>
<p><b>Çocuklar:</b> uygulama, çocuklar dahil hiç kimseden bilerek bilgi toplamaz.</p>
<p><b>Verileri silme:</b> ana makineleri ve anahtarları uygulamada silin ya da aygıttaki her şeyi kaldırmak için uygulamayı silin. iCloud’unuzdaki veriler uygulamanın eşzamanlama ayarlarından veya iCloud ayarlarınızdan kaldırılabilir.</p>
<p><b>Değişiklikler ve iletişim:</b> bu politika değişirse yeni sürüm bu sayfada yayımlanır. Sorular: <a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a>.</p>
''')

PAGES['support/'] = ('iTerminal Destek', 'Mac, iPhone ve iPad’de iTerminal için yardım ve iletişim.', '''
<h1>Destek</h1>
<p class="muted">iPhone, iPad ve Mac için iTerminal</p>
<p><a href="mailto:iterminal@usov.kz">iterminal@usov.kz</a> adresine yazın. Lütfen aygıtınızı, sistem sürümünü ve iTerminal sürümünü (Ayarlar → Hakkında) ve neler denediğinizi belirtin. Parola veya özel anahtar asla göndermeyin.</p>
<p>Uygulamada desteklenen tüm dillerde yerleşik yardım vardır: iPhone ve iPad’de Ayarlar → Yardım, Mac’te Yardım menüsü (⌘?).</p>
<h2>Sık sorulan sorular</h2>
<p><b>iPhone’da uygulama değiştirdiğimde oturum kopuyor.</b> iOS arka plandaki uygulamaları kısa süre sonra duraklatır ve sunucu bağlantıyı kapatır. Geri döndüğünüzde iTerminal yeniden bağlanır. Programlarınızın çalışmaya devam etmesi için ana makinenin ayarlarında “tmux içinde başlat” seçeneğini açın.</p>
<p><b>Sunucu RSA anahtarımı reddediyor.</b> Yeni OpenSSH sürümleri eski ssh-rsa imzalarını kapatır. Anahtarlar bölümünde bir ed25519 anahtarı oluşturun ve sunucuya ekleyin.</p>
<p><b>Aboneliği nasıl iptal ederim?</b> App Store: iPhone veya iPad’de Ayarlar → adınız → Abonelikler bölümünden ya da Mac’te App Store uygulamasından. Web sitesi (Mac sürümü): Paddle’dan gelen makbuz e-postanızdaki bağlantıyı kullanın veya bize yazın.</p>
<p><b>Nasıl iade alırım?</b> <a href="@B@refund/">İade Politikası</a>’na bakın.</p>
<p><b>Bir satın alımı nasıl geri yüklerim?</b> Ayarlar’da iTerminal Pro’yu açın ve aynı Apple Hesabı ile “Satın alımları geri yükle”ye dokunun. Bu web sitesindeki sürüm (Mac): lisans anahtarını veya sipariş numarasını Ayarlar → iTerminal Pro’ya yapıştırın.</p>
''')

# Pricing buttons (Paddle checkout) and the page after purchase.
# Home page, the card of the Mac version from this website: the download button and the line under it.
DOWNLOAD = 'Mac için indir'
DOWNLOAD_NOTE = 'Sürüm {v} · macOS 15 veya sonrası · Apple Silicon ve Intel'
BUY = 'Satın al'
BUYNOTE = 'Bu düğmeler bu web sitesindeki Mac sürümü içindir. iPhone, iPad ve Mac App Store’da uygulama içinden satın alın. Buradan satın alınan Pro o sürümlerde de çalışır: uygulamada “iTerminal Pro\'nuz zaten var mı? Giriş yapın”a dokunup satın alırken kullandığınız e-postayı girin.'
PLANS = ['Aylık', 'Yıllık', 'Ömür boyu']
THANKS = {
    'loading': 'Lisans anahtarınız alınıyor…',
    'pending': 'Ödemeniz hâlâ onaylanıyor. Birkaç saniye içinde yeniden denenecek…',
    'key': 'Lisans anahtarınız',
    'copy': 'Anahtarı kopyala',
    'copied': 'Kopyalandı',
    'open': 'iTerminal’de aç',
    'plan': 'Plan',
    'how': '“iTerminal’de aç”a tıklayın veya anahtarı iTerminal → Ayarlar → iTerminal Pro’ya yapıştırın. Anahtarı ve {txn} sipariş numarasını saklayın: ikisinden biri Pro’yu yeniden etkinleştirir.',
    'sub': 'Abonelik otomatik olarak yenilenir. Paddle’dan gelen makbuz e-postasındaki bağlantıyla istediğiniz zaman iptal edebilirsiniz; Pro ödenen dönemin sonuna kadar devam eder.',
    'noorder': 'Bu bağlantıda sipariş numarası yok. Ödeme yaptıysanız makbuz e-postanızla birlikte bize yazın.',
    'error': 'Anahtarınız şu anda alınamadı. Ödemeniz güvende: {txn} sipariş numarasıyla iterminal@usov.kz adresine yazın, anahtarı gönderelim.',
}

PAGES['thanks/'] = ('iTerminal Pro’yu satın aldığınız için teşekkürler', 'iTerminal Pro lisans anahtarınız.', '''
<h1>Teşekkürler!</h1>
<p class="muted">iTerminal Pro satın alımınız</p>
<div id="license" class="note"><noscript>Lisans anahtarınızı görmek için JavaScript’i açın veya iterminal@usov.kz adresine yazın.</noscript></div>
''')
