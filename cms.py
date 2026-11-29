"""GİB'in e-imzalı (PKCS#7/CMS) belge paketinden içerik dosyasını çıkarır."""


def _tlv(b: bytes, i: int):
    tag = b[i]; i += 1
    ln = b[i]; i += 1
    if ln == 0x80:
        return tag, None, i
    if ln & 0x80:
        n = ln & 0x7F
        ln = int.from_bytes(b[i:i + n], "big"); i += n
    return tag, ln, i


def _coz(b: bytes, i: int, son: int):
    dugumler = []
    while i < son:
        if b[i] == 0 and i + 1 < son and b[i + 1] == 0:
            return dugumler, i + 2
        tag, ln, j = _tlv(b, i)
        if ln is None:
            alt, k = _coz(b, j, son)
            dugumler.append((tag, j, k - 2, alt)); i = k
        else:
            alt = _coz(b, j, j + ln)[0] if tag & 0x20 else None
            dugumler.append((tag, j, j + ln, alt)); i = j + ln
    return dugumler, i


def _oktet(b: bytes, d) -> bytes:
    return b[d[1]:d[2]] if d[3] is None else b"".join(_oktet(b, k) for k in d[3])


def icerik_cikar(veri: bytes) -> bytes:
    """İmzalı paket ise içeriği, zaten düz dosyaysa kendisini döner."""
    if veri[:4] == b"%PDF" or veri[:1] != b"\x30":
        return veri
    try:
        kok = _coz(veri, 0, len(veri))[0][0]          # ContentInfo
        imzali = kok[3][1][3][0]                       # [0] -> SignedData
        encap = [k for k in imzali[3] if k[0] == 0x30][0]
        return _oktet(veri, encap[3][1][3][0])          # eContent
    except Exception:
        return veri
