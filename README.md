# e-Tebligat Takibi

GİB Dijital Vergi Dairesi'ndeki e-tebligatları tek ekranda listeleyen, yalnız yerel bilgisayarda (127.0.0.1) çalışan Python paneli.

- Müşavir kendi hesabıyla girer; alt kullanıcı yetkisi veren tüm mükelleflerin tebligatları sırayla taranır.
- Belge türüne göre tahmini son gün hesaplanır, PDF/ekler indirilir, toplu ZIP ve yazdırma yapılır, Excel'e aktarılır.
- Windows / e-posta / Telegram bildirimi (uzak kanallara varsayılan olarak yalnız sayılar gider).
- Captcha otomatik çözülmez, tarama zarf açmaz; şifreler Windows DPAPI ile şifreli saklanır.

## Çalıştırma
```
pip install -r requirements.txt
python demo.py      # sahte verili deneme modu (GİB'e bağlanmaz)
python app.py       # gerçek panel
```
Giriş bilgileri istenirse ortam değişkenlerinden okunur (`.env.example`).

Ayrıntılı kullanım: [BENIOKU.md](BENIOKU.md). Demo verisindeki tüm unvan ve VKN'ler uydurmadır.
