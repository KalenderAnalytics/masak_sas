"""
masak_sib — SAS Viya Visual Investigator için MASAK ŞİB üretim eklentisi.

Referans mevzuat: MSK-RHB-ŞİB-001-2 (Sürüm 2.0, 08.05.2024) ve
MSK-FRM-ŞİB-001-2 (Bankalar için Şüpheli İşlem Bildirim Formu).
"""

from . import reference_tables
from . import typologies
from .models import (
    BildirimBilgisi, GercekKisi, Hesap, HesapSahibi, KimlikBelgesi, SibRaporu,
    SupheliIslem, TuzelKisi, Yukumlu,
)
from .reference_tables import (
    BildirimAciliyeti, BildirimKategorisi, Cinsiyet, GercekKisiBaglanti,
    HesapTuru, IslemCesidi, IslemDurumu, IslemKanali, IslemTuru,
    KimlikBelgesiTuru, KurulusNevi, SupheKategorisi, TerorOrgutuTuru,
    TespitBirimi, TuzelKisiBaglanti, YasalKisitlamaNedeni, YeniVeyaEk,
)
from .xml_builder import to_xml_bytes, validate_xsd, build_xml
from .pdf_builder import build_pdf
from .vvi_client import VVIClient, map_case_to_rapor

__all__ = [
    "reference_tables", "typologies", "SibRaporu", "Yukumlu", "BildirimBilgisi",
    "GercekKisi", "TuzelKisi", "SupheliIslem", "Hesap", "HesapSahibi",
    "KimlikBelgesi", "to_xml_bytes", "validate_xsd", "build_xml",
    "build_pdf", "VVIClient", "map_case_to_rapor",
    "generate_sib_from_rapor", "generate_sib_from_vvi",
    "BildirimAciliyeti", "BildirimKategorisi", "Cinsiyet",
    "GercekKisiBaglanti", "HesapTuru", "IslemCesidi", "IslemDurumu",
    "IslemKanali", "IslemTuru", "KimlikBelgesiTuru", "KurulusNevi",
    "SupheKategorisi", "TerorOrgutuTuru", "TespitBirimi", "TuzelKisiBaglanti",
    "YasalKisitlamaNedeni", "YeniVeyaEk",
]


def generate_sib_from_rapor(rapor: SibRaporu, pdf_out: str | None = None,
                            xsd_path: str | None = None):
    xml_bytes = to_xml_bytes(rapor)
    hatalar = validate_xsd(xml_bytes, xsd_path)
    if hatalar:
        raise ValueError("XSD dogrulama hatasi: " + "; ".join(hatalar))
    pdf_path = build_pdf(rapor, pdf_out) if pdf_out else None
    return xml_bytes, pdf_path


def generate_sib_from_vvi(
    vvi_base_url: str, client_id: str, client_secret: str, case_id: str,
    banka_unvani: str, eft_kodu: str,
    pdf_out: str | None = None, xsd_path: str | None = None,
    username: str | None = None, password: str | None = None,
    verify_ssl: bool = True,
):
    client = VVIClient(vvi_base_url, client_id, client_secret,
                       username, password, verify_ssl)
    raw = client.fetch_case_raw(case_id)
    rapor = map_case_to_rapor(raw, banka_unvani, eft_kodu, vvi_base_url)
    return generate_sib_from_rapor(rapor, pdf_out, xsd_path)
