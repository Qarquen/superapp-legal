# Santral İşletmesinden Veri Talebi

*Batarya projesinin yatırım kararı için. Hedef: 30 gün içinde.*

Her sorunun yanında neden sorulduğu ve hangi rakamı değiştirdiği yazıyor.

## A. Çalışma aralığı

| # | Soru | Neden önemli |
|---|---|---|
| A1 | Santralin **teknik minimum yükü** kaç MW? Kazan üreticisinin izin verdiği en düşük sürekli yük? | Sekonder bandı = (350 − minimum yük) ÷ 2. 250’den 200’e inerse yılda +64 M TL (model), ≈+46 M TL (gerçekçi). |
| A2 | Minimum yükte ve 300 MW’ta **ısıl verim** (kcal/kWh) ne? | Düşük yükte verim kaybı modelde yok; kazancı azaltır. |
| A3 | **Yük alma/atma hızı** (MW/dakika), TEİAŞ testinde ölçülen değer? | Sekonder bandının fiilen sağlanabilir olup olmadığı. |
| A4 | Gerçek **tam yük** kaç MW? (Bir kaynak kurulu gücü 380 MW gösteriyor.) | Modelde 350 MW alındı; bağlantı sınırının 370 olduğunu teyit. |
| A5 | Bağlantı anlaşmasındaki **veriş sınırı** tam olarak kaç MW? | Bataryanın sığacağı boşluk. |

## B. Yan hizmetler (en kritik bölüm)

| # | Soru | Neden önemli |
|---|---|---|
| B1 | Santral bugün **primer frekans** rezervi tutuyor mu? Kaç MW? | Tutuyorsa sekonder bandı daralır; bataryaya devir değerlidir. |
| B2 | Bu primer için **ödeme alınıyor mu**, yoksa ödemesiz zorunluluk mu? Son 12 ayın yan hizmet faturaları. | Devrin değeri: ödemeliyse +29 M TL/yıl, ödemesizse +243 M TL/yıl. |
| B3 | Santral **sekonder frekans** hizmeti veriyor mu? TEİAŞ sertifikası var mı, onaylı bant kaç MW? | Modeldeki 129 M TL’nin bugün zaten alınıp alınmadığı. |
| B4 | TEİAŞ ile imzalı **yan hizmet anlaşmalarının** kopyası | Şartlar ve cezalar. |
| B5 | Santral **kapasite mekanizmasından** ödeme alıyor mu? Aylık tutar? | Toplam gelir resmi; batarya bunu etkilemez ama raporlanmalı. |

## C. Piyasa ve işletme kayıtları (son 12 ay, saatlik)

| # | Veri | Neden önemli |
|---|---|---|
| C1 | Kesinleşmiş gün öncesi üretim planı (KGÜP) ve gerçekleşen üretim | Dengesizlik maliyeti: bataryanın azaltabileceği tutar. |
| C2 | Dengesizlik tutarları ve maliyeti (TL) | Yeni kâr kalemi olabilir; şu an modelde yok. |
| C3 | YAL/YAT talimatları ve gelirleri | Dengeleme piyasası geliri. |
| C4 | Arıza ve bakım duruşları | Kullanılabilirlik varsayımı (%74) için. |
| C5 | Yakıt (ithal kömür) birim maliyeti, değişken işletme gideri | Modeldeki 1.500 TL/MWh marjinal maliyet varsayımı. |

## D. Saha

| # | Soru | Neden önemli |
|---|---|---|
| D1 | Şalt sahası yanında ≈2.000 m² boş alan var mı? Tek hat şeması | Yerleşim ve bağlantı maliyeti. |
| D2 | Bağlanılacak gerilim seviyesi, boş fider var mı? | Trafo ve hücre maliyeti. |
| D3 | Yangın ve sigorta şartları (mevcut poliçe) | Kömür sahasında lityum konteyner için ek şartlar. |

---

*Cevaplar geldiğinde `analiz/` klasöründeki model güncellenip yatırım kararı (K3) bu veriyle verilecek.*
