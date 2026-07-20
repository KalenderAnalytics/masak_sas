# VVI Data Model Spesifikasyonu — masak_sib Eklentisi

Bu doküman, `masak_sib` MASAK ŞİB üretim eklentisinin sorunsuz çalışması için
SAS Visual Investigator (VVI) tarafında oluşturulması gereken data model
nesnelerini ve alanlarını tanımlar. Referans: MSK-RHB-ŞİB-001-2 (Sürüm 2.0).

## Genel yapı

Dört nesne gerekir. Case merkezdedir; Party, Transaction ve Account ona
bağlı koleksiyonlardır (bire-çok).

```
Case (1)
 ├── Party        (0..n)   → gerçek/tüzel kişiler (form bölüm C ve D)
 ├── Transaction  (0..n)   → şüpheli işlemler       (form bölüm E)
 └── Account      (0..n)   → hesap bilgileri         (form bölüm F)
```

## Alan tablolarının okunması

- **VVI Alanı**: VVI data model'inde tanımlanacak alan adı (öneri). İstediğin
  adı verebilirsin; sadece eşleme fonksiyonundaki adla aynı olsun.
- **Tip**: Alanın veri tipi.
- **Zorunlu**: MASAK formunda ve/veya eklenti doğrulamasında zorunlu mu.
- **MASAK Karşılığı**: Formdaki bölüm ve alan.
- **Not**: Kod tablosu, format kuralı vb.

---

## 1. Case

Bildirimin başlığı. Form bölümleri A (kısmen), B, G ve H buradan doldurulur.

| VVI Alanı | Tip | Zorunlu | MASAK Karşılığı | Not |
|---|---|---|---|---|
| `id` | metin | Evet | B · Yükümlü Referans No | Tekrarlanmayan yerel referans. Bildirim bu numarayla takip edilir. |
| `reportCategory` | kod | Evet | B · Bildirim Kategorisi | Tek değer: `SUC_GELIRLERININ_AKLANMASI`, `TERORIZMIN_FINANSMANI`, `KITLE_IMHA_SILAHLARININ_YAYILMASININ_FINANSMANI` |
| `terrorOrgType` | kod | Koşullu | B · Terör Örgütü Türü | Kategori terörizm ise zorunlu: `BOLUCU`, `DINI_ISTISMAR`, `ASIRI_SOL` |
| `urgency` | kod | Evet | B · Aciliyet | `NORMAL`, `IVEDI`, `COK_IVEDI`, `ISLEMIN_ERTELENMESI_TALEPLI` |
| `previousRef` | metin | Koşullu | B · Önceki Referans No | Bildirim "Ek" ise zorunlu |
| `suspicionCategories` | kod listesi | Evet | G · Şüphe Kategorileri | 1–3 adet, `SK-01`…`SK-38` tablosundan |
| `narrative` | uzun metin | Evet | H · Açıklama | En az 100, en fazla 50.000 karakter |
| `typologies` | metin listesi | Hayır | (form dışı, analist etiketi) | `T-001-x.x` şüpheli işlem tipleri |

Not: Yükümlü bilgileri (A bölümü — banka unvanı, EFT kodu) case'de tutulmaz;
bunlar eklentiye çağrı sırasında sabit parametre olarak geçilir (her ŞİB'de
aynı banka olduğu için).

---

## 2. Party — Taraf (gerçek veya tüzel kişi)

Şüpheli işlemle ilgili kişiler. Tek nesne hem gerçek kişiyi (C) hem tüzel
kişiyi (D) taşır; `partyType` alanı ayrımı yapar.

| VVI Alanı | Tip | Zorunlu | MASAK Karşılığı | Not |
|---|---|---|---|---|
| `partyType` | kod | Evet | (ayrım alanı) | `individual` → C bölümü, `organization` → D bölümü |
| `role` | kod | Evet | C/D · İşlem ile Bağlantı | Gerçek kişi: `KENDISI_ADINA_ISLEM_YAPAN`, `BASKASI_ADINA_ISLEM_YAPAN`, `ADINA_ISLEM_YAPILAN`, `GERCEK_FAYDALANICI`, `DOLAYLI_OLARAK_ILGILI`. Tüzel: `ADINA_ISLEM_YAPILAN`, `DOLAYLI_OLARAK_ILGILI` |
| `fakeIdentity` | evet/hayır | Hayır | C/D · Kimlik Sahte mi | Varsayılan hayır |
| `isVictim` | evet/hayır | Hayır | C/D · Mağdur | Varsayılan hayır |

### Gerçek kişiye özel alanlar (`partyType = individual`)

| VVI Alanı | Tip | Zorunlu | MASAK Karşılığı | Not |
|---|---|---|---|---|
| `firstName` | metin | Hayır* | C · Adı | Kısaltmasız |
| `lastName` | metin | Hayır* | C · Soyadı | Kısaltmasız |
| `nationalId` | metin | Hayır* | C · T.C. Kimlik No | 11 hane; doğrulama kontrol eder |
| `taxId` | metin | Hayır | C · Vergi Kimlik No | 10 hane |
| `foreignIdOrPassport` | metin | Hayır | C · Yabancı Kimlik/Pasaport No | Yabancı uyruklu için |
| `nationality` | metin | Hayır | C · Uyruğu | Varsayılan "Türkiye" |
| `address` | metin | Hayır | C · Adres | İl/ilçe/posta kodu |
| `birthDate` | tarih | Hayır | C · Doğum Tarihi | ISO (yyyy-aa-gg) |
| `phone` | metin | Hayır | C · Telefon | Ülke koduyla |
| `email` | metin | Hayır | C · E-posta | |
| `occupation` | metin | Hayır | C · İş ve Meslek | |
| `customerId` | metin | Hayır | (iç izlenebilirlik) | Bankadaki müşteri no |

\* En az bir kimlik alanı (nationalId / taxId / foreignIdOrPassport) dolu olmalı.

### Tüzel kişiye özel alanlar (`partyType = organization`)

| VVI Alanı | Tip | Zorunlu | MASAK Karşılığı | Not |
|---|---|---|---|---|
| `orgType` | kod | Evet | D · Kuruluş Nev'i | `TICARET_SICILI`, `YURTDISI_TUZEL`, `TUZEL_KISILIGI_OLMAYAN`, `GUVEN_SOZLESMESI`, `DERNEK`, `VAKIF`, `SIYASI_PARTI`, `SENDIKA` |
| `legalName` | metin | Evet | D · Unvan | Firma nev'ini de içeren açık unvan |
| `taxId` | metin | Hayır | D · Vergi Kimlik No | 10 hane |
| `registryNo` | metin | Hayır | D · Sicil No | MERSİS varsa MERSİS |
| `country` | metin | Hayır | D · Kurulduğu Ülke | |
| `address` | metin | Hayır | D · Adres | Merkez adresi yeterli |
| `businessLine` | metin | Hayır | D · Faaliyet Konusu | NACE kodu + açıklama |

---

## 3. Transaction — Şüpheli İşlem

Parasal değer içeren şüpheli işlemler (form bölüm E). Tek işlem veya belli
tarih aralığında çoklu işlem olabilir.

| VVI Alanı | Tip | Zorunlu | MASAK Karşılığı | Not |
|---|---|---|---|---|
| `status` | kod | Evet | E · İşlem Durumu | `GERCEKLESTIRILMIS`, `TESEBBUS_ASAMASINDA` |
| `kind` | kod | Evet | E · İşlem Çeşidi | `TEK_ISLEM`, `COKLU_ISLEM`. Teşebbüs her zaman TEK olmalı |
| `startDate` | tarih | Evet | E · İşlem (Başlangıç) Tarihi | ISO |
| `endDate` | tarih | Koşullu | E · İşlem Bitiş Tarihi | Çoklu işlemde zorunlu |
| `accountLinked` | evet/hayır | Hayır | E · Hesaba Bağlılık | Varsayılan evet |
| `currency` | metin | Evet | E · Para Birimi | `TRY`, `EUR`, `USD`… |
| `amount` | ondalık | Evet | E · İşlem Tutarı | İlgili para biriminde |
| `amountTRY` | ondalık | Evet | E · İşlem Tutarı (TP) | TCMB gişe alış kuruyla TL karşılığı |
| `types` | kod listesi | Evet | E · İşlem Türü | `IG-xxxx` tablosundan. Çokluda virgüllü liste |
| `channels` | kod listesi | Hayır | E · İşlem Kanalı | `KK-01`…`KK-99` tablosundan |
| `ip` | metin | Koşullu | E · İşlem Kanalı (IP) | İnternet/mobil/API kanalı ise girilmeli |
| `port` | metin | Hayır | E · İşlem Kanalı (Port) | |
| `location` | metin | Hayır | E · İşlemin Yapıldığı Yer | Ülke/il/ilçe — yabancıda ülke şart |
| `description` | metin | Hayır | E · İşlem Açıklaması | Müşterinin beyan ettiği |

---

## 4. Account — Hesap

Şüpheli işlemlerin geçtiği banka hesapları (form bölüm F).

| VVI Alanı | Tip | Zorunlu | MASAK Karşılığı | Not |
|---|---|---|---|---|
| `accountType` | kod | Evet | F · Hesap Türü | `HT-01`…`HT-99` tablosundan |
| `soleProprietor` | evet/hayır | Hayır | F · Şahıs Firması Hesabı | Varsayılan hayır |
| `country` | metin | Hayır | F · Hesabın Bulunduğu Ülke | Varsayılan "Türkiye" |
| `institution` | metin | Hayır | F · Hesabın Bulunduğu Kuruluş | Banka/PTT/aracı kurum adı |
| `branch` | metin | Hayır | F · Hesabın Bulunduğu Şube | Coğrafi konumla birlikte |
| `accountNo` | metin | Hayır | F · Hesap No | Şube kodu olmadan |
| `iban` | metin | Hayır | F · IBAN | |
| `openDate` | tarih | Hayır | F · Açılış Tarihi | ISO |
| `lastTxnDate` | tarih | Hayır | F · Son İşlem Tarihi | ISO |
| `balance` | ondalık | Hayır | F · Bakiye | Hesabın para biriminde |
| `currency` | metin | Hayır | F · Hesabın Para Birimi | Varsayılan TRY |
| `owners` | nesne listesi | Hayır | F · Hesap Sahipleri | Her biri: `nationalId`, `taxId`, `name` |

---

## En kritik tasarım kuralı: kod alanları kapalı liste olmalı

MASAK kod içeren alanların hepsi (işlem türü, kanal, hesap türü, kuruluş
nev'i, şüphe kategorisi, bildirim kategorisi, aciliyet, terör örgütü türü,
rol) VVI'da **serbest metin değil, kapalı değer listesi (dropdown / kod
tablosu / referans nesnesi)** olarak tanımlanmalıdır.

Neden: bu alanlar doğrudan MASAK kod tablolarıyla eşleşir. Analist elle
serbest metin girerse ("nakit yatırma" gibi) eşleme başarısız olur; kapalı
listeden `IG-1201` seçerse eşleme birebir olur ve eklentinin doğrulaması hiç
hata vermez.

Öneri: VVI'da bu kod tablolarını referans nesnesi olarak tanımlayıp
dropdown'ları bunlara bağlayın. Kod ve açıklamayı birlikte gösterin
(örn. "IG-1201 — Para yatırma"), ama alanda saklanan değer sadece kod olsun.

Kapalı liste olması gereken alanlar ve kaynak tablo:

| Alan | Kaynak Tablo | Değer sayısı |
|---|---|---|
| Transaction.types | İşlem Türleri (IG-xxxx) | 40 |
| Transaction.channels | İşlem Kanalları (KK-xx) | 9 |
| Account.accountType | Hesap Türleri (HT-xx) | 10 |
| Party.orgType | Kuruluş Nev'i | 8 |
| Party.role | İşlem ile Bağlantı | 5 (gerçek) / 2 (tüzel) |
| Case.suspicionCategories | Şüphe Kategorileri (SK-xx) | 38 |
| Case.reportCategory | Bildirim Kategorisi | 3 |
| Case.urgency | Aciliyet | 4 |
| Case.terrorOrgType | Terör Örgütü Türü | 3 |

Bu tabloların tam değer listeleri eklentinin `reference_tables.py` dosyasında
mevcuttur ve doğrudan VVI referans nesnelerine aktarılabilir.

---

## Eşlemenin yapıldığı tek yer

VVI alan adlarını yukarıdaki önerilerden farklı seçerseniz, sadece eklentinin
`vvi_client.py` dosyasındaki `map_case_to_rapor`, `_map_gercek`, `_map_tuzel`,
`_map_islem`, `_map_hesap` fonksiyonlarındaki alan adları güncellenir. Model,
XML üreteci, PDF üreteci ve doğrulama kuralları değişmez.

---

## Kod alanlarının tam değerleri

Kod içeren alanların (reportCategory, urgency, orgType, role, types, channels,
accountType, suspicionCategories vb.) JSON'da alabileceği **tam değer listesi**
`KOD_DEGER_ESLEME.md` dosyasındadır. VVI dropdown/referans nesnelerini kurarken
o dokümandaki soldaki değerleri kullanın.
