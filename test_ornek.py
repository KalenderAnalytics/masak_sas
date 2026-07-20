# -*- coding: utf-8 -*-
"""Gerçek MASAK yapısıyla uçtan uca test (VVI'sız)."""
from datetime import date
from decimal import Decimal

from masak_sib import (
    SibRaporu, Yukumlu, BildirimBilgisi, GercekKisi, TuzelKisi, SupheliIslem,
    Hesap, HesapSahibi, generate_sib_from_rapor,
    BildirimKategorisi, BildirimAciliyeti, GercekKisiBaglanti,
    TuzelKisiBaglanti, KurulusNevi, IslemDurumu, IslemCesidi, IslemTuru,
    IslemKanali, HesapTuru, SupheKategorisi, TespitBirimi,
)

rapor = SibRaporu(
    yukumlu=Yukumlu(banka_unvani="Ornek Bankasi A.S.", eft_kodu="0099"),
    bildirim=BildirimBilgisi(
        yukumlu_referans_no="CASE-2026-00123",
        bildirim_kategorisi=BildirimKategorisi.AKLAMA,
        aciliyet=BildirimAciliyeti.IVEDI,
    ),
    gercek_kisiler=[
        GercekKisi(
            baglanti=GercekKisiBaglanti.KENDISI_ADINA,
            ad="Ahmet", soyad="Yilmaz", tckn="10000000146",
            uyruk="Turkiye", is_meslek="Serbest ticaret",
            musteri_no="M-778812"),
        GercekKisi(
            baglanti=GercekKisiBaglanti.DOLAYLI_ILGILI,
            baglanti_aciklama="Gonderen ile ortak hesap hareketi",
            ad="Mehmet", soyad="Demir", tckn="20000000012"),
    ],
    tuzel_kisiler=[
        TuzelKisi(
            baglanti=TuzelKisiBaglanti.ADINA_ISLEM_YAPILAN,
            kurulus_nevi=KurulusNevi.YURTDISI_TUZEL,
            unvan="Offshore Trading Ltd",
            kuruldugu_ulke="Baska Ulke"),
    ],
    supheli_islemler=[
        SupheliIslem(
            durum=IslemDurumu.GERCEKLESMIS, cesit=IslemCesidi.COKLU,
            baslangic_tarihi=date(2026, 7, 1), bitis_tarihi=date(2026, 7, 4),
            para_birimi="TRY", tutar=Decimal("148400.00"), tutar_tp=Decimal("148400.00"),
            islem_turleri=[IslemTuru.PARA_YATIRMA],
            islem_kanallari=[IslemKanali.SUBE, IslemKanali.ATM],
            islem_yeri="Turkiye/Istanbul/Kadikoy",
            tespit_birimi=TespitBirimi.UYUM),
        SupheliIslem(
            durum=IslemDurumu.GERCEKLESMIS, cesit=IslemCesidi.TEK,
            baslangic_tarihi=date(2026, 7, 5),
            para_birimi="EUR", tutar=Decimal("4000.00"), tutar_tp=Decimal("148000.00"),
            islem_turleri=[IslemTuru.YURTDISI_DOVIZ_TRANSFER],
            islem_kanallari=[IslemKanali.INTERNET], ip="203.0.113.9", port="443",
            islem_yeri="Turkiye/Istanbul/Kadikoy",
            islem_aciklamasi="Yurt disi transfer",
            tespit_birimi=TespitBirimi.UYUM),
    ],
    hesaplar=[
        Hesap(hesap_turu=HesapTuru.HT_01, bulundugu_kurulus="Ornek Bankasi A.S.",
              bulundugu_sube="Kadikoy / Istanbul", iban="TR110001000000000000000000",
              acilis_tarihi=date(2025, 3, 1), son_islem_tarihi=date(2026, 7, 5),
              bakiye=Decimal("250.00"), para_birimi="TRY",
              hesap_sahipleri=[HesapSahibi(tckn="10000000146", ad_soyad_unvan="Ahmet Yilmaz")]),
    ],
    suphe_kategorileri=[SupheKategorisi.SK_11, SupheKategorisi.SK_17],
    aciklama=(
        "Musteri 1-4 Temmuz 2026 arasinda cok sayida ve raporlama esiginin hemen "
        "altinda nakit yatirma islemi gerceklestirmis (structuring), 5 Temmuz'da "
        "toplanan tutar tek seferde yurt disina EUR olarak transfer edilmistir. "
        "Islem profili musterinin beyan ettigi gelir kaynagi ve mesleki faaliyeti "
        "ile uyumsuzdur. Ortak hesap hareketi gorulen Mehmet Demir dolayli ilgili "
        "olarak eklenmistir. Adina islem yapilan Offshore Trading Ltd yurt disinda "
        "yerlesik olup transferin ekonomik gerekcesi tespit edilememistir."),
    bildirim_tarihi=date(2026, 7, 16),
    vvi_case_url="https://viya.banka.local/SASVisualInvestigator/#/case/CASE-2026-00123",
)

print("Aciklama uzunlugu:", len(rapor.aciklama), "karakter")
print("Uyarilar:", rapor.dogrula() or "yok")
print("Toplam (TP):", rapor.toplam_tutar_tp)

xml_bytes, pdf_path = generate_sib_from_rapor(
    rapor, pdf_out="/mnt/user-data/outputs/sib_CASE-2026-00123.pdf")
with open("/mnt/user-data/outputs/sib_CASE-2026-00123.xml", "wb") as f:
    f.write(xml_bytes)

print("\n--- XML (ilk 1400 karakter) ---")
print(xml_bytes.decode("utf-8")[:1400])
print("\nPDF:", pdf_path)

# --- Tipoloji etiketleme testi ---
print("\n=== Tipoloji testi ===")
rapor.supheli_islem_tipleri = ["T-001-3.14", "T-001-3.19", "T-001-3.28"]
xml2, pdf2 = generate_sib_from_rapor(
    rapor, pdf_out="/mnt/user-data/outputs/sib_CASE-2026-00123.pdf")
with open("/mnt/user-data/outputs/sib_CASE-2026-00123.xml", "wb") as f:
    f.write(xml2)
import xml.dom.minidom
if b"SupheliIslemTipleri" in xml2:
    print("XML'de tipoloji bloku mevcut: EVET")
    # ilgili blogu goster
    txt = xml2.decode("utf-8")
    start = txt.find("<sib:SupheliIslemTipleri>")
    end = txt.find("</sib:SupheliIslemTipleri>") + len("</sib:SupheliIslemTipleri>")
    print(txt[start:end])
