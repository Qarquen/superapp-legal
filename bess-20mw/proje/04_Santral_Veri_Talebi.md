# Santral İşletmesinden Veri Talebi

*Batarya projesinin yatırım kararı için. Hedef: 30 gün içinde.*

Her sorunun yanında neden sorulduğu ve hangi rakamı değiştirdiği yazıyor.

## ★ Öncelikli 5 soru (önce bunlar)

Plan: santralin bugün tuttuğu primeri 30 MW bataryaya devretmek, santralin bandının tamamını daha pahalı sekondere açmak. Modelde yılda ~300 milyon TL, geri ödeme 1,5–2 yıl (`analiz/devir_analizi.py`). Bu beş cevap planı doğrular ya da çürütür.

| # | Soru | Neden önemli |
|---|---|---|
| Ö1 | Santral bugün **kaç MW primer** tutuyor? Saatlik mi, sabit mi? | Modelde 17,5 MW. Batarya bu kadar bandı serbest bırakır; daha fazlaysa kazanç büyür. |
| Ö2 | TEİAŞ’ın onayladığı **sekonder bant** kaç MW (sertifikadaki değer)? Primer bırakılırsa ±50 MW’a çıkabilir mi? | En kritik soru. Sertifika izin vermezse boşalan bant sekondere değil elektrik satışına gider, kazanç küçülür. |
| Ö3 | Son 12 ayın **yan hizmet faturaları**: primer ve sekonder ayrı ayrı kaç MW, kaç TL/MW? | Bugünkü gelirin tabanı; modeldeki 925 / 2.800 TL fiyatlarının santral için doğrulanması. |
| Ö4 | Santralin **yakıt ve değişken maliyeti** (TL/MWh) kaç? | Modelde 1.500. Sekonder ucuzlarsa boşalan bandın elektrik satışı değeri buna bağlı. |
| Ö5 | Bağlantı anlaşmasındaki **370 MW sınırı brüt üretime mi, şebekeye verilen nete mi** uygulanıyor? | SCADA’da brüt ~352 iken net ~330 MW. Net ise 30 MW batarya tam sığar (geri ödeme 1,5 → 1,3 yıl). |

## A. Çalışma aralığı

| # | Soru | Neden önemli |
|---|---|---|
| A1 | Santralin **teknik minimum yükü** kaç MW? Kazan üreticisinin izin verdiği en düşük sürekli yük? | Sekonder bandı = (350 − minimum yük) ÷ 2. 250’den 200’e inerse yılda +64 M TL (model), ≈+46 M TL (gerçekçi). |
| A2 | Minimum yükte ve 300 MW’ta **ısıl verim** (kcal/kWh) ne? | Düşük yükte verim kaybı modelde yok; kazancı azaltır. |
| A3 | **Yük alma/atma hızı** (MW/dakika), TEİAŞ testinde ölçülen değer? | Sekonder bandının fiilen sağlanabilir olup olmadığı. |
| A4 | Gerçek **tam yük** kaç MW? (Bir kaynak kurulu gücü 380 MW gösteriyor.) | Modelde 350 MW alındı; bağlantı sınırının 370 olduğunu teyit. |
| A5 | (Ö5’e bakın) Bağlantı anlaşmasındaki **veriş sınırı** tam olarak kaç MW, brüt mü net mi? | Bataryanın sığacağı boşluk. |

## B. Yan hizmetler (en kritik bölüm)

| # | Soru | Neden önemli |
|---|---|---|
| B1 | (Ö1’e bakın) Santral bugün **primer frekans** rezervi tutuyor. Kaç MW? | Batarya bu kadar bandı serbest bırakır. |
| B2 | (Ö3’e bakın) Primer ve sekonder için son 12 ayın yan hizmet faturaları. | Bugünkü gelir tabanı. |
| B3 | (Ö2’ye bakın) Santral sekonder veriyor. TEİAŞ sertifikasındaki onaylı bant kaç MW? | Devrin değeri buna bağlı. |
| B4 | TEİAŞ ile imzalı **yan hizmet anlaşmalarının** kopyası | Şartlar ve cezalar. |
| B5 | Santral **kapasite mekanizmasından** ödeme alıyor mu? Aylık tutar? | Toplam gelir resmi; batarya bunu etkilemez ama raporlanmalı. |

## C. Piyasa ve işletme kayıtları (son 12 ay, saatlik)

| # | Veri | Neden önemli |
|---|---|---|
| C1 | Kesinleşmiş gün öncesi üretim planı (KGÜP) ve gerçekleşen üretim | Dengesizlik maliyeti: bataryanın azaltabileceği tutar. |
| C2 | Dengesizlik tutarları ve maliyeti (TL) | Yeni kâr kalemi olabilir; şu an modelde yok. |
| C3 | YAL/YAT talimatları ve gelirleri | Dengeleme piyasası geliri. |
| C4 | Arıza ve bakım duruşları | Kullanılabilirlik varsayımı (%74) için. |
| C5 | (Ö4’e bakın) Yakıt (ithal kömür) birim maliyeti, değişken işletme gideri | Modeldeki 1.500 TL/MWh marjinal maliyet varsayımı. |

## D. Saha

| # | Soru | Neden önemli |
|---|---|---|
| D1 | Şalt sahası yanında ≈2.000 m² boş alan var mı? Tek hat şeması | Yerleşim ve bağlantı maliyeti. |
| D2 | Bağlanılacak gerilim seviyesi, boş fider var mı? | Trafo ve hücre maliyeti. |
| D3 | Yangın ve sigorta şartları (mevcut poliçe) | Kömür sahasında lityum konteyner için ek şartlar. |

## E. Güç kalitesi (İDÇ ark ocağı harmonikleri)

| # | Soru | Neden önemli |
|---|---|---|
| E1 | Harmonik kaynaklı açma kayıtları: tarih, süre, hangi kesici/röle, santral mi İDÇ mi açtı | Açma sırasında yan hizmet verilemezse ödeme yok + %25 ceza; kaybın parasal değeri. |
| E2 | Trafo merkezindeki güç kalitesi ölçümleri (TEİAŞ PQ cihazı veya santral analizörü): THD, 2.–13. harmonik, ara harmonikler, flicker (Pst/Plt) | Bataryanın PCS'inin ne kadarını filtreleyebileceğini ve dayanması gereken seviyeyi belirler. |
| E3 | İDÇ'de mevcut kompanzasyon: SVC/STATCOM/filtre var mı, gücü (Mvar), çalışıyor mu? | Eksik olan kısım ayrı proje mi, bataryayla mı karşılanır? |
| E4 | Ark ocağı ve pota ocağı trafolarının gücü (MVA), hangi baraya bağlı | Sorunun büyüklüğü; filtre/STATCOM boyutu. |
| E5 | TEİAŞ'tan güç kalitesi uyarısı ya da yazısı geldi mi? | Yaptırım riski ve aciliyet. |

---

*Cevaplar geldiğinde `analiz/` klasöründeki model güncellenip yatırım kararı (K3) bu veriyle verilecek.*
