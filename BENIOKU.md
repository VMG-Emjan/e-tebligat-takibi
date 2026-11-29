# e-Tebligat Paneli

Müşavirin kendi GİB hesabıyla girip, alt kullanıcı yetkisi veren tüm müşterilerin e-tebligatlarını tek ekranda listeler. Yalnız bu bilgisayarda çalışır (127.0.0.1:8765).

## Çalıştırma
`baslat.bat` dosyasına çift tıklayın. Panel tarayıcıda açılır. Kapatmak için siyah pencereyi kapatın.

Gerekenler: Python 3.10+, `openpyxl` (Excel için), `pywin32` (şifreyi hatırlamak için), `pypdf` (toplu yazdırma için).

**Deneme modu:** `demo-baslat.bat` paneli sahte verilerle açar (http://127.0.0.1:8766). Gerçek GİB'e bağlanmaz, `veri/` klasörüne dokunmaz. Verisi `veri-demo/` ve `indirilen-demo/` klasörlerinde durur. Girişte her bilgi kabul edilir. `demo-baslat.bat --sifirla` veriyi baştan üretir.
Yeni bir bilgisayarda bir kez şunu çalıştırın: `pip install -r requirements.txt`

`veri/` ve `indirilen-tebligatlar/` klasörleri ilk çalıştırmada kendiliğinden oluşur. Bu klasörler pakete konmaz, çünkü müşteri verisi içerirler.

## Kullanım
1. **GİB'e giriş yap**: kullanıcı kodu, şifre ve doğrulama kodu girilir. GİB SMS isterse kod sorulur.
   - İsteğe bağlı: alanlar boş bırakılırsa `GIB_KULLANICI_KODU` ve `GIB_SIFRE` ortam değişkenleri kullanılır (bkz. `.env.example`).
   - "Hatırla" seçilirse şifre Windows DPAPI ile şifreli saklanır. Sonraki girişlerde yalnız doğrulama kodu yazılır.
2. **Tümünü tara**: önce kendi hesabınız, sonra yetki veren her müşteri sırayla taranır (müşteriye geç → listele → geri dön).
3. **Hesaplar** tablosu her hesabın son kontrolünü gösterir.
   - Hata alan, hiç taranmamış ya da 3 günden uzun süredir kontrol edilmemiş hesaplar kırmızı/turuncu görünür.
4. **Tebligatlar** tablosunda iki tarih var:
   - Tebliğ tarihi: GİB'in kendi kaydı.
   - Tahmini son gün: belge türüne göre hesaplanır, yalnız yol gösterir.
5. **PDF**:
   - Açılmış tebligatta "PDF indir" düğmesi var.
   - Okunmamış tebligatta "Zarfı aç…" düğmesi var. Bu zarfı açar, onayınız istenir.
   - Dosyalar `indirilen-tebligatlar/<VKN_unvan>/` altına kaydedilir. İmzalı asıl paket yanında `.p7s` olarak durur.
   - Ekler asıl belgeyle birlikte iner (`…_ek1_<ad>.pdf`). Ayrıntı panelindeki "Belgeler" kutusunda asıl belge ve her ek ayrı ayrı açılır. Tablodaki "İndirildi · N ek" yazısı belgenin bu bilgisayarda olduğunu gösterir.
   - **Toplu işlem**: tablodaki kutularla belgeleri seçin (başlıktaki kutu listedekilerin tümünü seçer). Seçim çubuğundan:
     - **İndir (ZIP)**: eksik olanlar GİB'den indirilir, sonra hepsi ekleriyle tek ZIP'te verilir. Her müşteri kendi klasöründedir.
     - **Yazdır**: belgeler ekleriyle tek PDF'te birleştirilir. Açılınca yazdırma penceresi gelir (`pypdf` gerekir).
     - **İncelendi işaretle**: seçilenlerin büro takip durumu.
   - Toplu işlem **zarf açmaz**: GİB'de açılmamış belgeler atlanır ve sonuçta listelenir. Bunları tek tek "GİB'de zarfı aç" ile indirin.
6. **Excel**: tüm tebligatları ve kontrol durumunu dışa aktarır.
7. **Bildirimler**: her taramadan sonra yeni tebligat varsa bildirim gider. Son günü yaklaşanlar (varsayılan 3 gün) günde bir kez hatırlatılır.
   - **Windows bildirimi**: varsayılan olarak açık, müşteri adlarını içerir.
   - **E-posta (SMTP)**: Gmail için "uygulama şifresi" gerekir.
   - **Telegram**: @BotFather'dan alınan bot token ve chat ID gerekir.
   - E-posta ve Telegram'a varsayılan olarak **yalnız sayılar** gider. Müşteri adları ancak ayarlarda açıkça seçilirse eklenir.
   - Belge içeriği, belge no ve VKN hiçbir kanala gönderilmez.
   - SMTP şifresi ve Telegram token'ı `veri/bildirim.bin` dosyasında DPAPI ile şifreli saklanır.

## Ekran (tasarım: Google Stitch)
- **Üst çubuk**: GİB oturumu, son başarılı kontrol saati, "Tüm hesapları kontrol et".
- **Kapsam çubuğu**: "N/M hesap kontrol edildi". Kontrol edilemeyen hesap varsa uyarı şeridi çıkar. Eksik kontrol, "tebligat yok" anlamına gelmez.
- **Dört kart**: Acil işlem (7 gün içinde süresi dolan), Yeni belge, Kontrol hatası, İncelenmemiş.
- **Sekmeler**:
  - Öncelikli: süresi yaklaşan, yeni ya da tebliğ tarihi henüz oluşmamış belgeler.
  - Tüm tebligatlar.
  - Hesaplar.
- **"İncele"** sağdan ayrıntı panelini açar. Panelde şunlar ayrı ayrı gösterilir:
  - Tahmini süre.
  - GİB'deki durum: açıldı / açılmamış.
  - Büro takip durumu: Yeni / İncelenmedi / İncelendi.
- **"İncelendi" işareti** yalnız panelde tutulur, GİB'deki okunma durumunu değiştirmez.
- Tasarım kaynakları `tasarim/` klasöründe:
  - Stitch prompt'u ve tasarım sistemi.
  - Eski ekranın yedeği.

## Güvenlik
- Müşteri şifresi kullanılmaz ve saklanmaz.
- Captcha otomatik çözülmez.
- Tarama zarf açmaz, GİB'deki okundu durumunu değiştirmez.
- Veriler `veri/` klasöründe durur (`tebligat.db`, `kasa.bin`). Bu klasörü paylaşmayın.

## Dosyalar
| Dosya | İçerik |
|---|---|
| `gib.py` | GİB uç noktaları |
| `depo.py` | SQLite deposu |
| `sureler.py` | Tarih ve son gün hesabı |
| `cms.py` | İmzalı paketten PDF çıkarma |
| `kasa.py` | DPAPI ile şifre saklama |
| `bildirim.py` | Windows / e-posta / Telegram bildirimi |
| `app.py` | Yerel sunucu, toplu indirme (ZIP) ve yazdırma |
| `demo.py` | Sahte verili deneme modu |
| `static/index.html` | Panel ekranı |
