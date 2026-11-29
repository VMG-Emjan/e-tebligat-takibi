"""Tarih çözümleme ve belge türüne göre TAHMİNİ işlem son günü.

Asıl tebliğ tarihi GİB'in kendi 'tebligZamani' alanıdır; burada hesaplanmaz.
Son gün yalnız yol göstericidir: belgedeki süre her zaman esastır.
Son gün hafta sonuna denk gelirse pazartesiye kaydırılır (VUK 18); resmi
tatiller hesaba katılmaz, bu yüzden 'tahmini'dir.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta

_TR = str.maketrans("İIıŞşĞğÜüÖöÇç", "IIISSGGUUOOCC")


def _norm(s: str) -> str:
    return (s or "").translate(_TR).upper()


# (anahtar kelime, gün, açıklama) — ilk eşleşen kullanılır
KURALLAR = [
    ("ODEME EMRI", 15, "Ödeme emri: 15 gün içinde ödeme ya da dava (6183 s. K. m.58)"),
    ("IHBARNAME", 30, "İhbarname: 30 gün içinde dava / uzlaşma başvurusu"),
    ("IDARI PARA CEZASI", 15, "İdari para cezası: 15 gün içinde itiraz; trafik cezasında 15 günde ödeme indirimi"),
    ("UZLASMA", 15, "Uzlaşma: yazıdaki tarihi kontrol edin"),
    ("HACIZ", 7, "Haciz bildirimi: 7 gün içinde bildirim / itiraz"),
]


def zaman_coz(s: str | None) -> datetime | None:
    if not s:
        return None
    for bicim in ("%d/%m/%Y %H:%M:%S", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, bicim)
        except ValueError:
            pass
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        return None


def son_gun(belge_turu: str, teblig: datetime | None) -> tuple[date | None, str]:
    if not teblig:
        return None, ""
    n = _norm(belge_turu)
    for anahtar, gun, aciklama in KURALLAR:
        if anahtar in n:
            d = teblig.date() + timedelta(days=gun)
            while d.weekday() >= 5:
                d += timedelta(days=1)
            return d, aciklama
    if "KEYS" in n:
        return None, "Bilgilendirme yazısı: içeriği okuyun, süre varsa yazıda belirtilir"
    return None, "Süre belge içeriğine göre: belgeyi okuyun"
