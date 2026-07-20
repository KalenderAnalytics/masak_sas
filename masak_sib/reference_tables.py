"""
MASAK ŞİB Referans Değer Tabloları — MSK-RHB-ŞİB-001-2 (Sürüm 2.0, 08.05.2024).

Kodlar resmi rehberden birebir alınmıştır:
  Tablo 7  Hesap Türleri (HT-xx)
  Tablo 8  Şüphe Kategorileri (SK-xx)
  Tablo 9  İşlem Türleri (IG-xxxx)
  Tablo 10 İşlem Kanalları (KK-xx)
"""

from __future__ import annotations

from enum import Enum


class BildirimKategorisi(str, Enum):
    """B bölümü — yalnızca biri seçilir."""
    AKLAMA = "SUC_GELIRLERININ_AKLANMASI"
    TERORIZM_FINANSMANI = "TERORIZMIN_FINANSMANI"
    KITLE_IMHA = "KITLE_IMHA_SILAHLARININ_YAYILMASININ_FINANSMANI"


class TerorOrgutuTuru(str, Enum):
    """Terörizmin finansmanı seçilirse alt tür zorunlu."""
    BOLUCU = "BOLUCU_TEROR_ORGUTLERI"
    DINI_ISTISMAR = "DINI_ISTISMAR_EDEN_TEROR_ORGUTLERI"
    ASIRI_SOL = "ASIRI_SOL_TEROR_ORGUTLERI"


class BildirimAciliyeti(str, Enum):
    NORMAL = "NORMAL"
    IVEDI = "IVEDI"
    COK_IVEDI = "COK_IVEDI"
    ERTELEME_TALEPLI = "ISLEMIN_ERTELENMESI_TALEPLI"


class YeniVeyaEk(str, Enum):
    YENI = "YENI"
    EK = "EK"


class Cinsiyet(str, Enum):
    ERKEK = "ERKEK"
    KADIN = "KADIN"
    BILINMIYOR = "BILINMIYOR"


class GercekKisiBaglanti(str, Enum):
    """C bölümü — işlem ile olan bağlantısı."""
    KENDISI_ADINA = "KENDISI_ADINA_ISLEM_YAPAN"
    BASKASI_ADINA = "BASKASI_ADINA_ISLEM_YAPAN"
    ADINA_ISLEM_YAPILAN = "ADINA_ISLEM_YAPILAN"
    GERCEK_FAYDALANICI = "GERCEK_FAYDALANICI"
    DOLAYLI_ILGILI = "DOLAYLI_OLARAK_ILGILI"


class TuzelKisiBaglanti(str, Enum):
    """D bölümü."""
    ADINA_ISLEM_YAPILAN = "ADINA_ISLEM_YAPILAN"
    DOLAYLI_ILGILI = "DOLAYLI_OLARAK_ILGILI"


class KurulusNevi(str, Enum):
    TICARET_SICILI = "TICARET_SICILINE_KAYITLI_TUZEL_KISILER"
    YURTDISI_TUZEL = "YURT_DISINDA_YERLESIK_TUZEL_KISILER"
    TUZEL_KISILIGI_OLMAYAN = "TUZEL_KISILIGI_OLMAYAN_TESEKKULLER"
    GUVEN_SOZLESMESI = "YURT_DISINDA_KURULMUS_GUVEN_SOZLESMELERI"
    DERNEK = "DERNEK"
    VAKIF = "VAKIF"
    SIYASI_PARTI = "SIYASI_PARTI"
    SENDIKA = "SENDIKA_FEDERASYON_KONFEDERASYON"


class KimlikBelgesiTuru(str, Enum):
    NUFUS_CUZDANI = "NUFUS_CUZDANI"
    TC_KIMLIK_KARTI = "TC_KIMLIK_KARTI"
    SURUCU_BELGESI = "SURUCU_BELGESI"
    YENI_TIP_SURUCU = "YENI_TIP_SURUCU_BELGESI"
    PASAPORT = "PASAPORT"
    IKAMET_IZIN = "IKAMET_IZIN_BELGESI"
    DIGER = "DIGER"


class IslemDurumu(str, Enum):
    GERCEKLESMIS = "GERCEKLESTIRILMIS"
    TESEBBUS = "TESEBBUS_ASAMASINDA"


class IslemCesidi(str, Enum):
    TEK = "TEK_ISLEM"
    COKLU = "COKLU_ISLEM"


class TespitBirimi(str, Enum):
    UYUM = "UYUM_BIRIMI"
    GENEL_MUDURLUK = "GENEL_MUDURLUK_BIRIMI"
    DENETIM = "DENETIM_BIRIMI"
    SUBE = "SUBE"


# --- Tablo 7: Hesap Türleri --------------------------------------------------
class HesapTuru(str, Enum):
    HT_01 = "HT-01"  # Vadesiz Mevduat / Cari Hesap
    HT_02 = "HT-02"  # Vadeli Mevduat / Katılım Hesabı
    HT_03 = "HT-03"  # Yatırım Hesabı
    HT_04 = "HT-04"  # Kredi Hesabı
    HT_05 = "HT-05"  # Kredi Kartı Hesabı
    HT_06 = "HT-06"  # Çek/Senet Hesabı
    HT_07 = "HT-07"  # Kıymetli Maden Hesabı
    HT_08 = "HT-08"  # POS Hizmetleri için Açılan Hesaplar
    HT_09 = "HT-09"  # Ticari Hesap
    HT_99 = "HT-99"  # Diğer


HESAP_TURU_ADI = {
    "HT-01": "Vadesiz Mevduat / Cari Hesap",
    "HT-02": "Vadeli Mevduat / Katılım Hesabı",
    "HT-03": "Yatırım Hesabı",
    "HT-04": "Kredi Hesabı",
    "HT-05": "Kredi Kartı Hesabı",
    "HT-06": "Çek/Senet Hesabı",
    "HT-07": "Kıymetli Maden Hesabı",
    "HT-08": "POS Hizmetleri için Açılan Hesaplar",
    "HT-09": "Ticari Hesap",
    "HT-99": "Diğer",
}


# --- Tablo 9: İşlem Türleri --------------------------------------------------
class IslemTuru(str, Enum):
    PARA_YATIRMA = "IG-1201"
    PARA_CEKME = "IG-1202"
    YURTICI_TL_TRANSFER = "IG-1310"
    YURTICI_DOVIZ_TRANSFER = "IG-1311"
    YURTDISI_TL_TRANSFER = "IG-1410"
    YURTDISI_DOVIZ_TRANSFER = "IG-1411"
    NAKDI_KREDI = "IG-1501"
    GAYRINAKDI_KREDI = "IG-1502"
    DIGER_KREDI = "IG-1503"
    DOVIZ_ALIM_SATIM = "IG-1601"
    ARBITRAJ = "IG-1602"
    FATURA = "IG-1701"
    VERGI = "IG-1702"
    MAAS = "IG-1703"
    KIRA = "IG-1704"
    AIDAT = "IG-1705"
    SIGORTA = "IG-1706"
    BAHIS = "IG-1707"
    BAGIS = "IG-1708"
    BURS = "IG-1709"
    BES_ODEME = "IG-1710"
    DIGER_ODEME = "IG-1711"
    KOMISYON = "IG-1801"
    FAIZ_KAR_PAYI = "IG-1802"
    DIGER_ISLEM_UCRETI = "IG-1803"
    VADELI_FAIZ_TAHAKKUK = "IG-1901"
    YATIRIM_FONU = "IG-1902"
    MENKUL_KIYMET = "IG-1903"
    REPO = "IG-1904"
    TUREV = "IG-1905"
    ALTIN = "IG-1906"
    DIGER_KIYMETLI_MADEN = "IG-1907"
    POS_SATIS = "IG-2001"
    POS_ALIS = "IG-2101"
    CEK = "IG-2201"
    BONO = "IG-2202"
    POLICE = "IG-2203"
    DIGER_SENET = "IG-2204"
    IPTAL_IADE_DUZELTME = "IG-2301"
    DIGER = "IG-9999"


# --- Tablo 10: İşlem Kanalları -----------------------------------------------
class IslemKanali(str, Enum):
    SUBE = "KK-01"
    ATM = "KK-02"
    INTERNET = "KK-03"
    POS = "KK-04"
    TELEFON = "KK-05"
    SISTEM = "KK-06"
    MOBIL = "KK-07"
    API = "KK-08"
    DIGER = "KK-99"


# Kanal seçildiğinde IP/Port zorunlu/önerilen olanlar
KANAL_IP_GEREKTIREN = {IslemKanali.INTERNET, IslemKanali.MOBIL, IslemKanali.API}


# --- Tablo 8: Şüphe Kategorileri (38 adet) -----------------------------------
class SupheKategorisi(str, Enum):
    SK_01 = "SK-01"  # Tefecilik
    SK_02 = "SK-02"  # POS tefeciliği
    SK_03 = "SK-03"  # Fuhuşa teşvik/aracılık
    SK_04 = "SK-04"  # Göçmen kaçakçılığı / insan ticareti
    SK_05 = "SK-05"  # Uyuşturucu madde ticareti
    SK_06 = "SK-06"  # Silah ve mühimmat kaçakçılığı
    SK_07 = "SK-07"  # Tarihi eser kaçakçılığı
    SK_08 = "SK-08"  # Gümrük kaçakçılığı / hayali ihracat
    SK_09 = "SK-09"  # Kıymetli maden ve taş kaçakçılığı
    SK_10 = "SK-10"  # Bilişim suçları
    SK_11 = "SK-11"  # Vergi kaçakçılığı
    SK_12 = "SK-12"  # Sermaye piyasası suçları
    SK_13 = "SK-13"  # Yolsuzluk / kamu görevlisi suçları
    SK_14 = "SK-14"  # Resmî/özel evrakta sahtecilik
    SK_15 = "SK-15"  # Para/kıymetli evrak dolandırıcılığı
    SK_16 = "SK-16"  # Sigorta dolandırıcılığı
    SK_17 = "SK-17"  # Dolandırıcılık
    SK_18 = "SK-18"  # Organ ve doku ticareti
    SK_19 = "SK-19"  # Tehdit/şantaj/cebir/adam kaçırma
    SK_20 = "SK-20"  # Mal varlığına karşı suçlar
    SK_21 = "SK-21"  # Hileli iflas
    SK_22 = "SK-22"  # Yasa dışı bahis ve kumar
    SK_23 = "SK-23"  # Terörizmin finansmanı
    SK_24 = "SK-24"  # İhaleye fesat karıştırma
    SK_25 = "SK-25"  # Sosyal güvenlik mevzuatı aykırılıkları
    SK_26 = "SK-26"  # Bankacılık mevzuatı suçları
    SK_27 = "SK-27"  # Akaryakıt kaçakçılığı
    SK_28 = "SK-28"  # Yasa dışı fatura ödeme merkezi
    SK_29 = "SK-29"  # Lisanssız ödeme/e-para hizmeti
    SK_30 = "SK-30"  # Başkası hesabına işlem beyan edilmemesi
    SK_31 = "SK-31"  # Sigara/alkol/tütün kaçakçılığı
    SK_32 = "SK-32"  # Piramit satış / saadet zinciri
    SK_33 = "SK-33"  # STK suiistimali
    SK_34 = "SK-34"  # Yasadışı yardım/bağış toplama
    SK_35 = "SK-35"  # Mal varlığı dondurma kararı ihlali
    SK_36 = "SK-36"  # Kitle imha silahları finansmanı
    SK_37 = "SK-37"  # Yükümlülüklere aykırı hareket
    SK_38 = "SK-38"  # Müstehcenlik


SUPHE_KATEGORI_ADI = {
    "SK-01": "Tefecilik",
    "SK-02": "POS tefeciliği",
    "SK-03": "Fuhuşa teşvik veya aracılık etmek",
    "SK-04": "Göçmen kaçakçılığı / insan ticareti",
    "SK-05": "Uyuşturucu madde ticareti",
    "SK-06": "Silah ve mühimmat kaçakçılığı",
    "SK-07": "Tarihi eser kaçakçılığı (kültür varlığı ticareti)",
    "SK-08": "Gümrük kaçakçılığı / hayali ihracat",
    "SK-09": "Kıymetli maden ve taşların kaçakçılığı",
    "SK-10": "Bilişim suçları",
    "SK-11": "Vergi kaçakçılığı ve vergi kaçırma",
    "SK-12": "Sermaye piyasalarına ilişkin suçlar",
    "SK-13": "Yolsuzluk ve kamu görevlileriyle ilgili suçlar",
    "SK-14": "Resmî / özel evrakta sahtecilik",
    "SK-15": "Para ve kıymetli evrak dolandırıcılığı / sahteciliği",
    "SK-16": "Sigorta dolandırıcılığı / poliçe sahteciliği",
    "SK-17": "Dolandırıcılık",
    "SK-18": "Organ ve doku ticareti",
    "SK-19": "Tehdit / şantaj / cebir ve adam kaçırma",
    "SK-20": "Mal varlığına karşı suçlar (hırsızlık, yağma vs.)",
    "SK-21": "Hileli iflas",
    "SK-22": "Yasa dışı bahis ve kumar oynatma/oynanmasına aracılık",
    "SK-23": "Terörizmin finansmanı",
    "SK-24": "İhaleye fesat karıştırma",
    "SK-25": "Sosyal güvenlik mevzuatına aykırılıklar",
    "SK-26": "Bankacılık mevzuatına ilişkin suçlar",
    "SK-27": "Akaryakıt kaçakçılığı",
    "SK-28": "Yasa dışı fatura ödeme merkezi faaliyetleri",
    "SK-29": "Lisanssız ödeme ve elektronik para hizmetlerinde bulunma",
    "SK-30": "Başkası hesabına işlem yapıldığının beyan edilmemesi",
    "SK-31": "Sigara, alkol ve tütün mamulleri kaçakçılığı",
    "SK-32": "Piramit satış sistemleri (saadet zincirleri)",
    "SK-33": "Sivil toplum kuruluşlarının suiistimali",
    "SK-34": "Yasadışı yardım ve bağış toplama",
    "SK-35": "Mal varlığının dondurulması kararının ihlali",
    "SK-36": "Kitle imha silahlarının yayılmasının finansmanı",
    "SK-37": "Yükümlülüklere Aykırı Hareket Edilmesi",
    "SK-38": "Müstehcenlik",
}


class YasalKisitlamaNedeni(str, Enum):
    CMK_128_ELKOYMA = "5271_SK_MD_128_ELKOYMA"
    SK5549_19A = "5549_SK_MD_19A_ISLEM_ERTELEMESI"
    SK6415 = "6415_SK"
    SK7262 = "7262_SK"
    SK2004 = "2004_SK"
    SK6183 = "6183_SK"
    DIGER = "DIGER"
