"""
MASAK ŞİB veri modelleri — MSK-FRM-ŞİB-001-2 form yapısına (A–H bölümleri) göre.

Katman VVI'dan ve XML şemasından BAĞIMSIZDIR. Alanlar resmi form ve
MSK-RHB-ŞİB-001-2 rehberindeki açıklamalarla birebir eşleşir.

Form bölümleri:
  A  Formu Düzenleyen Banka Bilgileri   -> Yukumlu
  B  Bildirime İlişkin Bilgiler          -> BildirimBilgisi
  C  Gerçek Kişi Bilgileri               -> GercekKisi (0..n)
  D  Tüzel/Diğer Kişi Bilgileri          -> TuzelKisi (0..n)
  E  Şüpheli İşlem Bilgileri             -> SupheliIslem (0..n)
  F  Hesap Bilgileri                     -> Hesap (0..n)
  G  Şüphe Kategorisi                    -> 1..3 SupheKategorisi
  H  Açıklama                            -> aciklama (100–50000 karakter)
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field, field_validator, model_validator

from .reference_tables import (
    BildirimAciliyeti, BildirimKategorisi, Cinsiyet, GercekKisiBaglanti,
    HesapTuru, IslemCesidi, IslemDurumu, IslemKanali, IslemTuru,
    KimlikBelgesiTuru, KurulusNevi, SupheKategorisi, TerorOrgutuTuru,
    TespitBirimi, TuzelKisiBaglanti, YasalKisitlamaNedeni, YeniVeyaEk,
)

ACIKLAMA_MIN = 100
ACIKLAMA_MAX = 50_000


# --- A: Formu Düzenleyen Banka -----------------------------------------------
class Yukumlu(BaseModel):
    banka_unvani: str                     # kodlama yapılmadan açık
    eft_kodu: str


# --- B: Bildirime İlişkin Bilgiler -------------------------------------------
class BildirimBilgisi(BaseModel):
    yukumlu_referans_no: str              # tekrarlanmayan yerel referans (VVI case id)
    yeni_veya_ek: YeniVeyaEk = YeniVeyaEk.YENI
    onceki_referans_no: Optional[str] = None   # ek ise ilk bildirimin referansı
    bildirim_kategorisi: BildirimKategorisi
    teror_orgutu_turu: Optional[TerorOrgutuTuru] = None
    aciliyet: BildirimAciliyeti = BildirimAciliyeti.NORMAL

    @model_validator(mode="after")
    def _kurallar(self):
        if self.yeni_veya_ek == YeniVeyaEk.EK and not self.onceki_referans_no:
            raise ValueError("Ek bildirimde önceki referans no zorunludur.")
        if (self.bildirim_kategorisi == BildirimKategorisi.TERORIZM_FINANSMANI
                and self.teror_orgutu_turu is None):
            raise ValueError(
                "Terörizmin finansmanı seçilince terör örgütü türü zorunludur.")
        return self


# --- Ortak yapılar -----------------------------------------------------------
class KimlikBelgesi(BaseModel):
    tur: KimlikBelgesiTuru
    belge_no: str
    gecerlilik_tarihi: Optional[date] = None
    diger_aciklama: Optional[str] = None


# --- C: Gerçek Kişi ----------------------------------------------------------
class GercekKisi(BaseModel):
    baglanti: GercekKisiBaglanti
    baglanti_aciklama: Optional[str] = None   # "Dolaylı Olarak İlgili" ise mahiyeti
    kimlik_sahte_mi: bool = False
    magdur_mu: bool = False

    ad: Optional[str] = None
    soyad: Optional[str] = None
    cinsiyet: Cinsiyet = Cinsiyet.BILINMIYOR

    tckn: Optional[str] = None
    vergi_kimlik_no: Optional[str] = None
    yabanci_kimlik_no: Optional[str] = None   # veya pasaport no
    kimlik_belgeleri: list[KimlikBelgesi] = Field(default_factory=list)

    uyruk: str = "Türkiye"
    anne_adi: Optional[str] = None
    baba_adi: Optional[str] = None
    adres: Optional[str] = None
    dogum_tarihi: Optional[date] = None
    dogum_yeri: Optional[str] = None
    telefon: Optional[str] = None
    eposta: Optional[str] = None
    is_meslek: Optional[str] = None
    ek_bilgi: Optional[str] = None

    musteri_no: Optional[str] = None          # bankadaki referans (form dışı, iç izlenebilirlik)

    @field_validator("tckn")
    @classmethod
    def _tckn_11_hane(cls, v):
        if v and (not v.isdigit() or len(v) != 11):
            raise ValueError("TCKN 11 haneli olmalıdır.")
        return v

    @field_validator("vergi_kimlik_no")
    @classmethod
    def _vkn_10_hane(cls, v):
        if v and (not v.isdigit() or len(v) != 10):
            raise ValueError("Vergi Kimlik No 10 haneli olmalıdır.")
        return v

    @property
    def gorunen_ad(self) -> str:
        return " ".join(filter(None, [self.ad, self.soyad])) or (
            self.tckn or self.yabanci_kimlik_no or "-")


# --- D: Tüzel / Diğer Kişi ---------------------------------------------------
class TuzelKisi(BaseModel):
    baglanti: TuzelKisiBaglanti
    baglanti_aciklama: Optional[str] = None
    belge_sahte_mi: bool = False
    magdur_mu: bool = False

    kurulus_nevi: KurulusNevi
    unvan: str                                # nev'ini de içerecek açık unvan
    isletme_adi: Optional[str] = None
    vergi_kimlik_no: Optional[str] = None
    sicil_no: Optional[str] = None            # MERSİS varsa MERSİS
    kuruldugu_ulke: Optional[str] = None
    kurulus_tarihi: Optional[date] = None
    kuruldugu_yer: Optional[str] = None       # il/ilçe
    adres: Optional[str] = None
    faaliyet_konusu: Optional[str] = None     # NACE vb. kod + açıklama
    telefon: Optional[str] = None
    faks: Optional[str] = None
    eposta: Optional[str] = None
    web_sitesi: Optional[str] = None
    ek_bilgi: Optional[str] = None

    @field_validator("vergi_kimlik_no")
    @classmethod
    def _vkn_10_hane(cls, v):
        if v and (not v.isdigit() or len(v) != 10):
            raise ValueError("Vergi Kimlik No 10 haneli olmalıdır.")
        return v


# --- E: Şüpheli İşlem --------------------------------------------------------
class SupheliIslem(BaseModel):
    durum: IslemDurumu
    cesit: IslemCesidi
    baslangic_tarihi: date
    bitis_tarihi: Optional[date] = None       # çoklu işlemde zorunlu
    hesaba_bagli_mi: bool = True
    para_birimi: str = "TRY"
    tutar: Decimal
    tutar_tp: Decimal                         # TCMB gişe alış kuru ile TL karşılığı
    islem_turleri: list[IslemTuru] = Field(min_length=1)  # çokluda virgüllü liste
    islem_kanallari: list[IslemKanali] = Field(default_factory=list)
    ip: Optional[str] = None                  # internet/mobil/API için
    port: Optional[str] = None
    islem_yeri: Optional[str] = None          # ülke/il/ilçe — yabancıda ülke şart
    islem_aciklamasi: Optional[str] = None
    tespit_birimi: Optional[TespitBirimi] = None

    @field_validator("tutar", "tutar_tp")
    @classmethod
    def _pozitif(cls, v):
        if v < 0:
            raise ValueError("Tutar negatif olamaz.")
        return v

    @model_validator(mode="after")
    def _kurallar(self):
        if self.durum == IslemDurumu.TESEBBUS and self.cesit != IslemCesidi.TEK:
            raise ValueError("Teşebbüs aşamasındaki işlem her zaman TEK olmalı.")
        if self.cesit == IslemCesidi.COKLU and not self.bitis_tarihi:
            raise ValueError("Çoklu işlemde başlangıç ve bitiş tarihi zorunlu.")
        return self


# --- F: Hesap ----------------------------------------------------------------
class HesapSahibi(BaseModel):
    tckn: Optional[str] = None
    yabanci_kimlik_pasaport: Optional[str] = None
    vergi_no: Optional[str] = None
    ad_soyad_unvan: Optional[str] = None
    magdur: bool = False


class Hesap(BaseModel):
    hesap_turu: HesapTuru
    sahis_firmasi_hesabi: bool = False
    bulundugu_ulke: str = "Türkiye"
    bulundugu_kurulus: Optional[str] = None
    bulundugu_sube: Optional[str] = None      # coğrafi konumla birlikte
    hesap_no: Optional[str] = None            # şube kodu olmadan
    iban: Optional[str] = None
    acilis_tarihi: Optional[date] = None
    kapanis_tarihi: Optional[date] = None
    son_islem_tarihi: Optional[date] = None
    bakiye: Optional[Decimal] = None
    bakiye_tp: Optional[Decimal] = None
    para_birimi: str = "TRY"
    yasal_kisitlama_var: bool = False
    yasal_kisitlama_nedenleri: list[YasalKisitlamaNedeni] = Field(default_factory=list)
    yasal_kisitlama_diger: Optional[str] = None
    hesap_sahipleri: list[HesapSahibi] = Field(default_factory=list)


# --- Bütün ŞİB ---------------------------------------------------------------
class SibRaporu(BaseModel):
    yukumlu: Yukumlu                          # A
    bildirim: BildirimBilgisi                 # B
    gercek_kisiler: list[GercekKisi] = Field(default_factory=list)   # C
    tuzel_kisiler: list[TuzelKisi] = Field(default_factory=list)     # D
    supheli_islemler: list[SupheliIslem] = Field(default_factory=list)  # E
    hesaplar: list[Hesap] = Field(default_factory=list)             # F
    suphe_kategorileri: list[SupheKategorisi] = Field(min_length=1, max_length=3)  # G
    aciklama: str                             # H — 100..50000 karakter

    # Şüpheli işlem tipi kodları (Tablo 12, T-001-x.x) — form dışı, analist
    # senaryo etiketlemesi. Açıklama (H) alanında referans olarak kullanılır.
    supheli_islem_tipleri: list[str] = Field(default_factory=list)

    # İç izlenebilirlik (form dışı)
    bildirim_tarihi: date = Field(default_factory=date.today)
    vvi_case_url: Optional[str] = None

    @field_validator("supheli_islem_tipleri")
    @classmethod
    def _tip_kodlari_gecerli(cls, v):
        from .typologies import tum_tipler
        gecerli = tum_tipler()
        hatali = [k for k in v if k not in gecerli]
        if hatali:
            raise ValueError(f"Geçersiz şüpheli işlem tipi kodu: {hatali}")
        return v

    @field_validator("aciklama")
    @classmethod
    def _aciklama_uzunluk(cls, v):
        n = len(v.strip())
        if n < ACIKLAMA_MIN:
            raise ValueError(f"Açıklama en az {ACIKLAMA_MIN} karakter olmalı (şu an {n}).")
        if n > ACIKLAMA_MAX:
            raise ValueError(f"Açıklama en fazla {ACIKLAMA_MAX} karakter olabilir.")
        return v

    @model_validator(mode="after")
    def _kurallar(self):
        # En az bir gerçek veya tüzel kişi olmalı
        if not self.gercek_kisiler and not self.tuzel_kisiler:
            raise ValueError("En az bir gerçek veya tüzel kişi bildirilmeli.")
        return self

    @property
    def toplam_tutar_tp(self) -> Decimal:
        return sum((i.tutar_tp for i in self.supheli_islemler), Decimal("0"))

    def dogrula(self) -> list[str]:
        """Rehber tavsiyeleri seviyesinde (hard-fail olmayan) uyarılar."""
        u: list[str] = []
        for i in self.supheli_islemler:
            kanal_set = set(i.islem_kanallari)
            from .reference_tables import KANAL_IP_GEREKTIREN
            if kanal_set & KANAL_IP_GEREKTIREN and not i.ip:
                u.append("İnternet/mobil/API kanalı seçili ama IP girilmemiş.")
        return u
