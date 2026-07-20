# MASAK ŞİB — Kod / Değer Eşleme Tablosu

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

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `SUC_GELIRLERININ_AKLANMASI` | Suç gelirlerinin aklanması |
| `TERORIZMIN_FINANSMANI` | Terörizmin finansmanı |
| `KITLE_IMHA_SILAHLARININ_YAYILMASININ_FINANSMANI` | Kitle imha silahlarının yayılmasının finansmanı |

### case.terrorOrgType — Terör Örgütü Türü (kategori terörizm ise zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `BOLUCU_TEROR_ORGUTLERI` | Bölücü terör örgütleri |
| `DINI_ISTISMAR_EDEN_TEROR_ORGUTLERI` | Dini istismar eden terör örgütleri |
| `ASIRI_SOL_TEROR_ORGUTLERI` | Aşırı sol terör örgütleri |

### case.urgency — Bildirim Aciliyeti (zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `NORMAL` | Normal |
| `IVEDI` | İvedi |
| `COK_IVEDI` | Çok ivedi |
| `ISLEMIN_ERTELENMESI_TALEPLI` | İşlemin ertelenmesi talepli |

### case.suspicionCategories — Şüphe Kategorileri (1–3 adet, zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `SK-01` | Tefecilik |
| `SK-02` | POS tefeciliği |
| `SK-03` | Fuhuşa teşvik veya aracılık etmek |
| `SK-04` | Göçmen kaçakçılığı / insan ticareti |
| `SK-05` | Uyuşturucu madde ticareti |
| `SK-06` | Silah ve mühimmat kaçakçılığı |
| `SK-07` | Tarihi eser kaçakçılığı (kültür varlığı ticareti) |
| `SK-08` | Gümrük kaçakçılığı / hayali ihracat |
| `SK-09` | Kıymetli maden ve taşların kaçakçılığı |
| `SK-10` | Bilişim suçları |
| `SK-11` | Vergi kaçakçılığı ve vergi kaçırma |
| `SK-12` | Sermaye piyasalarına ilişkin suçlar |
| `SK-13` | Yolsuzluk ve kamu görevlileriyle ilgili suçlar |
| `SK-14` | Resmî / özel evrakta sahtecilik |
| `SK-15` | Para ve kıymetli evrak dolandırıcılığı / sahteciliği |
| `SK-16` | Sigorta dolandırıcılığı / poliçe sahteciliği |
| `SK-17` | Dolandırıcılık |
| `SK-18` | Organ ve doku ticareti |
| `SK-19` | Tehdit / şantaj / cebir ve adam kaçırma |
| `SK-20` | Mal varlığına karşı suçlar (hırsızlık, yağma vs.) |
| `SK-21` | Hileli iflas |
| `SK-22` | Yasa dışı bahis ve kumar oynatma/oynanmasına aracılık |
| `SK-23` | Terörizmin finansmanı |
| `SK-24` | İhaleye fesat karıştırma |
| `SK-25` | Sosyal güvenlik mevzuatına aykırılıklar |
| `SK-26` | Bankacılık mevzuatına ilişkin suçlar |
| `SK-27` | Akaryakıt kaçakçılığı |
| `SK-28` | Yasa dışı fatura ödeme merkezi faaliyetleri |
| `SK-29` | Lisanssız ödeme ve elektronik para hizmetlerinde bulunma |
| `SK-30` | Başkası hesabına işlem yapıldığının beyan edilmemesi |
| `SK-31` | Sigara, alkol ve tütün mamulleri kaçakçılığı |
| `SK-32` | Piramit satış sistemleri (saadet zincirleri) |
| `SK-33` | Sivil toplum kuruluşlarının suiistimali |
| `SK-34` | Yasadışı yardım ve bağış toplama |
| `SK-35` | Mal varlığının dondurulması kararının ihlali |
| `SK-36` | Kitle imha silahlarının yayılmasının finansmanı |
| `SK-37` | Yükümlülüklere Aykırı Hareket Edilmesi |
| `SK-38` | Müstehcenlik |

---

## Party (taraf) alanları

### party.partyType — Taraf Tipi (zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `individual` | Gerçek kişi (form bölüm C) |
| `organization` | Tüzel kişi (form bölüm D) |

### party.role — İşlem ile Bağlantı, GERÇEK kişi (zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `KENDISI_ADINA_ISLEM_YAPAN` | Kendisi adına işlem yapan |
| `BASKASI_ADINA_ISLEM_YAPAN` | Başkası adına işlem yapan |
| `ADINA_ISLEM_YAPILAN` | Adına işlem yapılan |
| `GERCEK_FAYDALANICI` | Gerçek faydalanıcı |
| `DOLAYLI_OLARAK_ILGILI` | Dolaylı olarak ilgili |

### party.role — İşlem ile Bağlantı, TÜZEL kişi (zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `ADINA_ISLEM_YAPILAN` | Adına işlem yapılan |
| `DOLAYLI_OLARAK_ILGILI` | Dolaylı olarak ilgili |

### party.orgType — Kuruluş Nev'i (tüzel kişide zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `TICARET_SICILINE_KAYITLI_TUZEL_KISILER` | Ticaret siciline kayıtlı tüzel kişiler |
| `YURT_DISINDA_YERLESIK_TUZEL_KISILER` | Yurt dışında yerleşik tüzel kişiler |
| `TUZEL_KISILIGI_OLMAYAN_TESEKKULLER` | Tüzel kişiliği olmayan teşekküller |
| `YURT_DISINDA_KURULMUS_GUVEN_SOZLESMELERI` | Yurt dışında kurulmuş güven sözleşmeleri |
| `DERNEK` | Dernek |
| `VAKIF` | Vakıf |
| `SIYASI_PARTI` | Siyasi parti |
| `SENDIKA_FEDERASYON_KONFEDERASYON` | Sendika, federasyon, konfederasyon |

### party.cinsiyet — Cinsiyet (opsiyonel, gerçek kişi)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `ERKEK` | Erkek |
| `KADIN` | Kadın |
| `BILINMIYOR` | Bilinmiyor |

---

## Transaction (şüpheli işlem) alanları

### transaction.status — İşlem Durumu (zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `GERCEKLESTIRILMIS` | Gerçekleştirilmiş |
| `TESEBBUS_ASAMASINDA` | Teşebbüs aşamasında |

### transaction.kind — İşlem Çeşidi (zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `TEK_ISLEM` | Tek işlem |
| `COKLU_ISLEM` | Çoklu işlem |

### transaction.types — İşlem Türü (kod listesi, zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `IG-1201` | PARA_YATIRMA |
| `IG-1202` | PARA_CEKME |
| `IG-1310` | YURTICI_TL_TRANSFER |
| `IG-1311` | YURTICI_DOVIZ_TRANSFER |
| `IG-1410` | YURTDISI_TL_TRANSFER |
| `IG-1411` | YURTDISI_DOVIZ_TRANSFER |
| `IG-1501` | NAKDI_KREDI |
| `IG-1502` | GAYRINAKDI_KREDI |
| `IG-1503` | DIGER_KREDI |
| `IG-1601` | DOVIZ_ALIM_SATIM |
| `IG-1602` | ARBITRAJ |
| `IG-1701` | FATURA |
| `IG-1702` | VERGI |
| `IG-1703` | MAAS |
| `IG-1704` | KIRA |
| `IG-1705` | AIDAT |
| `IG-1706` | SIGORTA |
| `IG-1707` | BAHIS |
| `IG-1708` | BAGIS |
| `IG-1709` | BURS |
| `IG-1710` | BES_ODEME |
| `IG-1711` | DIGER_ODEME |
| `IG-1801` | KOMISYON |
| `IG-1802` | FAIZ_KAR_PAYI |
| `IG-1803` | DIGER_ISLEM_UCRETI |
| `IG-1901` | VADELI_FAIZ_TAHAKKUK |
| `IG-1902` | YATIRIM_FONU |
| `IG-1903` | MENKUL_KIYMET |
| `IG-1904` | REPO |
| `IG-1905` | TUREV |
| `IG-1906` | ALTIN |
| `IG-1907` | DIGER_KIYMETLI_MADEN |
| `IG-2001` | POS_SATIS |
| `IG-2101` | POS_ALIS |
| `IG-2201` | CEK |
| `IG-2202` | BONO |
| `IG-2203` | POLICE |
| `IG-2204` | DIGER_SENET |
| `IG-2301` | IPTAL_IADE_DUZELTME |
| `IG-9999` | DIGER |

### transaction.channels — İşlem Kanalı (kod listesi, opsiyonel)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `KK-01` | SUBE |
| `KK-02` | ATM |
| `KK-03` | INTERNET |
| `KK-04` | POS |
| `KK-05` | TELEFON |
| `KK-06` | SISTEM |
| `KK-07` | MOBIL |
| `KK-08` | API |
| `KK-99` | DIGER |

### transaction.tespitBirimi — Şüphenin Tespit Edildiği Birim (opsiyonel)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `UYUM_BIRIMI` | Uyum birimi |
| `GENEL_MUDURLUK_BIRIMI` | Genel müdürlük birimi |
| `DENETIM_BIRIMI` | Denetim birimi |
| `SUBE` | Şube |

---

## Account (hesap) alanları

### account.accountType — Hesap Türü (zorunlu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `HT-01` | Vadesiz Mevduat / Cari Hesap |
| `HT-02` | Vadeli Mevduat / Katılım Hesabı |
| `HT-03` | Yatırım Hesabı |
| `HT-04` | Kredi Hesabı |
| `HT-05` | Kredi Kartı Hesabı |
| `HT-06` | Çek/Senet Hesabı |
| `HT-07` | Kıymetli Maden Hesabı |
| `HT-08` | POS Hizmetleri için Açılan Hesaplar |
| `HT-09` | Ticari Hesap |
| `HT-99` | Diğer |

### account.yasalKisitlamaNedeni — Yasal Kısıtlama Nedeni (opsiyonel, çoklu)

| Kod / Değer (JSON) | Açıklama |
|---|---|
| `5271_SK_MD_128_ELKOYMA` | 5271 SK md 128 / Elkoyma |
| `5549_SK_MD_19A_ISLEM_ERTELEMESI` | 5549 SK md 19-A / İşlem ertelemesi |
| `6415_SK` | 6415 SK |
| `7262_SK` | 7262 SK |
| `2004_SK` | 2004 SK |
| `6183_SK` | 6183 SK |
| `DIGER` | Diğer |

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
