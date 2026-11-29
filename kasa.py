"""Müşavirin kendi GİB giriş bilgisini Windows DPAPI ile saklar.

Şifreli veri yalnız bu Windows kullanıcısıyla, bu bilgisayarda çözülebilir.
Müşteri şifresi hiçbir zaman saklanmaz.
"""
from __future__ import annotations

import json
from pathlib import Path

try:
    import win32crypt  # pywin32
except ImportError:  # pragma: no cover
    win32crypt = None


class Kasa:
    def __init__(self, yol: Path) -> None:
        self.yol = yol

    @property
    def kullanilabilir(self) -> bool:
        return win32crypt is not None

    @property
    def var(self) -> bool:
        return self.yol.exists()

    def yaz(self, d: dict) -> None:
        if not self.kullanilabilir:
            raise RuntimeError("pywin32 yok, gizli bilgi saklanamaz")
        veri = json.dumps(d).encode("utf-8")
        sifreli = win32crypt.CryptProtectData(veri, "e-Tebligat Paneli", None, None, None, 0)
        self.yol.parent.mkdir(parents=True, exist_ok=True)
        self.yol.write_bytes(sifreli)

    def kaydet(self, userid: str, sifre: str) -> None:
        self.yaz({"userid": userid, "sifre": sifre})

    def oku(self) -> dict | None:
        if not (self.var and self.kullanilabilir):
            return None
        _, veri = win32crypt.CryptUnprotectData(self.yol.read_bytes(), None, None, None, 0)
        return json.loads(veri.decode("utf-8"))

    def kullanici_kodu(self) -> str | None:
        b = self.oku()
        return b["userid"] if b else None

    def sil(self) -> None:
        if self.var:
            self.yol.unlink()
