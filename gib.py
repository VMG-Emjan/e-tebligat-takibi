"""GİB Dijital Vergi Dairesi adaptörü.

Yalnız portalın kendi kullandığı uç noktaları, insan hızında çağırır.
Captcha asla otomatik çözülmez: kodu kullanıcı yazar.
Okunmamış bir tebligatın zarfı yalnız açık onayla (zarf_ac=True) açılır.
"""
from __future__ import annotations

import json
import threading
import time
import urllib.error
import urllib.request

BASE = "https://dijital.gib.gov.tr/apigateway"
BEKLEME = 0.7  # istekler arası saniye


class GibHata(Exception):
    pass


class OturumKapandi(GibHata):
    pass


def _mesaj(cevap) -> str | None:
    if isinstance(cevap, dict):
        for m in cevap.get("messages") or []:
            if (m or {}).get("type") == "ERROR":
                return m.get("text") or "GİB hata döndü"
    return None


class GibOturum:
    def __init__(self) -> None:
        self.token: str | None = None
        self.aktif_vkn: str | None = None  # None = müşavirin kendi hesabı
        self.kullanici: dict | None = None
        self._son_istek = 0.0
        self.kilit = threading.RLock()  # müşteri geçişi tek seferde bir iş

    # ---- düşük seviye -------------------------------------------------
    def _istek(self, yontem: str, yol: str, govde=None, token: str | None = None, ham=False):
        bekle = BEKLEME - (time.time() - self._son_istek)
        if bekle > 0:
            time.sleep(bekle)
        url = yol if yol.startswith("http") else BASE + yol
        veri = None if govde is None else json.dumps(govde).encode("utf-8")
        basliklar = {
            "Accept": "application/json, text/plain, */*",
            "Origin": "https://dijital.gib.gov.tr",
            "Referer": "https://dijital.gib.gov.tr/portal",
            "ui-client": "fe",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) e-Tebligat-Paneli",
        }
        if veri is not None:
            basliklar["Content-Type"] = "application/json"
        tok = token if token is not None else self.token
        if tok:
            basliklar["Authorization"] = "Bearer " + tok
        req = urllib.request.Request(url, data=veri, method=yontem, headers=basliklar)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                icerik = r.read()
        except urllib.error.HTTPError as e:
            icerik = e.read()
            if e.code == 401:
                self.token = None
                self.aktif_vkn = None
                raise OturumKapandi("GİB oturumu kapandı, yeniden giriş gerekiyor") from None
            try:
                j = json.loads(icerik)
            except Exception:
                j = None
            raise GibHata(_mesaj(j) or f"GİB HTTP {e.code}") from None
        except urllib.error.URLError as e:
            raise GibHata(f"GİB'e ulaşılamadı: {e.reason}") from None
        finally:
            self._son_istek = time.time()
        if ham:
            return icerik
        try:
            j = json.loads(icerik) if icerik else {}
        except ValueError:
            raise GibHata("GİB beklenmeyen yanıt döndü") from None
        hata = _mesaj(j)
        if hata:
            raise GibHata(hata)
        return j

    # ---- giriş --------------------------------------------------------
    def captcha(self) -> dict:
        j = self._istek("GET", "/captcha/getnewcaptcha", token="")
        return {"cid": j["cid"], "img": j["captchaImgBase64"]}

    def giris(self, userid: str, sifre: str, dk: str, cid: str) -> dict:
        """{'tamam': True} ya da iki adımlı doğrulama için {'iki_adim': {...}}"""
        j = self._istek("POST", "/auth/tdvd/login",
                        {"userid": userid, "sifre": sifre, "dk": dk, "imageId": cid}, token="")
        if j.get("uuid"):
            return {"iki_adim": {"uuid": j["uuid"], "tip": j.get("notificationType") or "SMS",
                                  "gecici_token": j.get("token")}}
        if not j.get("token"):
            raise GibHata("Giriş başarısız (token gelmedi)")
        self._oturum_ac(j["token"])
        return {"tamam": True}

    def otp_gonder(self, uuid: str, tip: str, gecici_token: str | None) -> None:
        self._istek("POST", "/auth/tdvd/two-factor/send-otp",
                    {"uuid": uuid, "notificationType": tip}, token=gecici_token or "")

    def otp_onay(self, uuid: str, kod: str) -> None:
        j = self._istek("POST", "/auth/tdvd/two-factor/otp-onay-login",
                        {"onayKodu": kod, "uuid": uuid}, token="")
        if not j.get("token"):
            raise GibHata("Onay kodu kabul edilmedi")
        self._oturum_ac(j["token"])

    def _oturum_ac(self, token: str) -> None:
        self.token = token
        self.aktif_vkn = None
        self.kullanici = self._istek("GET", "/auth/tdvd/user-info")
        if self.kullanici.get("token"):
            self.token = self.kullanici["token"]

    def cikis(self) -> None:
        if self.token:
            try:
                self._istek("POST", "/auth/tdvd/logout", {})
            except GibHata:
                pass
        self.token = None
        self.aktif_vkn = None
        self.kullanici = None

    @property
    def acik(self) -> bool:
        return bool(self.token)

    # ---- müşteri geçişi ---------------------------------------------------
    def musteriler(self) -> list[dict]:
        self.kendi_hesaba_don()
        j = self._istek("GET", "/auth/alt-kullanici-yetki/alt-kullanici-listele")
        return j.get("altKullaniciyaGecList") or []

    def gec(self, vkn: str) -> None:
        if self.aktif_vkn == vkn:
            return
        self.kendi_hesaba_don()
        j = self._istek("POST", "/auth/alt-kullanici-yetki/alt-kullaniciya-gec", {"vkn": vkn})
        if j.get("token"):
            self.token = j["token"]
        if not j.get("gecisYapildiMi", True):
            raise GibHata("Müşteriye geçiş yapılamadı")
        self.aktif_vkn = vkn

    def kendi_hesaba_don(self) -> None:
        if self.aktif_vkn is None:
            return
        j = self._istek("POST", "/auth/alt-kullanici-yetki/ust-kullaniciya-gec", {})
        if isinstance(j, dict) and j.get("token"):
            self.token = j["token"]
        self.aktif_vkn = None

    # ---- tebligat -------------------------------------------------------
    def tebligatlar(self) -> list[dict]:
        """Aktif hesabın (arşivlenmemiş) tebligat listesi. Zarf açmaz."""
        satirlar, sayfa = [], 1
        while True:
            j = self._istek("POST", "/etebligat/etebligat/tebligat-listele", {
                "meta": {"pagination": {"pageNo": sayfa, "pageSize": 50},
                         "sortFieldName": "id", "sortType": "ASC", "filters": []}})
            satirlar += (j.get("data") or {}).get("tebligatDtoList") or []
            toplam_sayfa = (j.get("pageDetail") or {}).get("totalPage") or 1
            if sayfa >= toplam_sayfa:
                return satirlar
            sayfa += 1

    def belgeleri_getir(self, satir: dict, zarf_ac: bool = False) -> list[tuple[str, bytes]]:
        """[(dosya_adi, ham_icerik)] döner. Okunmamış tebligatta zarf_ac=True şart."""
        if not satir.get("mukellefOkumaZamani") and not zarf_ac:
            raise GibHata("Tebligat okunmamış: zarfı açmak için açık onay gerekiyor")
        self._istek("POST", "/etebligat/etebligat/zarf-detay-sorgula",
                    {"tarafId": satir["tarafId"], "tarafSecureId": satir["tarafSecureId"]})
        ek = self._istek("POST", "/etebligat/etebligat/belge-ek-listele",
                         {"tebligId": satir["tebligId"], "tebligSecureId": satir["tebligSecureId"]})
        belgeler = []
        for b in [ek.get("tebligBelge")] + list(ek.get("ekler") or []):
            if not b:
                continue
            j = self._istek("POST", "/etebligat/etebligat/belge-getir", {"data": {
                "id": b["id"], "secureId": b["secureId"], "belgeTip": b.get("belgeTip"),
                "tarafId": satir["tarafId"], "tarafSecureId": satir["tarafSecureId"],
                "uzanti": b.get("uzanti"), "belgeAdi": b.get("adi")}})
            link = j.get("reportLink")
            if not link:
                continue
            icerik = self._istek("GET", link, token="", ham=True)
            belgeler.append((b.get("adi") or "belge.pdf", icerik))
            del link  # indirme bağlantısı saklanmaz
        return belgeler
