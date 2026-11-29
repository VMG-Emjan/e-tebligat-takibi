"""Yeni tebligat ve yaklaşan son gün bildirimleri.

- Windows masaüstü bildirimi: yerel, müşteri adlarını içerebilir.
- E-posta / Telegram: veri yurt dışına ya da üçüncü tarafa gidebilir (KVKK m.9).
  Varsayılan olarak yalnız sayılar gönderilir; adlar ancak açıkça istenirse eklenir.
  Belge içeriği, belge no ya da VKN hiçbir kanala gönderilmez.
"""
from __future__ import annotations

import json
import smtplib
import ssl
import subprocess
import sys
import urllib.parse
import urllib.request
from email.message import EmailMessage

VARSAYILAN = {
    "masaustu": True,
    "yaklasan_gun": 3,           # son güne bu kadar gün kalanlar hatırlatılır
    "uzakta_adlar": False,       # e-posta / Telegram'da müşteri adları
    "eposta": {"acik": False, "sunucu": "", "port": 587, "kullanici": "", "sifre": "",
               "gonderen": "", "alici": ""},
    "telegram": {"acik": False, "token": "", "chat_id": ""},
}
GIZLI = {("eposta", "sifre"), ("telegram", "token")}


def birlestir(eski: dict | None, yeni: dict) -> dict:
    """Boş gelen gizli alanlar eski değeri korur."""
    sonuc = json.loads(json.dumps(VARSAYILAN))
    for k, v in (eski or {}).items():
        if isinstance(v, dict):
            sonuc.setdefault(k, {}).update(v)
        else:
            sonuc[k] = v
    for k, v in (yeni or {}).items():
        if isinstance(v, dict):
            for kk, vv in v.items():
                if (k, kk) in GIZLI and not vv:
                    continue
                sonuc.setdefault(k, {})[kk] = vv
        else:
            sonuc[k] = v
    return sonuc


def maskele(ayar: dict) -> dict:
    a = json.loads(json.dumps(ayar))
    for k, kk in GIZLI:
        a[k][kk + "_var"] = bool(a[k].get(kk))
        a[k][kk] = ""
    return a


# ---- kanallar -----------------------------------------------------------
def masaustu(baslik: str, metin: str) -> None:
    if sys.platform != "win32":
        return
    def x(s: str) -> str:
        return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                 .replace('"', "&quot;").replace("'", "''"))
    betik = f"""
[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null
[Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] > $null
$x = New-Object Windows.Data.Xml.Dom.XmlDocument
$x.LoadXml('<toast><visual><binding template="ToastGeneric"><text>{x(baslik)}</text><text>{x(metin)}</text></binding></visual></toast>')
$app = '{{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}}\\WindowsPowerShell\\v1.0\\powershell.exe'
[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($app).Show([Windows.UI.Notifications.ToastNotification]::new($x))
"""
    subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", betik],
                   capture_output=True, timeout=30, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))


def eposta(a: dict, konu: str, metin: str) -> None:
    m = EmailMessage()
    m["Subject"] = konu
    m["From"] = a.get("gonderen") or a["kullanici"]
    m["To"] = a["alici"]
    m.set_content(metin)
    port = int(a.get("port") or 587)
    baglam = ssl.create_default_context()
    if port == 465:
        with smtplib.SMTP_SSL(a["sunucu"], port, context=baglam, timeout=30) as s:
            s.login(a["kullanici"], a["sifre"]); s.send_message(m)
    else:
        with smtplib.SMTP(a["sunucu"], port, timeout=30) as s:
            s.starttls(context=baglam); s.login(a["kullanici"], a["sifre"]); s.send_message(m)


def telegram(a: dict, metin: str) -> None:
    url = f"https://api.telegram.org/bot{a['token']}/sendMessage"
    veri = urllib.parse.urlencode({"chat_id": a["chat_id"], "text": metin}).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=veri), timeout=30) as r:
        if not json.loads(r.read()).get("ok"):
            raise RuntimeError("Telegram mesajı kabul etmedi")


# ---- metin ve gönderim ---------------------------------------------------
def metinler(yeniler: dict[str, int], yaklasanlar: list[dict], adlar: bool) -> tuple[str, str]:
    parcalar = []
    if yeniler:
        n = sum(yeniler.values())
        if adlar:
            parcalar.append(f"{n} yeni tebligat: " + ", ".join(f"{u} ({s})" for u, s in yeniler.items()))
        else:
            parcalar.append(f"{n} yeni tebligat ({len(yeniler)} hesap)")
    if yaklasanlar:
        if adlar:
            parcalar.append("Son günü yaklaşan: " + ", ".join(
                f"{t['unvan']} – {t['belge_turu']} ({t['kalan_gun']} gün)" for t in yaklasanlar))
        else:
            en_az = min(t["kalan_gun"] for t in yaklasanlar)
            parcalar.append(f"Son günü yaklaşan {len(yaklasanlar)} tebligat (en yakını {en_az} gün)")
    return "e-Tebligat Paneli", ". ".join(parcalar) + ". Ayrıntı için paneli açın."


def gonder(ayar: dict, yeniler: dict[str, int], yaklasanlar: list[dict]) -> list[str]:
    """Gönderilen kanalları döner; hatalar kanal adıyla birlikte listelenir."""
    if not yeniler and not yaklasanlar:
        return []
    sonuc = []
    baslik, yerel = metinler(yeniler, yaklasanlar, True)
    _, uzak = metinler(yeniler, yaklasanlar, bool(ayar.get("uzakta_adlar")))
    kanallar = []
    if ayar.get("masaustu"):
        kanallar.append(("Windows", lambda: masaustu(baslik, yerel)))
    if ayar["eposta"].get("acik"):
        kanallar.append(("E-posta", lambda: eposta(ayar["eposta"], baslik, uzak)))
    if ayar["telegram"].get("acik"):
        kanallar.append(("Telegram", lambda: telegram(ayar["telegram"], f"{baslik}\n{uzak}")))
    for ad, f in kanallar:
        try:
            f(); sonuc.append(ad)
        except Exception as e:
            sonuc.append(f"{ad} HATA: {e}")
    return sonuc
