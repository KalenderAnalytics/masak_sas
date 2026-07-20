"""
MASAK Şüpheli İşlem Tipleri — MSK-RHB-ŞİB-001-2, Tablo 12 (Sürüm 2.0).

Bu tipler yükümlülere şüpheli işlem tespitinde yardımcı olmak için
yayımlanmıştır. Bir işlemin bu tiplerden birine uyması ŞİB için zorunlu
değildir; uymasa dahi şüphe varsa bildirim yapılır (rehber, Bölüm 6).

AML analistleri için kullanım: bir case'i tetikleyen senaryo(lar)ı bu
kodlarla etiketleyip açıklama (H) alanında referans vermek, bildirimin
kalitesini ve MASAK tarafındaki değerlendirmeyi kolaylaştırır.

Yapı: SUPHELI_ISLEM_TIPLERI[grup] -> {kod: açıklama}
"""

from __future__ import annotations

# Grup başlıkları
GRUP_MUSTERI_PROFILI = "Müşteri Profiline İlişkin Tipler"
GRUP_ISLEMLER = "İşlemlere İlişkin Tipler"
GRUP_BANKACILIK = "Bankacılık İşlemlerine İlişkin Tipler"
GRUP_TEROR_RISKLI_ULKE = (
    "Terör Örgütleri ile Bağlantısından Şüphelenilen Kişiler veya "
    "Riskli Ülkelerle Gerçekleştirilen İşlemlere İlişkin Tipler")
GRUP_KAR_AMACI_GUTMEYEN = "Kâr Amacı Gütmeyen Kuruluşlara İlişkin Tipler"
GRUP_KITLE_IMHA = "Kitle İmha Silahlarının Yayılmasının Finansmanına İlişkin Tipler"


SUPHELI_ISLEM_TIPLERI: dict[str, dict[str, str]] = {
    GRUP_MUSTERI_PROFILI: {
        "T-001-1.1": "Belgelerin yetersiz/çelişkili bilgi içermesi veya bilgi vermede isteksizlik.",
        "T-001-1.2": "İşlem için para/hediye teklifi ya da müşteri hakkında aklama/TF/KİS medyada menfi haber gibi somut şüphe durumu.",
        "T-001-1.3": "Müşterinin genel davranış modelinin dışına çıkması (ŞİB'i engellemek için aşırı yakın/tehditkâr tavır).",
        "T-001-1.4": "Müşterinin işi/mesleği, mali durumu ve yaşı ile işlemleri arasında makul orantı bulunmaması.",
        "T-001-1.5": "Müşterinin riskli kişi/kuruluşlarla ticari ya da başkaca ilişkisinin bulunması.",
        "T-001-1.6": "Şirketin sektöre nazaran mutat olmayan sermaye/ortaklık/yönetim/istihdam yapısı.",
        "T-001-1.7": "İşlem için çok aceleci davranma veya işlemin gizli gerçekleştirilmesini talep.",
        "T-001-1.8": "Müşteri hakkında yerli/yabancı/uluslararası makamlarca arama kararı bulunması.",
    },
    GRUP_ISLEMLER: {
        "T-001-2.1": "Olağan tekrarı gereken işlemlerin münferit kalması ya da sık yapılmayan işlemlerin sürekli tekrarı.",
        "T-001-2.2": "Toplu yapılması gereken işlemlerin tespit/bildirimden kaçınmak için gerekçesiz bölünmesi.",
        "T-001-2.3": "İşlemin mutat ve makul hukuki/ekonomik gerekçesinin olmaması.",
        "T-001-2.4": "Küçük kupürlerle yüksek nakit ödeme veya sık kullanılmayan dövizle ödeme (alışılmadık araç kullanımı).",
    },
    GRUP_BANKACILIK: {
        "T-001-3.1": "Müşterinin işlem öncesi kimlik tespiti/ŞİB/limit/kontrol yöntemlerini sorgulaması.",
        "T-001-3.2": "Müşterinin faaliyet/meslek/kimlik/adres/telefon bilgilerini vermede zorluk çıkarması.",
        "T-001-3.3": "İşlemin amacı ya da fonun kaynağı hakkında açıklamadan kaçınma.",
        "T-001-3.4": "İbraz/doldurma gereken belgeyi vermemek için banka görevlisini ikna çabası.",
        "T-001-3.5": "Makul neden olmaksızın çok sayıda kişi adına hesap açtırma veya 3. şahıs hesaplarına sürekli nakit yatırma/çekme.",
        "T-001-3.6": "Hesap sahibinin hesabındaki para hakkında yeterli bilgisi olmaması.",
        "T-001-3.7": "Bağımsız görünen müşterilerin aynı iletişim bilgisi/lehtar/amir/imza yetkilisini paylaşması.",
        "T-001-3.8": "İlişkisiz kişilerle ortak kiralık kasa; kasanın para kasası gibi aşırı kullanımı.",
        "T-001-3.9": "İlişkisiz kişilerin ortak vadeli hesabında profil dışı yoğun nakit/EFT trafiği.",
        "T-001-3.10": "Tüzel kişi ortak/yöneticilerinin gerçek olmadığı, firmanın riskli 3. şahıs kontrolünde olması.",
        "T-001-3.11": "Yeni hâkim ortakların geçmişini gizlemesi, sektörle ilgisiz olmaları.",
        "T-001-3.12": "Kimliksiz/sahte-hayali isimle hesap açma veya başkası adına işlem teşebbüsü.",
        "T-001-3.13": "ŞİB yapılmaması için çalışanlara teklif/baskı/tehdit.",
        "T-001-3.14": "Bildirimden kaçınmak için parayı çok sayıda hesap/havale/nakde bölme (structuring).",
        "T-001-3.15": "Aynı bankanın muhtelif şubelerinde benzer işlemli çok sayıda hesap.",
        "T-001-3.16": "Makul açıklama olmadan çok kişinin aynı hesaba yatırması / çok hesaptan aynı hesaba transfer.",
        "T-001-3.17": "Banknotların gizlenerek taşındığını gösteren koku/leke, özensiz paket, sayımda eksik/fazla, sahte.",
        "T-001-3.18": "Hayat standardı/gelirle ilgisiz dikkat çekici nakit çekme/yatırma.",
        "T-001-3.19": "Yatırılan nakdin parçalı ve açıklamasız başka hesaba transferi, sonra hesabın hareketsiz kalması.",
        "T-001-3.20": "Yalnız yurt dışı transfer çekmek için açılan hesaba gelen paranın sürekli nakit çekilmesi.",
        "T-001-3.21": "Farklı şubelerdeki durağan hesaplara gelen transferlerin ATM'den maksimum nakit çekimi.",
        "T-001-3.22": "İşletmeyle bağlantısız kişilerce firma hesabına ticari saik dışı nakit yatırma/çekme.",
        "T-001-3.23": "Can güvenliği riskini gözetmeksizin aynı bankada sık yüksek nakit yatırma/çekme.",
        "T-001-3.24": "Ekonomik sebebi olmayan kişi/kurumların yüksek nakitle hesap açması.",
        "T-001-3.25": "İşle bağdaşmayan tutarlarda sık nakit karşılık ile bloke çek/teminat mektubu/ödeme emri talebi.",
        "T-001-3.26": "Aynı kişilerce farklı şube veya aynı anda aynı hesaba parça parça nakit yatırma.",
        "T-001-3.27": "Düşük bakiyeli hesaba yüklü nakit yatırıp hemen çekme/havale.",
        "T-001-3.28": "Riskli ülke/offshore ile tek seferde yüksek veya sık düşük meblağlı transferler.",
        "T-001-3.29": "Riskli ülke EFT'lerinde amaç açıklaması yokluğu, amir/lehtar alanlarının boş/rumuzlu olması.",
        "T-001-3.30": "Meslek/gelirle ilgisiz dikkat çekici sıklık ve tutarda yurt içi/dışı EFT.",
        "T-001-3.31": "Yurt dışı fonların kısa sürede tekrar yurt dışına gönderilmesi (geçiş hesabı).",
        "T-001-3.32": "Makul neden olmadan aynı dövizden çok hesap; nakdin offshore/serbest bölge kişilerine transferi.",
        "T-001-3.33": "Yalnız yurt dışına transfer için hesap açılması, taraflar arası ilişkinin bilinmemesi.",
        "T-001-3.34": "Kişisel/ekonomik durumla bağlantısız dolaylı EFT.",
        "T-001-3.35": "Yeni hesaba yüksek havale gelip uzun süre işlem yapılmaması.",
        "T-001-3.36": "Müşteri adına hareket eden kişinin ilgisiz kişi/ülkelerle döviz EFT'si.",
        "T-001-3.37": "Tanınmayan kişilerin nakit karşılığı teminat mektubu talebi ve komisyon/faize ilgisizliği.",
        "T-001-3.38": "Teminat çekinin kaynağı hakkında çelişki, ciranta-keşideci ilişkisizliği, riskli ülke bağlantısı.",
        "T-001-3.39": "Riskli ülke şirketi/3. kişi aktifini teminat göstererek kredi talebi.",
        "T-001-3.40": "Önemli mal varlığına rağmen rasyonel olmayan kredi talebi.",
        "T-001-3.41": "Kaynağı belirsiz hamiline enstrüman/şüpheli mal varlığını teminatla kredi talebi.",
        "T-001-3.42": "Kredi amacını belirtmede isteksizlik/ret ya da kuşkulu amaç.",
        "T-001-3.43": "Makul gerekçe olmadan ilgisiz 3. şahıslarca teminat verilmesi.",
        "T-001-3.44": "Kredi kartıyla sürekli yüksek nakit çekimi veya altın gibi nakde çevrilir mal alımı.",
        "T-001-3.45": "Vadesi dolmamış/problemli kredinin ani ve umulmadık geri ödenmesi.",
        "T-001-3.46": "Profil dışı sıklıkla e-para kuruluşuna e-para alım transferi.",
        "T-001-3.47": "Profil dışı sıklık/tutarda kripto borsalarına veya gerçek/tüzel kişi hesaplarına transfer.",
        "T-001-3.48": "Profil dışı sıklıkla internetten mal/hizmet satan şirketlere transfer.",
        "T-001-3.49": "Hesabın yalnız yurt dışı transfer alıp çekme/aktarma dışında işlem görmemesi.",
        "T-001-3.50": "Aynı göndericiden farklı müşterilere veya değişen göndericilerden aynı müşteriye transfer.",
        "T-001-3.51": "Genellikle isme havale/isme EFT gerçekleştirilmesi.",
        "T-001-3.52": "Kuyumcu/telefon/beyaz eşya vb. firmalarda ciroyla orantısız yüksek POS satış sürekliliği.",
        "T-001-3.53": "Sabit/yakın tutarlarda yabancı uyruklulardan yurt dışı düzenli transfer.",
        "T-001-3.54": "Dormant hesabın belli dönemlerde aniden aktifleşip tekrar hareketsiz kalması.",
        "T-001-3.55": "Çok sayıda yabancı uyruklu adına tek şahsın vekâletle işlem yapmak istemesi.",
        "T-001-3.56": "Vize süresi bitmiş yabancının hesap açtırma/işlem talebi.",
        "T-001-3.57": "Cebe havale ile sık ve küçük tutarlı transferler.",
        "T-001-3.59": "Bir alıcıya cebe havale ile çok sayıda farklı göndericiden transfer.",
        "T-001-3.60": "Cebe havale ile gelen çok sayıda transferin aynı ATM'den kısa sürede çekilmesi.",
        "T-001-3.61": "Kaynağı/profili uygunsuz kripto satımı sonucu hesaba transfer gelmesi.",
        "T-001-3.62": "QR kodla para çekimlerinin farklı il/ilçe ATM'lerinde gerçekleşmesi.",
        "T-001-3.63": "Aynı ATM'de aynı saat diliminde çok sayıda QR kodla para çekimi.",
        "T-001-3.64": "Hesaplar aracılığıyla lisanssız e-para alım-satımı/ödeme hizmeti şüphesi.",
        "T-001-3.65": "E-para kuruluşu hesabından bağlı banka hesabına yüksek tutarlı transfer.",
        "T-001-3.66": "Bireysel kredi kartına aynı dönemde (iade/iptal hariç) çok sayıda alacak işlemi.",
        "T-001-3.67": "Hesaba aynı gün ATM'lerden kartsız çok sayıda para yatırılması.",
        "T-001-3.68": "Aynı TCKN ile en az 2 farklı ildeki ATM'den kartsız para yatırılması.",
        "T-001-3.69": "Aynı IP'den mobil/internet şubeyle çok sayıda bireysel hesapta EFT/havale.",
        "T-001-3.70": "Çok sayıda farklı IP'den aynı hesapta mobil/internet EFT/havale.",
        "T-001-3.71": "Hesap bakiyesinin uzun vadeli ortalamaya kıyasla ani ve önemli değişimi.",
        "T-001-3.72": "Cuma mesai sonuna yakın, hâlâ açık saat dilimindeki ülke hesaplarına transfer talebi.",
        "T-001-3.73": "Yurt dışı hesaptan mesai sonuna yakın gelen paranın Cuma sonrası çekilmesi.",
        "T-001-3.74": "İletişim/sunulan belgelerde önemli dil hatası veya sahtelik izlenimi.",
        "T-001-3.75": "İlk kez ve şüpheli mahiyette yeni bir kişi/şirkete transfer talebi.",
        "T-001-3.76": "Bilinen alıcıya benzer isimli farklı alıcıya ödeme talebi.",
        "T-001-3.77": "Rutin transferin alacaklı hesap bilgilerinin aniden değişmesi (BEC göstergesi).",
        "T-001-3.78": "Transfer kaynağı için sahteliğinden şüphelenilen belge sunulması.",
        "T-001-3.79": "Hesaplara online dolandırıcılık trendine uygun transferler gelmesi.",
        "T-001-3.80": "İşlemin siber suçla ilişkili bilinen bir ülkeyi kapsaması.",
        "T-001-3.81": "Nihai faydalanıcının başkası olduğu izlenimi veren gerçek kişi hesabı işlemleri.",
        "T-001-3.82": "Vergi mükellefi olmayan gerçek kişinin hesabını ticari amaçla kullanması.",
        "T-001-3.83": "Vergi mükellefi gerçek kişinin ticari işlemlerini şahsi hesaptan yapması.",
        "T-001-3.84": "Tüzel kişi hesabına gelen bedellerin hemen nakit çekilmesi/çekle tahsili.",
        "T-001-3.85": "Olağan faaliyetle uyumsuz sıklıkta aynı gün çek/senet tahsilatı.",
        "T-001-3.86": "Tanınmayan kişilerce bir günde dikkat çekici sıklıkta çek/senet tahsilatı.",
        "T-001-3.87": "İhracat bedellerinin sıklıkla nakit yatırılması.",
        "T-001-3.88": "Nakit yatırma/çekmenin müşteriyle ilgisiz bölgelerden yapılması.",
        "T-001-3.89": "Kredi kartına limitin çok üzerinde para yatırılması.",
        "T-001-3.90": "Ticari faaliyetle orantısız çok sayıda transfer ve gün sonunda bakiye kalmaması.",
        "T-001-3.91": "Sınır il/ilçe şubelerinde sık fersude nakit yatırma.",
        "T-001-3.92": "Yeni firmanın hesap açılışından hemen sonra olağandışı nakit/transfer.",
        "T-001-3.93": "Olağandışı işlem yapan firmanın 1-2 yılda tasfiye edilmesi.",
        "T-001-3.94": "Transit ticaret yapan firmanın makul amaç olmadan faaliyeti durdurması.",
        "T-001-3.95": "Finansal işlemler sonrası kiralık kasa ziyaretlerinin olağandışı artması.",
        "T-001-3.96": "Sosyal medya POS'larından profil dışı harcama.",
        "T-001-3.97": "Sosyal medyadan yüksek transfer alıp mahiyet/kullanıcı bilgisi paylaşmama.",
        "T-001-3.98": "Sosyal medyadan yüksek transfer alan hesabın etkileşiminin çok düşük olması.",
        "T-001-3.99": "E-pin/oyun/sanal ortam ödeme noktalarında profil dışı yüksek harcama.",
        "T-001-3.100": "E-ticaret platformlarında profil dışı yüksek harcama.",
        "T-001-3.101": "E-ticaret platformlarından ticari profile uymayan yüksek transfer.",
        "T-001-3.102": "Yasal bahis platformlarıyla profil dışı yüksek ve tek yönlü transfer.",
        "T-001-3.103": "Sanal POS tahsis edilen müşterinin kısa sürede yüksek hacme ulaşması ve bilgi verememesi.",
        "T-001-3.104": "Sanal POS müşterisine ilişkin çok sayıda harcama itirazı/olumsuz açık kaynak/adli bilgi.",
        "T-001-3.105": "E-para/ödeme kuruluşu müşterilerinden ilgisiz müşteriye yüksek ve çok sayıda transfer.",
        "T-001-3.106": "E-para hesabından gelenlerin kısa sürede kripto hizmet sağlayıcıya aktarılması.",
        "T-001-3.107": "Kripto hizmet sağlayıcıdan gelenlerin kısa sürede e-para hesabına aktarılması.",
        "T-001-3.108": "KVHS hesaplarına sürekli düzenli TL yatırma/çekme.",
        "T-001-3.109": "KVHS müşteri varlıklarından şirket ortak/çalışanlarına yüksek parçalı aktarım.",
        "T-001-3.110": "KVHS'nin transferlerinin önemli kısmını yasa dışı bilinen cüzdanlarla yapması.",
        "T-001-3.111": "KVHS sermayesiyle işlem hacmi orantısızlığı ve limit artırma talebi.",
        "T-001-3.112": "Kripto hizmet sağlayıcı gibi işlem yapıp faaliyeti beyan etmeme.",
        "T-001-3.113": "Yetkili Müessese ve ilişkililerinin KVHS ile yüksek tek yönlü transferi.",
    },
    GRUP_TEROR_RISKLI_ULKE: {
        "T-001-4.1": "Terör örgütüyle bağlantılı bilinen kişiler adına hesap/havale/EFT.",
        "T-001-4.2": "Riskli ülke ticari hesabına ekonomik amaçsız elektronik transfer ve/veya çekim.",
        "T-001-4.3": "Riskli ülkelerle fon gönderme/alma, hesap açma veya bu ülke kredi kartı kullanımı.",
        "T-001-4.4": "3. kişilerce döviz değişimiyle riskli/vergi cenneti ülkelere müşteri adına fon transferi.",
        "T-001-4.5": "Riskli ülke transferleriyle oluşan mevduatın kısa sürede 3. şahıslara aktarımı.",
        "T-001-4.6": "Riskli ülkelerle çok sayıda hesaptan fon toplayıp az sayıda lehtara yönlendirme.",
        "T-001-4.7": "Riskli ülke transferlerinde makul ticari amaç olmadan ticari işlem kullanımı.",
        "T-001-4.8": "Riskli ülke bankalarından kredi kullanımı veya bu bankaların mektubuyla kredi talebi.",
        "T-001-4.9": "Farklı ülkelerden 'destek/yardım' açıklamalı düşük tutarlı çok sayıda transfer.",
        "T-001-4.10": "Müşteri/karşı taraf/adresin malvarlığı dondurulanlar listesiyle benzerlik göstermesi.",
        "T-001-4.11": "Malvarlığı dondurma kararı olan kişiler adına ödeme/tahsilat.",
        "T-001-4.12": "Radikal/aşırılıkçı emare (sosyal medya paylaşımları) olan müşteri adına hesap/EFT.",
        "T-001-4.13": "Transfer açıklamalarında müşteri adıyla uyumsuz kod adı kullanımı.",
        "T-001-4.14": "Profil dışı karakteristik olmayan alımlar (kamp ekipmanı, amonyum nitrat, peroksit vb.).",
        "T-001-4.15": "Profil dışı pahalı/karmaşık iletişim cihazı (uydu telefonu, sahra cihazı) alımı.",
        "T-001-4.16": "Profil dışı drone/multicopter vb. veya yapım seti alımı.",
        "T-001-4.17": "Olağandışı nakit sıklığı olan müşterinin çatışma bölgesi/riskli ülke seyahat emaresi.",
        "T-001-4.18": "Müşterinin nakitle çatışma bölgesine seyahat emaresi.",
        "T-001-4.19": "Mobil bankacılıkta profil dışı riskli ülke/çatışma bölgesi IP girişleri.",
        "T-001-4.20": "Kredi limitlerini doldurup riskli ülke/çatışma bölgesine seyahat emaresi.",
        "T-001-4.21": "Aynı iletişim/adres bilgisinin birden fazla yabancı uyruklu müşteride kullanımı.",
        "T-001-4.22": "Yabancı uyruklular adına seyahat/ön ödemeli kart/araç kiralama harcamaları.",
        "T-001-4.23": "'Yardım/destek' açıklamalı çok kişiden toplanan tutarların ödeme/sanal varlık hesabına aktarımı.",
    },
    GRUP_KAR_AMACI_GUTMEYEN: {
        "T-001-5.1": "STK'nın beyan edilen amacı/kaynağı ile mali işlem büyüklüğü arasında uyumsuzluk.",
        "T-001-5.2": "Kuruluşun mali işlem sıklık/tutarında ani artışlar.",
        "T-001-5.3": "Kuruluş hesabında fonların çok uzun süre bekletilmesi.",
        "T-001-5.4": "Yalnız yurt dışı bağış veya bağışların önemli kısmının yurt dışı kaynaklı olması.",
        "T-001-5.5": "Yabancı uyruklu yöneticiler, ülkeleriyle yüksek işlem ve paranın riskli ülkeye gitmesi.",
        "T-001-5.6": "İzah edilemeyen bağlantılar (kuruluşlar arası transfer, ortak adres/idareci/personel).",
        "T-001-5.7": "Yeterli personel/işyeri/telefonu olmayan kuruluşun yoğun faaliyet izlenimi veren hareketleri.",
        "T-001-5.8": "Çok sayıda hesapla fon toplayıp kısa sürede yabancı lehtarlara transfer.",
        "T-001-5.9": "Yurt dışı fonların kuruluşun faaliyet bölgesi dışından çekilmesi.",
    },
    GRUP_KITLE_IMHA: {
        "T-001-6.1": "İşlemin nükleer yayılmayla ilintili yabancı ülke kişi/kuruluşunu içermesi.",
        "T-001-6.2": "İşlemin nükleer yönlendirme şüphesi olan yabancı ülke kişi/kuruluşunu içermesi.",
        "T-001-6.3": "Dondurma listesiyle benzerlik veya ihracat kontrol ihlal geçmişi.",
        "T-001-6.4": "Müşteri/nihai kullanıcı faaliyetinin iş profiliyle uyumsuzluğu.",
        "T-001-6.5": "Nakliye firmasının ürünün nihai varış noktası olarak belirtilmesi.",
        "T-001-6.6": "Siparişin son kullanıcı ülkesi dışındaki firma/kişilerce verilmesi.",
        "T-001-6.7": "Gönderi ülkesinin teknik seviyesiyle uyumsuz mal sevkiyatı.",
        "T-001-6.8": "Olası paravan şirket göstergeleri (düşük işletme sermayesi vb.).",
        "T-001-6.9": "Alışveriş yapan şirketlerin aynı sahip/yönetim bağlantısı.",
        "T-001-6.10": "Gönderi/finansal işlemin karışık güzergâhı.",
        "T-001-6.11": "Yetersiz ihracat kontrolü olan ülkelerden sevkiyat güzergâhı.",
        "T-001-6.12": "Yetersiz ihracat kontrolü olan ülkelerdeki kişi/şirketlerin kapsanması.",
        "T-001-6.13": "Normal coğrafi ticaret modeline uymayan mal sevkiyatı.",
        "T-001-6.14": "KA/TFM kontrolünde eksik olan ülkelerdeki finansal kurumların kapsanması.",
        "T-001-6.15": "Gönderinin beyan değerinin nakliye maliyetinin açıkça altında kalması.",
        "T-001-6.16": "Ticari belge/mali akışta isim, şirket, adres, varış yeri tutarsızlıkları.",
        "T-001-6.17": "Teminat mektubunda belirtilmeyen taraflara elektronik talimat/ödeme.",
    },
}


def tip_aciklama(kod: str) -> str | None:
    """Bir T-001-x.x kodunun açıklamasını döndürür (yoksa None)."""
    for grup in SUPHELI_ISLEM_TIPLERI.values():
        if kod in grup:
            return grup[kod]
    return None


def tum_tipler() -> dict[str, str]:
    """Tüm tipleri düz {kod: açıklama} sözlüğü olarak döndürür."""
    out: dict[str, str] = {}
    for grup in SUPHELI_ISLEM_TIPLERI.values():
        out.update(grup)
    return out
