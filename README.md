# masak_sib — MASAK ŞİB Üretim Eklentisi (SAS Viya Visual Investigator)

Bankaların AML/uyum ekipleri için MASAK Şüpheli İşlem Bildirimi (ŞİB) üreten
Python eklentisi. SAS Viya Visual Investigator (VVI) katmanından canlı case
verisini alır, MASAK formatında **XML** (MASAK.Online'a bildirim için) ve
insan-okunur **PDF** (arşiv/inceleme için) üretir.

Referans mevzuat: MSK-RHB-ŞİB-001-2 (Sürüm 2.0, 08.05.2024) ve
MSK-FRM-ŞİB-001-2 (Bankalar için Şüpheli İşlem Bildirim Formu).

## Çalışma akışı

```
1. VVI case verisi çekilir      (vvi_client.VVIClient · REST API)
2. SibRaporu modeline eşlenir   (map_case_to_rapor · form A–H)
3. İş kuralları doğrulanır      (100+ karakter, TCKN, kategori 1–3…)
4. XML + PDF üretilir           (to_xml_bytes · build_pdf)
5. XML → MASAK.Online, PDF → arşiv
```

İki giriş noktası:
- `generate_sib_from_vvi(...)` — 1. adımdan başlar (VVI REST'ten canlı)
- `generate_sib_from_rapor(rapor, ...)` — elde hazır veriyle 3. adımdan başlar

## Paket içeriği

| Dosya | İçerik |
|---|---|
| `masak_sib/reference_tables.py` | MASAK kod tabloları (HT/SK/IG/KK + enum'lar) |
| `masak_sib/typologies.py` | 173 şüpheli işlem tipi (Tablo 12, T-001-x.x) |
| `masak_sib/models.py` | Form yapısına (A–H) göre tip-güvenli veri modeli |
| `masak_sib/xml_builder.py` | SibRaporu → MASAK XML (+ XSD doğrulama kancası) |
| `masak_sib/pdf_builder.py` | SibRaporu → insan-okunur PDF (form düzeni) |
| `masak_sib/vvi_client.py` | VVI REST istemcisi + ham JSON → model eşleyici |

## Dokümanlar

| Dosya | Kime |
|---|---|
| `VVI_DATA_MODEL_SPEC.md` | VVI ekibi — kurulacak nesneler ve alanlar |
| `KOD_DEGER_ESLEME.md` | VVI ekibi — kod alanlarının JSON değerleri |
| `ornek_vvi_input.py` | Geliştirici — çalışan tam girdi örneği |

## Hızlı başlangıç

```bash
pip install pydantic lxml reportlab requests
```

```python
from masak_sib import generate_sib_from_vvi

xml_bytes, pdf_path = generate_sib_from_vvi(
    vvi_base_url="https://viya.banka.local",
    client_id="...", client_secret="...",
    case_id="CASE-2026-00123",
    banka_unvani="Örnek Bankası A.Ş.", eft_kodu="0099",
    pdf_out="/tmp/sib.pdf",
)
```

VVI olmadan denemek için `ornek_vvi_input.py` dosyasını çalıştırın — örnek
ham JSON ile uçtan uca XML + PDF üretir.

## Tamamlanması gereken iki nokta (kuruluma özel)

1. **MASAK XSD** — `xml_builder.py` başındaki namespace ve element adları
   makul birer varsayımdır. MASAK.Online'dan gerçek XSD alınınca oradan
   güncellenir; `validate_xsd`'ye XSD yolu verilince doğrulama devreye girer.

2. **VVI alan eşlemesi** — `vvi_client.py` içindeki alan adları
   `VVI_DATA_MODEL_SPEC.md`'deki önerilere göredir. VVI data model'i farklı
   adlandırılırsa yalnızca eşleyici fonksiyonlar güncellenir; model, XML, PDF
   ve doğrulama değişmez.
