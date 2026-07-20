"""
SibRaporu -> MASAK ŞİB XML (lxml).

Form bölümlerine (A–H) göre yapılandırılmış XML üretir. Element adları
ve namespace resmi MASAK.Online XML şemasına göre AŞAĞIDAKI SABİTLERDEN
güncellenir. MASAK.Online'ın kabul ettiği asıl XSD kurum içi dağıtıldığından
(online.masak.gov.tr üzerinden erişilir), şema geldiğinde yalnızca bu
dosyanın başındaki NS ve _T eşlemesini değiştirmen yeterlidir; ağaç yapısı
form ile aynıdır.
"""

from __future__ import annotations

from decimal import Decimal
from enum import Enum

from lxml import etree

from .models import (
    GercekKisi, Hesap, HesapSahibi, KimlikBelgesi, SibRaporu, SupheliIslem,
    TuzelKisi,
)

# --- Şema sabitleri: resmi XSD geldiğinde güncelle ---------------------------
NAMESPACE = "http://www.masak.gov.tr/sib"
NS_PREFIX = "sib"
XSD_PATH: str | None = None
_QN = f"{{{NAMESPACE}}}"


def _el(parent, tag: str, text=None):
    e = etree.SubElement(parent, f"{_QN}{tag}")
    if text is not None:
        e.text = _fmt(text)
    return e


def _fmt(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, Decimal):
        return str(value.quantize(Decimal("0.01")))
    if isinstance(value, Enum):
        return str(value.value)
    if hasattr(value, "strftime"):
        return value.strftime("%Y-%m-%d")
    return str(value)


def _opt(parent, tag: str, value):
    if value not in (None, "", []):
        _el(parent, tag, value)


def _kimlik_belgesi(parent, kb: KimlikBelgesi):
    e = _el(parent, "KimlikBelgesi")
    _el(e, "Turu", kb.tur)
    _el(e, "BelgeNo", kb.belge_no)
    _opt(e, "GecerlilikTarihi", kb.gecerlilik_tarihi)
    _opt(e, "DigerAciklama", kb.diger_aciklama)


def _gercek_kisi(parent, k: GercekKisi):
    e = _el(parent, "GercekKisi")
    _el(e, "Baglanti", k.baglanti)
    _opt(e, "BaglantiAciklama", k.baglanti_aciklama)
    _el(e, "KimlikSahteMi", k.kimlik_sahte_mi)
    _el(e, "MagdurMu", k.magdur_mu)
    _opt(e, "Ad", k.ad)
    _opt(e, "Soyad", k.soyad)
    _el(e, "Cinsiyet", k.cinsiyet)
    _opt(e, "TCKN", k.tckn)
    _opt(e, "VergiKimlikNo", k.vergi_kimlik_no)
    _opt(e, "YabanciKimlikNo", k.yabanci_kimlik_no)
    if k.kimlik_belgeleri:
        kb_root = _el(e, "KimlikBelgeleri")
        for kb in k.kimlik_belgeleri:
            _kimlik_belgesi(kb_root, kb)
    _el(e, "Uyruk", k.uyruk)
    _opt(e, "AnneAdi", k.anne_adi)
    _opt(e, "BabaAdi", k.baba_adi)
    _opt(e, "Adres", k.adres)
    _opt(e, "DogumTarihi", k.dogum_tarihi)
    _opt(e, "DogumYeri", k.dogum_yeri)
    _opt(e, "Telefon", k.telefon)
    _opt(e, "Eposta", k.eposta)
    _opt(e, "IsMeslek", k.is_meslek)
    _opt(e, "EkBilgi", k.ek_bilgi)


def _tuzel_kisi(parent, t: TuzelKisi):
    e = _el(parent, "TuzelKisi")
    _el(e, "Baglanti", t.baglanti)
    _opt(e, "BaglantiAciklama", t.baglanti_aciklama)
    _el(e, "BelgeSahteMi", t.belge_sahte_mi)
    _el(e, "MagdurMu", t.magdur_mu)
    _el(e, "KurulusNevi", t.kurulus_nevi)
    _el(e, "Unvan", t.unvan)
    _opt(e, "IsletmeAdi", t.isletme_adi)
    _opt(e, "VergiKimlikNo", t.vergi_kimlik_no)
    _opt(e, "SicilNo", t.sicil_no)
    _opt(e, "KurulduguUlke", t.kuruldugu_ulke)
    _opt(e, "KurulusTarihi", t.kurulus_tarihi)
    _opt(e, "KurulduguYer", t.kuruldugu_yer)
    _opt(e, "Adres", t.adres)
    _opt(e, "FaaliyetKonusu", t.faaliyet_konusu)
    _opt(e, "Telefon", t.telefon)
    _opt(e, "Faks", t.faks)
    _opt(e, "Eposta", t.eposta)
    _opt(e, "WebSitesi", t.web_sitesi)
    _opt(e, "EkBilgi", t.ek_bilgi)


def _supheli_islem(parent, i: SupheliIslem):
    e = _el(parent, "SupheliIslem")
    _el(e, "Durum", i.durum)
    _el(e, "Cesit", i.cesit)
    _el(e, "BaslangicTarihi", i.baslangic_tarihi)
    _opt(e, "BitisTarihi", i.bitis_tarihi)
    _el(e, "HesabaBagliMi", i.hesaba_bagli_mi)
    _el(e, "ParaBirimi", i.para_birimi)
    _el(e, "Tutar", i.tutar)
    _el(e, "TutarTP", i.tutar_tp)
    turler = _el(e, "IslemTurleri")
    for t in i.islem_turleri:
        _el(turler, "IslemTuru", t)
    if i.islem_kanallari:
        kanallar = _el(e, "IslemKanallari")
        for k in i.islem_kanallari:
            _el(kanallar, "IslemKanali", k)
    _opt(e, "IP", i.ip)
    _opt(e, "Port", i.port)
    _opt(e, "IslemYeri", i.islem_yeri)
    _opt(e, "IslemAciklamasi", i.islem_aciklamasi)
    _opt(e, "TespitBirimi", i.tespit_birimi)


def _hesap_sahibi(parent, hs: HesapSahibi):
    e = _el(parent, "HesapSahibi")
    _opt(e, "TCKN", hs.tckn)
    _opt(e, "YabanciKimlikPasaport", hs.yabanci_kimlik_pasaport)
    _opt(e, "VergiNo", hs.vergi_no)
    _opt(e, "AdSoyadUnvan", hs.ad_soyad_unvan)
    _el(e, "Magdur", hs.magdur)


def _hesap(parent, h: Hesap):
    e = _el(parent, "Hesap")
    _el(e, "HesapTuru", h.hesap_turu)
    _el(e, "SahisFirmasiHesabi", h.sahis_firmasi_hesabi)
    _el(e, "BulunduguUlke", h.bulundugu_ulke)
    _opt(e, "BulunduguKurulus", h.bulundugu_kurulus)
    _opt(e, "BulunduguSube", h.bulundugu_sube)
    _opt(e, "HesapNo", h.hesap_no)
    _opt(e, "IBAN", h.iban)
    _opt(e, "AcilisTarihi", h.acilis_tarihi)
    _opt(e, "KapanisTarihi", h.kapanis_tarihi)
    _opt(e, "SonIslemTarihi", h.son_islem_tarihi)
    _opt(e, "Bakiye", h.bakiye)
    _opt(e, "BakiyeTP", h.bakiye_tp)
    _el(e, "ParaBirimi", h.para_birimi)
    _el(e, "YasalKisitlamaVar", h.yasal_kisitlama_var)
    if h.yasal_kisitlama_nedenleri:
        nedenler = _el(e, "YasalKisitlamaNedenleri")
        for n in h.yasal_kisitlama_nedenleri:
            _el(nedenler, "Neden", n)
    _opt(e, "YasalKisitlamaDiger", h.yasal_kisitlama_diger)
    if h.hesap_sahipleri:
        sahipler = _el(e, "HesapSahipleri")
        for hs in h.hesap_sahipleri:
            _hesap_sahibi(sahipler, hs)


def build_xml(rapor: SibRaporu) -> etree._Element:
    root = etree.Element(f"{_QN}SupheliIslemBildirimi",
                         nsmap={NS_PREFIX: NAMESPACE})

    # A - Yükümlü
    a = _el(root, "Yukumlu")
    _el(a, "BankaUnvani", rapor.yukumlu.banka_unvani)
    _el(a, "EFTKodu", rapor.yukumlu.eft_kodu)

    # B - Bildirim
    b = _el(root, "Bildirim")
    _el(b, "YukumluReferansNo", rapor.bildirim.yukumlu_referans_no)
    _el(b, "YeniVeyaEk", rapor.bildirim.yeni_veya_ek)
    _opt(b, "OncekiReferansNo", rapor.bildirim.onceki_referans_no)
    _el(b, "BildirimKategorisi", rapor.bildirim.bildirim_kategorisi)
    _opt(b, "TerorOrgutuTuru", rapor.bildirim.teror_orgutu_turu)
    _el(b, "Aciliyet", rapor.bildirim.aciliyet)
    _el(b, "BildirimTarihi", rapor.bildirim_tarihi)

    # C - Gerçek kişiler
    if rapor.gercek_kisiler:
        c = _el(root, "GercekKisiler")
        for k in rapor.gercek_kisiler:
            _gercek_kisi(c, k)

    # D - Tüzel kişiler
    if rapor.tuzel_kisiler:
        d = _el(root, "TuzelKisiler")
        for t in rapor.tuzel_kisiler:
            _tuzel_kisi(d, t)

    # E - Şüpheli işlemler
    if rapor.supheli_islemler:
        e_ = _el(root, "SupheliIslemler")
        for i in rapor.supheli_islemler:
            _supheli_islem(e_, i)

    # F - Hesaplar
    if rapor.hesaplar:
        f = _el(root, "Hesaplar")
        for h in rapor.hesaplar:
            _hesap(f, h)

    # G - Şüphe kategorileri
    g = _el(root, "SupheKategorileri")
    for sk in rapor.suphe_kategorileri:
        _el(g, "SupheKategorisi", sk)

    # Şüpheli işlem tipleri (Tablo 12, T-001-x.x) — form dışı ek referans
    if rapor.supheli_islem_tipleri:
        tipler = _el(root, "SupheliIslemTipleri")
        for kod in rapor.supheli_islem_tipleri:
            _el(tipler, "Tip", kod)

    # H - Açıklama
    _el(root, "Aciklama", rapor.aciklama)

    return root


def to_xml_bytes(rapor: SibRaporu, pretty: bool = True) -> bytes:
    return etree.tostring(build_xml(rapor), xml_declaration=True,
                          encoding="UTF-8", pretty_print=pretty)


def validate_xsd(xml_bytes: bytes, xsd_path: str | None = None) -> list[str]:
    path = xsd_path or XSD_PATH
    if not path:
        return []
    schema = etree.XMLSchema(etree.parse(path))
    doc = etree.fromstring(xml_bytes)
    if schema.validate(doc):
        return []
    return [str(e) for e in schema.error_log]
