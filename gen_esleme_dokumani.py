# -*- coding: utf-8 -*-
"""
Kod tablolarından değer eşleme dokümanını (Markdown) otomatik üretir.
Kaynak: masak_sib.reference_tables — böylece doküman kodla asla ayrışmaz.
Çıktı: kod_deger_esleme.md
"""

from masak_sib import reference_tables as rt

OUT = "KOD_DEGER_ESLEME.md"

# Açıklama sözlükleri (adı map'i olmayan enum'lar için insan-okunur karşılık)
KATEGORI = {
    "SUC_GELIRLERININ_AKLANMASI": "Suç gelirlerinin aklanması",
    "TERORIZMIN_FINANSMANI": "Terörizmin finansmanı",
    "KITLE_IMHA_SILAHLARININ_YAYILMASININ_FINANSMANI":
        "Kitle imha silahlarının yayılmasının finansmanı",
}
TEROR = {
    "BOLUCU_TEROR_ORGUTLERI": "Bölücü terör örgütleri",
    "DINI_ISTISMAR_EDEN_TEROR_ORGUTLERI": "Dini istismar eden terör örgütleri",
    "ASIRI_SOL_TEROR_ORGUTLERI": "Aşırı sol terör örgütleri",
}
ACILIYET = {
    "NORMAL": "Normal", "IVEDI": "İvedi", "COK_IVEDI": "Çok ivedi",
    "ISLEMIN_ERTELENMESI_TALEPLI": "İşlemin ertelenmesi talepli",
}
ROL_GERCEK = {
    "KENDISI_ADINA_ISLEM_YAPAN": "Kendisi adına işlem yapan",
    "BASKASI_ADINA_ISLEM_YAPAN": "Başkası adına işlem yapan",
    "ADINA_ISLEM_YAPILAN": "Adına işlem yapılan",
    "GERCEK_FAYDALANICI": "Gerçek faydalanıcı",
    "DOLAYLI_OLARAK_ILGILI": "Dolaylı olarak ilgili",
}
ROL_TUZEL = {
    "ADINA_ISLEM_YAPILAN": "Adına işlem yapılan",
    "DOLAYLI_OLARAK_ILGILI": "Dolaylı olarak ilgili",
}
ORGTIP = {
    "TICARET_SICILINE_KAYITLI_TUZEL_KISILER": "Ticaret siciline kayıtlı tüzel kişiler",
    "YURT_DISINDA_YERLESIK_TUZEL_KISILER": "Yurt dışında yerleşik tüzel kişiler",
    "TUZEL_KISILIGI_OLMAYAN_TESEKKULLER": "Tüzel kişiliği olmayan teşekküller",
    "YURT_DISINDA_KURULMUS_GUVEN_SOZLESMELERI": "Yurt dışında kurulmuş güven sözleşmeleri",
    "DERNEK": "Dernek", "VAKIF": "Vakıf", "SIYASI_PARTI": "Siyasi parti",
    "SENDIKA_FEDERASYON_KONFEDERASYON": "Sendika, federasyon, konfederasyon",
}
DURUM = {"GERCEKLESTIRILMIS": "Gerçekleştirilmiş",
         "TESEBBUS_ASAMASINDA": "Teşebbüs aşamasında"}
CESIT = {"TEK_ISLEM": "Tek işlem", "COKLU_ISLEM": "Çoklu işlem"}
CINSIYET = {"ERKEK": "Erkek", "KADIN": "Kadın", "BILINMIYOR": "Bilinmiyor"}
TESPIT = {"UYUM_BIRIMI": "Uyum birimi", "GENEL_MUDURLUK_BIRIMI": "Genel müdürlük birimi",
          "DENETIM_BIRIMI": "Denetim birimi", "SUBE": "Şube"}
KISIT = {
    "5271_SK_MD_128_ELKOYMA": "5271 SK md 128 / Elkoyma",
    "5549_SK_MD_19A_ISLEM_ERTELEMESI": "5549 SK md 19-A / İşlem ertelemesi",
    "6415_SK": "6415 SK", "7262_SK": "7262 SK", "2004_SK": "2004 SK",
    "6183_SK": "6183 SK", "DIGER": "Diğer",
}


def tablo(enum, adi_map):
    lines = ["| Kod / Değer (JSON) | Açıklama |", "|---|---|"]
    for e in enum:
        lines.append(f"| `{e.value}` | {adi_map.get(e.value, e.name)} |")
    return "\n".join(lines)


def tablo_referans(kod_map):
    lines = ["| Kod / Değer (JSON) | Açıklama |", "|---|---|"]
    for kod, ad in kod_map.items():
        lines.append(f"| `{kod}` | {ad} |")
    return "\n".join(lines)


doc = f"""# MASAK ŞİB — Kod / Değer Eşleme Tablosu

Bu doküman, VVI'dan JSON olarak gönderilecek **kod alanlarının** alabileceği
tam değerleri listeler. Kaynak: `masak_sib/reference_tables.py` (otomatik üretim,
kodla birebir).

> **Kritik kural:** JSON'da bu alanların değeri olarak **soldaki kod / değer**
> gönderilmelidir — Python enum ismi değil. VVI'da dropdown kurarken analiste
> sağdaki açıklamayı gösterin, ama saklanan/gönderilen değer soldaki string olsun.
> Örnek: tüzel kişi türü için JSON'a `YURT_DISINDA_YERLESIK_TUZEL_KISILER` yazılır,
> `YURTDISI_TUZEL` değil.

---

## Case alanları

### case.reportCategory — Bildirim Kategorisi (tek değer, zorunlu)

{tablo(rt.BildirimKategorisi, KATEGORI)}

### case.terrorOrgType — Terör Örgütü Türü (kategori terörizm ise zorunlu)

{tablo(rt.TerorOrgutuTuru, TEROR)}

### case.urgency — Bildirim Aciliyeti (zorunlu)

{tablo(rt.BildirimAciliyeti, ACILIYET)}

### case.suspicionCategories — Şüphe Kategorileri (1–3 adet, zorunlu)

{tablo(rt.SupheKategorisi, rt.SUPHE_KATEGORI_ADI)}

---

## Party (taraf) alanları

### party.partyType — Taraf Tipi (zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `individual` | Gerçek kişi (form bölüm C) |
| `organization` | Tüzel kişi (form bölüm D) |

### party.role — İşlem ile Bağlantı, GERÇEK kişi (zorunlu)

{tablo_referans(ROL_GERCEK)}

### party.role — İşlem ile Bağlantı, TÜZEL kişi (zorunlu)

{tablo_referans(ROL_TUZEL)}

### party.orgType — Kuruluş Nev'i (tüzel kişide zorunlu)

{tablo(rt.KurulusNevi, ORGTIP)}

### party.cinsiyet — Cinsiyet (opsiyonel, gerçek kişi)

{tablo_referans(CINSIYET)}

---

## Transaction (şüpheli işlem) alanları

### transaction.status — İşlem Durumu (zorunlu)

{tablo_referans(DURUM)}

### transaction.kind — İşlem Çeşidi (zorunlu)

{tablo_referans(CESIT)}

### transaction.types — İşlem Türü (kod listesi, zorunlu)

{tablo(rt.IslemTuru, {})}

### transaction.channels — İşlem Kanalı (kod listesi, opsiyonel)

{tablo(rt.IslemKanali, {})}

### transaction.tespitBirimi — Şüphenin Tespit Edildiği Birim (opsiyonel)

{tablo_referans(TESPIT)}

---

## Account (hesap) alanları

### account.accountType — Hesap Türü (zorunlu)

{tablo(rt.HesapTuru, rt.HESAP_TURU_ADI)}

### account.yasalKisitlamaNedeni — Yasal Kısıtlama Nedeni (opsiyonel, çoklu)

{tablo(rt.YasalKisitlamaNedeni, KISIT)}

---

## İşlem Türleri — grup bazlı okunuşu

İşlem türleri MASAK rehberi Tablo 9'daki gruplara göre:

- Hesaba para yatırma-çekme: `IG-1201`, `IG-1202`
- Yurt içi transfer: `IG-1310` (TL), `IG-1311` (döviz)
- Yurt dışı transfer: `IG-1410` (TL), `IG-1411` (döviz)
- Kredi: `IG-1501`–`IG-1503`
- Döviz/efektif: `IG-1601`, `IG-1602`
- Fatura vd. ödemeler: `IG-1701`–`IG-1711`
- Banka tahsilatları: `IG-1801`–`IG-1803`
- Yatırım: `IG-1901`–`IG-1907`
- POS: `IG-2001`, `IG-2101`
- Kıymetli evrak: `IG-2201`–`IG-2204`
- İptal/iade/düzeltme: `IG-2301`
- Diğer: `IG-9999`

---

*Bu doküman `gen_esleme_dokumani.py` ile otomatik üretilmiştir; kod tablolarında
değişiklik olursa yeniden çalıştırılarak güncellenir.*
"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(doc)

print("Yazildi:", OUT)
print("Toplam satir:", doc.count(chr(10)))
