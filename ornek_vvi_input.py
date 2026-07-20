# -*- coding: utf-8 -*-
"""
VVI'dan gelmesi beklenen ham JSON girdisinin tam örneği.

fetch_case_raw() bu yapıyı döndürür; map_case_to_rapor() bunu alır.
Yani Python modülünün girdisi tam olarak budur:
  {"case": {...}, "parties": [...], "transactions": [...], "accounts": [...]}

Koleksiyonlar iki biçimde gelebilir:
  - düz liste:            "parties": [ {...}, {...} ]
  - sarmalı (VVI tipik):  "parties": {"items": [ {...}, {...} ]}
Eşleyici ikisini de kabul eder (_items yardımcı fonksiyonu).
"""

from decimal import Decimal
import json

from masak_sib import map_case_to_rapor, generate_sib_from_rapor

# --- VVI REST API'den gelen ham JSON (örnek) --------------------------------
vvi_raw = {
    "case": {
        "id": "CASE-2026-00123",
        "reportCategory": "SUC_GELIRLERININ_AKLANMASI",
        "urgency": "IVEDI",
        # "terrorOrgType": "BOLUCU",        # sadece terörizm kategorisinde
        # "previousRef": "CASE-2026-00090", # sadece EK bildirimde
        "suspicionCategories": ["SK-11", "SK-17"],
        "narrative": (
            "Musteri 1-4 Temmuz 2026 arasinda cok sayida ve raporlama esiginin "
            "hemen altinda nakit yatirma islemi gerceklestirmis (structuring), "
            "5 Temmuz'da toplanan tutar tek seferde yurt disina EUR olarak "
            "transfer edilmistir. Islem profili musterinin beyan ettigi gelir "
            "kaynagi ve mesleki faaliyeti ile uyumsuzdur."
        ),
    },
    "parties": {
        "items": [
            {
                "partyType": "individual",
                "role": "KENDISI_ADINA_ISLEM_YAPAN",
                "firstName": "Ahmet",
                "lastName": "Yilmaz",
                "nationalId": "10000000146",
                "nationality": "Turkiye",
                "address": "Kadikoy / Istanbul",
                "birthDate": "1985-04-12",
                "phone": "+90 5xx xxx xx xx",
                "occupation": "Serbest ticaret",
                "customerId": "M-778812",
                "isVictim": False,
                "fakeIdentity": False,
            },
            {
                "partyType": "individual",
                "role": "DOLAYLI_OLARAK_ILGILI",
                "firstName": "Mehmet",
                "lastName": "Demir",
                "nationalId": "20000000012",
            },
            {
                "partyType": "organization",
                "role": "ADINA_ISLEM_YAPILAN",
                "orgType": "YURT_DISINDA_YERLESIK_TUZEL_KISILER",
                "legalName": "Offshore Trading Ltd",
                "country": "Baska Ulke",
                "businessLine": "Genel ticaret",
            },
        ]
    },
    "transactions": {
        "items": [
            {
                "status": "GERCEKLESTIRILMIS",
                "kind": "COKLU_ISLEM",
                "startDate": "2026-07-01",
                "endDate": "2026-07-04",
                "currency": "TRY",
                "amount": "148400.00",
                "amountTRY": "148400.00",
                "types": ["IG-1201"],           # para yatirma
                "channels": ["KK-01", "KK-02"],  # sube, ATM
                "location": "Turkiye/Istanbul/Kadikoy",
            },
            {
                "status": "GERCEKLESTIRILMIS",
                "kind": "TEK_ISLEM",
                "startDate": "2026-07-05",
                "currency": "EUR",
                "amount": "4000.00",
                "amountTRY": "148000.00",
                "types": ["IG-1411"],           # yurt disi doviz transfer
                "channels": ["KK-03"],           # internet
                "ip": "203.0.113.9",
                "port": "443",
                "location": "Turkiye/Istanbul/Kadikoy",
                "description": "Yurt disi transfer",
            },
        ]
    },
    "accounts": {
        "items": [
            {
                "accountType": "HT-01",          # vadesiz mevduat
                "institution": "Ornek Bankasi A.S.",
                "branch": "Kadikoy / Istanbul",
                "iban": "TR110001000000000000000000",
                "openDate": "2025-03-01",
                "lastTxnDate": "2026-07-05",
                "balance": "250.00",
                "currency": "TRY",
                "owners": [
                    {"nationalId": "10000000146", "name": "Ahmet Yilmaz"},
                ],
            }
        ]
    },
}

# --- Modulun kullanimi -------------------------------------------------------
# 1) Ham JSON -> SibRaporu modeli (yukumlu bilgisi cagri aninda verilir)
rapor = map_case_to_rapor(
    vvi_raw,
    banka_unvani="Ornek Bankasi A.S.",
    eft_kodu="0099",
    vvi_base_url="https://viya.banka.local",
)

# 2) SibRaporu -> XML (+ opsiyonel PDF)
xml_bytes, pdf_path = generate_sib_from_rapor(
    rapor, pdf_out="/mnt/user-data/outputs/ornek_input_ciktisi.pdf")

print("Referans:", rapor.bildirim.yukumlu_referans_no)
print("Gercek kisi sayisi:", len(rapor.gercek_kisiler))
print("Tuzel kisi sayisi:", len(rapor.tuzel_kisiler))
print("Islem sayisi:", len(rapor.supheli_islemler))
print("Toplam (TP):", rapor.toplam_tutar_tp)
print("Aciklama uzunlugu:", len(rapor.aciklama))
print("\nXML ilk 500 karakter:\n", xml_bytes.decode("utf-8")[:500])
