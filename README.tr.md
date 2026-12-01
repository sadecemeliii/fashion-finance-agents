# Fashion & Finance Agents

[English](README.md) · **Türkçe**

Kişisel gardırobu ve kişisel bütçeyi yöneten, [Claude Code](https://claude.com/claude-code) ajanlarından oluşan küçük bir "şirket".
Dokuz ajan bir yöneticinin altında iki katta çalışır, iki toplantı masasında buluşur ve hafıza olarak sade Markdown dosyalarını paylaşır.

**▶ Canlı demo:** [sadecemeliii.github.io/fashion-finance-agents](https://sadecemeliii.github.io/fashion-finance-agents/) uygulamayı örnek verilerle açar. Orada yazdığın hiçbir şey tarayıcından dışarı çıkmaz.

> **Durum: geliştirme aşamasında.** Proje hâlâ aktif olarak geliştiriliyor. Ajanlar, dosya yapısı ve uygulama değişebilir, bazı özellikler henüz eksik.

## Nasıl düzenlendi

```
                    manager
          ┌────────────┴────────────┐
   Ekonomi katı                 Moda katı
   accountant                   inventory-keeper
   payment-tracker              style-advisor
   budget-bridge  ◄──────────►  outfit-builder
                                shopping-advisor
                                deal-hunter
```

| Ajan | Türkçe adı | Görevi |
|---|---|---|
| `manager` | **Yönetici** | Her isteği doğru ajana ya da kata yönlendirir ve sonucu özetler. |
| `inventory-keeper` | **Envanterci** | Kıyafet fotoğraflarını envanter tablosuna çevirir. |
| `style-advisor` | **Stil danışmanı** | Kalıcı stil kuralları yazar (renk, kesim, uyum). Trend peşinde koşmaz. |
| `outfit-builder` | **Kombinci** | Sahip olduğun parçalardan renk uyumlu kombinler kurar. |
| `shopping-advisor` | **Alışveriş danışmanı** | Gardıroptaki eksikleri ve en çok yeni kombin açacak parçaları bulur. |
| `deal-hunter` | **Fırsat avcısı** | İstenen ürün için indirim arar. |
| `accountant` | **Muhasebeci** | Gelirleri, giderleri ve borçları tutar; elde kalan parayı hesaplar. |
| `payment-tracker` | **Ödeme takipçisi** | Son ödeme tarihlerini takip eder ve yaklaşan ödemeleri listeler. |
| `budget-bridge` | **Bütçe köprüsü** | İki katı birbirine bağlar: "Bu ceketi alabilir miyim? Şimdi mi, sonra mı? Ayda ne kadar biriktirmeliyim?" |

İki komut toplantı yapar: `/fashion-table <konu>` (Moda masası) ve `/finance-table <konu>` (Ekonomi masası) o kattaki bütün ajanları aynı anda çağırır, her birinden en fazla iki cümle toplar ve yöneticinin kararıyla biter.

Ajanlar sen hangi dilde yazarsan o dilde cevap verir. Türkçe yazdığında her ajan Türkçe adını kullanır (Muhasebeci, Kombinci gibi), katlar ve masalar da Türkçe adlarıyla anılır (Moda katı, Ekonomi masası). Ajanlara Türkçe adlarıyla da seslenebilirsin; komutlarda ise İngilizce kimlikleri geçerlidir (`@accountant`, `claude --agent accountant`). Uygulamanın asistan sekmesinde de Türkçe seçilince ajanlar Türkçe adlarıyla görünür.

## Neleri takip edebilirsin
**Kredi kartları ve borçlar.** `accountant` ajanına kartlarını (limit, güncel borç, hesap kesim ve son ödeme günleri), kredilerini ve diğer borçlarını anlat; o da bunları `finance/budget.md` dosyasına kaydeder. Ardından aylık ödemelerini ve elde kalan parayı hesaplar. `payment-tracker` her son ödeme tarihini `finance/payments.md` dosyasında tutar ve sorduğunda yaklaşanları listeler. Ajanlarla istediğin kadar kart ve borç ekleyebilirsin.

**Uygulamada** da istediğin kadar kredi kartı, kredi ve başka borcu, istediğin zaman **Plan → Kartlar ve borçlar** bölümünden ekleyebilirsin:
- **Kredi kartı:** adı, limiti ve şu anki borcu. Özet ekranı her kartın borcunu, kullanılabilir limitini ve limitin en çok daralacağı günü gösterir. Karttan yapılan harcamalar ve karta yapılan ödemeler borcu günceller.
- **Kredi ya da başka bir borç:** adı, aylık ödemesi, ödeme günü, kalan ödeme sayısı ve hangi hesaptan ödendiği. Ödemeler plana eklenir; özet ekranı kaç ödeme kaldığını ve kalan toplamı gösterir.

Bir kartı ya da borcu kaldırınca planlanmış ödemeleri de kalkar. Nakit akışı tahmini her kart için ayrı bir sütun açar ve bütün taksitleri ve kapatma ödemelerini ay ay hesaba katar. Claude ile kullanırsan asistan da kart ve borç ekleyip kaldırabilir.

<p align="center"><img src="docs/app-debts-tr.png" alt="Kartlar ve borçlar: kart ve kredi listesi, yenilerini ekleme formlarıyla" width="320"></p>

**Kıyafetler.** Sahip olduğun parçalar, fiyatlarıyla alışveriş listesi, kombinler, renk uyumu ve beden tabloları. `budget-bridge`, almadan önce bir kıyafet linkini bütçene ve borçlarına göre kontrol eder.

**Kıyafet fotoğrafları.** Uygulamada gardırobundaki her parçaya ve alışveriş listesindeki her ürüne fotoğraf ekleyebilirsin; ürünü eklerken ya da sonradan **Fotoğraf ekle** / **Fotoğrafı değiştir** ile. Telefonda kamerayla çekebilir ya da galeriden seçebilirsin. Fotoğraflar az yer kaplaması için 640 piksele küçültülür. Ajanlarla kullanırken fotoğrafı Claude Code sohbetine sürükleyip hangi kıyafet olduğunu yazman yeterli; Envanterci (`inventory-keeper`) onu `wardrobe/photos/` klasörüne kaydeder ve kıyafeti envantere işler (tür, renk, kumaş). İstersen fotoğrafları o klasöre kendin de atabilirsin.

## Tasarım tercihleri
- **Boştayken hiçbir şey harcamaz.** Zamanlanmış görev, tetikleyici, izleme ya da fiyat alarmı yok. `.claude/settings.json` zamanlama araçlarını kapatır ve her ajana sadece istenince çalışması söylenir.
- **Kısa cevaplar.** Ajanlar en fazla 3–4 cümleyle cevap verir, görevleri dışındaki konularda susar ve tahmin etmek yerine tek bir soru sorar.
- **Hafıza olarak sade dosyalar.** Her şey `wardrobe/` ve `finance/` klasörlerinde Markdown ya da JSON olarak durur; okuması ve karşılaştırması kolaydır.
- **Kişisel veriler git'e girmez.** `.gitignore` fotoğrafları dışarıda bırakır; bu repodaki dosyalarda sadece uydurma örnek veriler var.

## Hızlı başlangıç
```bash
git clone https://github.com/sadecemeliii/fashion-finance-agents
cd fashion-finance-agents
claude                          # bütün ajanlarla konuş, örn. "@outfit-builder bugün ne giyebilirim?"
claude --agent manager          # ya da tek bir ajanı doğrudan aç
```
Repoyu Claude Code'da ilk açtığında Claude, uygulamayı Claude'da yapıt (artifact) olarak kullanmak isteyip istemediğini sorar. Evet dersen senin için yayınlar (verilerin Claude'da saklanır ve Asistan sekmesi çalışır); hayır dersen tarayıcıda kullanmaya devam edersin. Bu soruyu sadece bir kez sorar.

Sonra örnek verileri, Claude Code'a yazarak kendi verilerinle değiştir (bir sonraki bölüme bak).

### Her şeyi sohbetle yap
Klasör açman ya da dosyaları elle düzenlemen gerekmez. Ne istediğini Claude Code'a yaz; ajanlar dosyaları kopyalar, `wardrobe/` ve `finance/` klasörlerini düzenler ve araçları kendileri çalıştırır. Örneğin:

- **Kıyafet fotoğrafı ekle:** Fotoğrafı Claude Code sohbetine sürükle ve *"Bu benim siyah kot ceketim, bedeni M."* yaz. Envanterci (`inventory-keeper`) fotoğrafı `wardrobe/photos/` klasörüne kaydeder ve ceketi türü, rengi ve kumaşıyla envanterine ekler.
- **Bedenlerini düzenle:** *"X mağazası, tişört, M beden: boy 70, göğüs 54, kol 22"* yaz ya da beden tablosunu yapıştır. Envanterci `wardrobe/sizes.json` dosyasını günceller ve beden tablosu görsellerini yeniden çizer (araç Pillow gerektirir).
- **Kendi kategorilerin:** *"Veteriner masraflarımı 'Evcil hayvan' diye yeni bir kategoriye koy."* Ajanlar `finance/` klasöründe istediğin kategorileri kullanır.
- **İstediğini değiştir:** *"Kotun bedeni aslında 32"*, *"Gri hoodie'yi sil"*, *"Kabanı alışveriş listesinden gardıroba taşı."*
- **Para:** *"Maaşım ayın 15'inde 30.000, kira ayın 1'inde 10.000"*, *"Kredi kartımı ekle: limit 20.000, borcum 6.000"*, *"Bu ay elimde ne kalıyor?"* Muhasebeci (`accountant`) ve Ödeme takipçisi (`payment-tracker`) `finance/` klasörünü günceller.
- **İki kat birlikte:** Bir ürün linki yapıştırıp *"Bunu alabilir miyim?"* diye sor; Bütçe köprüsü (`budget-bridge`) bunu bütçene ve borçlarına göre kontrol eder.

Türkçe ya da İngilizce yazabilirsin. Bu dosyalar ajanların repodaki hafızasıdır; uygulama ise kendi verilerini tarayıcında (ya da yapıt olarak kullanıyorsan Claude'da) tutar.

İsteğe bağlı skill'ler [SKILLS.md](SKILLS.md) dosyasında listeleniyor.

## Uygulama
`app.html`, herkesin kullanabileceği tek dosyalık bir bütçe + gardırop uygulamasıdır. Kurulum yok, hesap yok:

1. [Canlı demoyu](https://sadecemeliii.github.io/fashion-finance-agents/) aç ya da [`app.html`](app.html) dosyasını indirip herhangi bir tarayıcıda aç (telefon ya da bilgisayar). Demo örnek verilerini tarayıcında tutar; kendi verilerinle başlamak için **Ayarlar → Tüm verileri sil**'i kullan.
2. Dilini ve para birimini seç, şu an elindeki nakdi gir.
3. **Plan** sekmesinden gelirlerini ve düzenli faturalarını, kredi kartlarını, kredilerini ve diğer borçlarını, tek seferlik ödemeleri ekle.
4. Harcama ve gelirleri oldukça **+ Ekle** ile kaydet.

**Hiçbir şey kendiliğinden değişmez.** Nakdin sadece sen bir kayıt girdiğinde değişir. Faturalar ve taksitler *Yaklaşanlar* listesinde durur; gerçekten olduklarında **Ödendi** ya da **Geldi**'ye dokunursun. Günlük yeme içme ve yol tahminleri isteğe bağlıdır, varsayılan olarak kapalıdır ve sadece tahmini etkiler.

**Her şeyi sen yönetirsin.** Her gelir, fatura, kart, kredi, borç, kıyafet, alışveriş listesi ürünü ve kıyafet fotoğrafı uygulamadan eklenip kaldırılabilir. **Ayarlar**'dan dili ve para birimini değiştirebilir, kendi harcama ve gelir kategorilerini ekleyebilir (örneğin *Evcil hayvan*, *Hediye* ya da *Burs*) ya da kullanmadıklarını kaldırabilir, elindeki nakdi düzeltebilir, günlük tahminleri ayarlayabilir ve bütün verileri silebilirsin.

**Kendi kategorilerin.** Uygulama yaygın kategorilerle başlar (yeme içme, ulaşım, giyim, abonelik, eğlence, borç ödemesi, diğer; maaş, ek gelir, diğer gelir). **Ayarlar → Kategoriler** bölümünden istediğin kategoriyi ekleyebilir, ihtiyacın olmayanları kaldırabilirsin; yeni kategoriler kayıt formunda görünür ve harcama grafiğinde kendi renklerini alır. Geçmiş kayıtlar kategorilerini korur, **Varsayılan kategorilere dön** ilk listeyi geri getirir. *Borç ödemesi* her zaman kalır, çünkü kart ve borç bakiyeleri ona bağlıdır.

**İngilizce ve Türkçe.** Uygulama İngilizce ve Türkçe kullanılabilir. Telefon ya da tarayıcı Türkçeyse Türkçe açılır; dili istediğin zaman ilk ekrandan ya da **Ayarlar → Dil** bölümünden değiştirebilirsin. Tarihler, ay adları ve sayı biçimi dile göre değişir (örneğin İngilizcede `1,250.50`, Türkçede `1.250,50`). Dil değiştirince verilerin aynen kalır.

**Verilerin sende kalır.** Veriler sadece o cihazdaki tarayıcında saklanır. Bir kopyasını tutmak ya da başka cihaza geçmek için **Ayarlar → Yedeği indir**'i, geri yüklemek için **Yedeği geri yükle**'yi kullan. Sadece göz atmak istersen **Örnek verileri yükle** uygulamayı uydurma rakamlarla doldurur. Tarayıcılar bir sayfaya genelde yaklaşık 5 MB yer verir; bu, bütçe verilerinin yanında kabaca 50–100 kıyafet fotoğrafına yeter. Yer dolarsa uygulama seni uyarır.

Uygulama elindeki nakdi, her kartın borcunu ve kullanılabilir limitini, her kredi ve borçtan kalanı, yaklaşan ödemeleri, ay ay nakit akışı tahminini, kategoriye göre harcama grafiğini, gardırobunu, fiyatlarıyla alışveriş listeni, renk uyumu rehberini ve beden tablolarını gösterir.

| İlk açılış | Özet | Plan |
|---|---|---|
| <img src="docs/app-setup-tr.png" alt="İlk açılış: dil ve para birimi seçimi, elindeki nakit" width="260"> | <img src="docs/app-overview-tr.png" alt="Özet: nakit, kartlar, krediler, yaklaşan ödemeler" width="260"> | <img src="docs/app-plan-tr.png" alt="Plan: kartlar ve borçlar, aylara göre elde kalan, nakit akışı" width="260"> |

| Gardırop | Renk uyumu | Ayarlar |
|---|---|---|
| <img src="docs/app-wardrobe-tr.png" alt="Gardırop: sahip olunan parçalar" width="260"> | <img src="docs/app-colours-tr.png" alt="Renk uyumu: hangi renkler birbirine uyar" width="260"> | <img src="docs/app-settings-tr.png" alt="Ayarlar: dil, para birimi, nakit, günlük tahminler, yedek" width="260"> |

**Claude ile (isteğe bağlı).** Bu repoyu Claude ile ilk açtığında Claude bir kez, uygulamayı Claude'da yapıt (artifact) olarak kullanmak isteyip istemediğini sorar. Evet dersen uygulamayı senin için yayınlar; hayır dersen bir daha sormaz.

**Claude ile (isteğe bağlı).** Aynı dosya `db`, `user` ve `sample` yetkileriyle bir Claude artifact'i olarak yayınlanırsa verilerini artifact'in veritabanında tutar ve iki sekme daha açılır: kayıt ekleyip planı değiştirebilen ekonomi katıyla sohbet olan **Asistan** ve sohbette hazırlanan tabloların biriktiği **Tablolar**.

## Gizlilik
- Hesap, sunucu, takip ve reklam yok.
- İndirilen uygulama internete hiçbir istek göndermez. Rakamların ve fotoğrafların, sen bir yedek indirip kendin paylaşmadıkça cihazından çıkmaz.
- Örnek verilerdeki mağaza linkleri `example.com` adresine gider, gerçek mağazalar değildir.
- Uygulamayı Claude artifact'i olarak yayınlarsan verilerin onun yerine Claude'daki artifact veritabanında saklanır.

## Nasıl yapıldı
- Sade JavaScript ve CSS ile yazılmış, her şeyi içinde barındıran tek bir HTML dosyası: framework yok, derleme adımı yok, bağımlılık yok, kurulum yok.
- İndirildikten sonra internetsiz çalışır; telefonda ve bilgisayarda, açık ve koyu temada, İngilizce ve Türkçe.
- Ekrandaki bütün metinler `app.html` içindeki tek bir çeviri tablosundan geçer; yeni bir dil eklemek için bir tablo daha eklemek yeter.
- Yedekler sade JSON dosyalarıdır; verilerini okumak ve taşımak kolaydır.
- Ajanlar `.claude/agents/` klasöründe sade Markdown dosyalarıdır; beden tablosu aracı Pillow gerektiren küçük bir Python betiğidir.

## Katkı
Issue ve pull request'lere açığız. Lütfen kişisel verileri commit'lerin dışında tut: `wardrobe/` ve `finance/` klasörlerindeki örnek dosyaları kullan; gerçek fotoğrafları, bakiyeleri ya da hesap bilgilerini asla commit'leme.

## Repo yapısı
```
.claude/agents/      dokuz ajan tanımı
.claude/commands/    /fashion-table, /finance-table
.claude/skills/      repoya dahil edilen dış skill'ler (bkz. SKILLS.md)
wardrobe/            envanter, alışveriş listesi, kombinler, stil kuralları, renk uyumu, bedenler (örnek veri)
finance/             bütçe ve ödemeler (örnek veri)
tools/size_charts.py wardrobe/sizes.json'dan beden tablosu görselleri çizer
app.html             bütçe + gardırop uygulaması (app.html?demo örnek verilerle açar)
index.html           GitHub Pages'te demoyu açar
avatars/             uygulamanın kullandığı ajan resimleri
notes.md             ajanların ortak not defteri
```

## Lisans
Orijinal dosyalar için MIT. Repoya dahil edilen skill'ler kendi lisanslarını korur; bkz. [SKILLS.md](SKILLS.md).
