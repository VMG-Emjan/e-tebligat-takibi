Serbest Muhasebeci Mali Müşavirler (SMMM) için hazırlanan **e-Tebligat Takibi** kurumsal masaüstü yönetim paneli başarıyla tasarlandı.

### Öne Çıkan Tasarım ve Fonksiyonel Kararlar:
1. **Üst Başlık ve Oturum Durumu:** 
   - “e-Tebligat Takibi” marka alanı ve aktif GİB entegrasyon göstergesi.
   - Kullanıcı oturum bilgisi (Sicil no: 00/00000, uydurma) ve son başarılı kontrol zaman damgası (`01 Ocak 2026, 08:35`).
   - Petrol yeşili (`#0B5F69`) renginde “Tüm hesapları kontrol et” butonu ile “Bildirimler (3)”, “Excel'e aktar” ve “Çıkış” hızlı eylemleri.

2. **Kapsam Gösterge Çubuğu (46/48):**
   - 2 mükellef hesabında yaşanan bağlantı/yetki hatasını açıkça belirten ve eksik kapsamın "0 bildirim" anlamına gelmediğini vurgulayan sarı uyarı şeridi ile “Hatalı 2 hesabı yeniden dene” aksiyonu.

3. **4 KPI Özet Kartı:**
   - **Acil İşlem (7):** Son 3 gün içinde yasal işlem süresi dolacak tebligatlar (kırmızı vurgu).
   - **Yeni Belge (12):** Son 24 saat içinde gelen e-Tebligatlar (mavi vurgu).
   - **Kontrol Hatası (2):** Şifre/yetki yenilemesi gereken hesaplar (amber vurgu).
   - **İncelenmemiş (34):** Büro ekibince açılmamış kayıtlar (nötr gri vurgu).

4. **Öncelikli Tebligatlar Tablosu:**
   - Sekmeli gezinme yapısı (*Öncelikli (7)*, *Tüm tebligatlar (46)*, *Hesaplar (48)*).
   - Arama ve filtreleme çubuğu (Gönderen kurum, belge türü, GİB durumu, takip durumu).
   - Çift satırlı okunabilir hücreler (Unvan + VKN, Belge türü + Belge no, Tebliğ tarihi + otomatik tebellüğ notu).
   - Acil satırlar tüm satır kırmızıya boyanmak yerine sol kenar vurgusu (`border-l-4 border-red-500`) ile göz yormadan belirginleştirildi.
   - Her belgenin hesaplanabilir yasal süresi olamayacağı gerçeğiyle "Hesaplanamadı / Bilgi amaçlı" etiketleri dahil edildi.

5. **İnceleme Detay Çekmecesi (Flyout Drawer):**
   - Seçilen ödeme emri için GİB açılış durumu ile büro takip durumu ayrıştırıldı.
   - “Belgeyi görüntüle”, “PDF indir”, “GİB'de zarfı aç” ve birincil “İncelendi olarak işaretle” eylemleri eklendi.

6. **Yasal Süre Sorumluluk Reddi (Disclaimer):**
   - Alt kısımda VUK ve Tebligat Kanunu hükümlerini hatırlatan resmi yasal uyarı yer almaktadır.