"""SQLite deposu: müşteriler, tebligatlar, tarama geçmişi."""
from __future__ import annotations

import json
import sqlite3
import threading
from datetime import datetime, timedelta
from pathlib import Path

import sureler

SEMA = """
CREATE TABLE IF NOT EXISTS musteri (
  vkn TEXT PRIMARY KEY,
  unvan TEXT,
  kendi INTEGER DEFAULT 0,
  onayli INTEGER DEFAULT 1,
  aktif INTEGER DEFAULT 1,          -- son müşteri listesinde var mı
  son_basarili TEXT,
  son_deneme TEXT,
  son_hata TEXT
);
CREATE TABLE IF NOT EXISTS tebligat (
  teblig_id TEXT PRIMARY KEY,
  vkn TEXT NOT NULL,
  kurum TEXT, alt_kurum TEXT, belge_turu TEXT, belge_no TEXT,
  gonderim TEXT, teblig TEXT, mukellef_okuma TEXT, oto_okunma TEXT,
  ilk_gorulme TEXT NOT NULL,
  son_gorulme TEXT,
  yeni INTEGER DEFAULT 1,
  pdf_yolu TEXT
);
CREATE INDEX IF NOT EXISTS ix_teb_vkn ON tebligat(vkn);
CREATE TABLE IF NOT EXISTS ayar (anahtar TEXT PRIMARY KEY, deger TEXT);
CREATE TABLE IF NOT EXISTS tarama (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  baslangic TEXT, bitis TEXT, durum TEXT, ozet TEXT
);
"""

ILK_TARAMA_YENI_GUN = 15  # ilk taramada yalnız son 15 günün tebligatları "yeni" sayılır


def _dosyalar(d: dict) -> list[str]:
    """Kayıtlı dosya listesi; eski kayıtlarda yalnız asıl belge bilinir."""
    if d.get("dosyalar"):
        try:
            return list(json.loads(d["dosyalar"]))
        except ValueError:
            pass
    return [d["pdf_yolu"]] if d.get("pdf_yolu") else []


def simdi() -> str:
    return datetime.now().isoformat(timespec="seconds")


class Depo:
    def __init__(self, yol: Path) -> None:
        yol.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(yol), check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SEMA)
        self.kilit = threading.Lock()
        kolonlar = {r[1] for r in self.db.execute("PRAGMA table_info(tebligat)")}
        if "incelendi" not in kolonlar:  # panel içi takip durumu (GİB'deki okunmadan ayrı)
            with self.db:
                self.db.execute("ALTER TABLE tebligat ADD COLUMN incelendi INTEGER DEFAULT 0")
                self.db.execute("ALTER TABLE tebligat ADD COLUMN incelenme TEXT")
                self.db.execute("UPDATE tebligat SET incelendi = CASE WHEN yeni=1 THEN 0 ELSE 1 END")
        if "dosyalar" not in kolonlar:  # indirilen tüm dosyalar (asıl belge + ekler), JSON liste
            with self.db:
                self.db.execute("ALTER TABLE tebligat ADD COLUMN dosyalar TEXT")

    # ---- müşteri ---------------------------------------------------------
    def musterileri_guncelle(self, liste: list[dict], kendi: dict) -> None:
        with self.kilit, self.db:
            self.db.execute("UPDATE musteri SET aktif=0 WHERE kendi=0")
            self.db.execute(
                "INSERT INTO musteri(vkn,unvan,kendi,onayli,aktif) VALUES(?,?,1,1,1) "
                "ON CONFLICT(vkn) DO UPDATE SET unvan=excluded.unvan, kendi=1, aktif=1",
                (kendi["vkn"], kendi["unvan"]))
            for m in liste:
                self.db.execute(
                    "INSERT INTO musteri(vkn,unvan,onayli,aktif) VALUES(?,?,?,1) "
                    "ON CONFLICT(vkn) DO UPDATE SET unvan=excluded.unvan, onayli=excluded.onayli, aktif=1",
                    (m["yetkiVerenVkn"], m.get("yetkiVerenUnvan") or m["yetkiVerenVkn"],
                     1 if m.get("onayDurumu") else 0))

    def kontrol_sonucu(self, vkn: str, hata: str | None) -> None:
        with self.kilit, self.db:
            if hata:
                self.db.execute("UPDATE musteri SET son_deneme=?, son_hata=? WHERE vkn=?",
                                (simdi(), hata, vkn))
            else:
                self.db.execute("UPDATE musteri SET son_deneme=?, son_basarili=?, son_hata=NULL WHERE vkn=?",
                                (simdi(), simdi(), vkn))

    def musteriler(self) -> list[dict]:
        q = """SELECT m.*,
                 (SELECT COUNT(*) FROM tebligat t WHERE t.vkn=m.vkn) AS toplam,
                 (SELECT COUNT(*) FROM tebligat t WHERE t.vkn=m.vkn AND t.mukellef_okuma IS NULL) AS okunmamis,
                 (SELECT COUNT(*) FROM tebligat t WHERE t.vkn=m.vkn AND t.yeni=1) AS yeni,
                 (SELECT COUNT(*) FROM tebligat t WHERE t.vkn=m.vkn AND t.incelendi=0) AS incelenmemis
               FROM musteri m WHERE m.aktif=1 ORDER BY m.kendi DESC, m.unvan"""
        return [dict(r) for r in self.db.execute(q)]

    # ---- tebligat -------------------------------------------------------
    def tebligatlari_kaydet(self, vkn: str, satirlar: list[dict]) -> int:
        """Yeni gelen tebligat sayısını döner."""
        t = simdi()
        with self.kilit, self.db:
            ilk = self.db.execute("SELECT COUNT(*) FROM tebligat WHERE vkn=?", (vkn,)).fetchone()[0] == 0
            esik = datetime.now() - timedelta(days=ILK_TARAMA_YENI_GUN)
            yeni_sayisi = 0
            for s in satirlar:
                tid = str(s.get("tebligId") or s.get("tarafId"))
                var = self.db.execute("SELECT 1 FROM tebligat WHERE teblig_id=?", (tid,)).fetchone()
                alanlar = (s.get("kurumAciklama"), s.get("altKurum"), s.get("belgeTuruAciklama"),
                           s.get("belgeNo"), s.get("gonderimZamani"), s.get("tebligZamani"),
                           s.get("mukellefOkumaZamani"), s.get("gerceklesenOtomatikOkunmaZamani"))
                if var:
                    self.db.execute(
                        "UPDATE tebligat SET kurum=?,alt_kurum=?,belge_turu=?,belge_no=?,gonderim=?,teblig=?,"
                        "mukellef_okuma=?,oto_okunma=?,son_gorulme=? WHERE teblig_id=?", (*alanlar, t, tid))
                    continue
                g = sureler.zaman_coz(s.get("gonderimZamani"))
                yeni = 1 if (not ilk or (g and g >= esik)) else 0
                yeni_sayisi += yeni
                # ilk taramadaki eski kayıtlar "geçmiş kayıt" sayılır: incelendi=1
                self.db.execute(
                    "INSERT INTO tebligat(teblig_id,vkn,kurum,alt_kurum,belge_turu,belge_no,gonderim,teblig,"
                    "mukellef_okuma,oto_okunma,ilk_gorulme,son_gorulme,yeni,incelendi) "
                    "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (tid, vkn, *alanlar, t, t, yeni, 0 if yeni else 1))
            return yeni_sayisi

    def tebligatlar(self) -> list[dict]:
        q = """SELECT t.*, m.unvan, m.kendi FROM tebligat t JOIN musteri m ON m.vkn=t.vkn
               WHERE m.aktif=1"""
        bugun = datetime.now().date()
        out = []
        for r in self.db.execute(q):
            d = dict(r)
            g = sureler.zaman_coz(d["gonderim"])
            tb = sureler.zaman_coz(d["teblig"])
            sg, aciklama = sureler.son_gun(d["belge_turu"], tb)
            d["gonderim_iso"] = g.isoformat() if g else None
            d["teblig_iso"] = tb.isoformat() if tb else None
            d["teblig_edildi"] = bool(tb and tb <= datetime.now())
            d["son_gun"] = sg.isoformat() if sg else None
            d["kalan_gun"] = (sg - bugun).days if sg else None
            d["sure_aciklama"] = aciklama
            d["dosyalar"] = _dosyalar(d)
            out.append(d)
        out.sort(key=lambda d: d["gonderim_iso"] or "", reverse=True)
        return out

    def tebligat(self, teblig_id: str) -> dict | None:
        r = self.db.execute("SELECT t.*, m.unvan, m.kendi FROM tebligat t JOIN musteri m ON m.vkn=t.vkn "
                            "WHERE teblig_id=?", (teblig_id,)).fetchone()
        if not r:
            return None
        d = dict(r)
        d["dosyalar"] = _dosyalar(d)
        return d

    def goruldu(self, idler: list[str] | None) -> None:
        with self.kilit, self.db:
            if idler is None:
                self.db.execute("UPDATE tebligat SET yeni=0")
            else:
                self.db.executemany("UPDATE tebligat SET yeni=0 WHERE teblig_id=?", [(i,) for i in idler])

    def incele(self, idler: list[str] | None, deger: bool = True) -> None:
        """Panel içi takip durumu. GİB'deki okunma durumunu DEĞİŞTİRMEZ."""
        t = simdi() if deger else None
        with self.kilit, self.db:
            if idler is None:
                self.db.execute("UPDATE tebligat SET incelendi=?, incelenme=?, yeni=0 WHERE incelendi<>?",
                                (int(deger), t, int(deger)))
            else:
                self.db.executemany("UPDATE tebligat SET incelendi=?, incelenme=?, yeni=CASE WHEN ? THEN 0 ELSE yeni END "
                                    "WHERE teblig_id=?", [(int(deger), t, int(deger), i) for i in idler])

    def pdf_kaydet(self, teblig_id: str, yollar: list[str]) -> None:
        """İlk yol asıl belge, sonrakiler ekler."""
        with self.kilit, self.db:
            self.db.execute("UPDATE tebligat SET pdf_yolu=?, dosyalar=? WHERE teblig_id=?",
                            (yollar[0], json.dumps(yollar, ensure_ascii=False), teblig_id))

    # ---- ayar -----------------------------------------------------------
    def ayar(self, anahtar: str) -> str | None:
        r = self.db.execute("SELECT deger FROM ayar WHERE anahtar=?", (anahtar,)).fetchone()
        return r[0] if r else None

    def ayar_yaz(self, anahtar: str, deger: str) -> None:
        with self.kilit, self.db:
            self.db.execute("INSERT INTO ayar VALUES(?,?) ON CONFLICT(anahtar) DO UPDATE SET deger=excluded.deger",
                            (anahtar, deger))

    # ---- tarama ---------------------------------------------------------
    def tarama_baslat(self) -> int:
        with self.kilit, self.db:
            return self.db.execute("INSERT INTO tarama(baslangic,durum) VALUES(?, 'calisiyor')",
                                   (simdi(),)).lastrowid

    def tarama_bitir(self, tid: int, durum: str, ozet: str) -> None:
        with self.kilit, self.db:
            self.db.execute("UPDATE tarama SET bitis=?, durum=?, ozet=? WHERE id=?", (simdi(), durum, ozet, tid))

    def son_tarama(self) -> dict | None:
        r = self.db.execute("SELECT * FROM tarama ORDER BY id DESC LIMIT 1").fetchone()
        return dict(r) if r else None
