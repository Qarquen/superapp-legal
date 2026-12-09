# Mevzuat kontrolü ve primer piyasasında batarya doyması

*9 Aralık 2026. Kaynaklar: Yan Hizmetler Yönetmeliği (Lexpera konsolide metin, son değişiklik 19.10.2026); TEİAŞ “Elektrik Depolama Ünite/Tesislerinin Yan Hizmetlerde Kullanılmasına Dair Teknik Kriterler ve Test Prosedürleri”; TEİAŞ Yan Hizmetler Müdürlüğü sunumu (Ü. Şenol, 03.07.2026 revizyonunu anlatıyor).*

## 1. Projeyi değiştiren bulgu: batarya en az 30 MW olmalı

TEİAŞ Teknik Kriterler md. 7(1)(a) ve 8(1)(a): primer ve sekonder hizmetine katılım için depolama **kurulu gücü 30 MW ve üzeri** olmalı. Kural, üretim tesisine bütünleşik depolama ünitesi için de geçerli (md. 6(1)(a)).

**Sonuç:** 20 MW / 40 MWh tasarımı primer/sekonder hizmetine giremez. En küçük uygun boyut **30 MW / 45 MWh**.

### Enerji kuralları (güncel)

| Hizmet | Kural | 30 MW için |
|---|---|---|
| Primer | Enerji / rezerv ≥ 1,25. Doluluğun alt ve üst %5’i kullanılmaz (TEİAŞ örneği: 100 MWh → en çok 72 MW). | ≥ 41,7 MWh → 45 MWh |
| Sekonder | Her saat için rezervin 2 katı enerji. Blok teklifte saat sayısı × 2. | 4 saatlik blok için 240 MWh |
| İkisi birlikte | Aynı birim primer ve sekonderi aynı anda sağlayamaz (md. 10(3)). | — |

### 30 MW için model sonuçları (`analiz/boyut_30mw.py`)

Yatırım ve yıllık katkı milyon TL; son iki sütun geri ödeme süresi.

| Boyut | Yatırım | Katkı, bugünkü fiyat | Geri ödeme, bugün | Geri ödeme, primer 560 |
|---|---|---|---|---|
| 30/45, 370 sınırı brüt üretime uygulanırsa | 469 | 247 | 1,9 yıl | 6,5 yıl |
| 30/45, 370 sınırı şebekeye verilen nete uygulanırsa | 469 | 343 | 1,4 yıl | 5,2 yıl |
| 40/60, net | 625 | 459 | 1,4 yıl | 5,2 yıl |

**Kritik soru:** 370 MW sınırı brüt üretime mi, şebekeye verilen nete mi uygulanıyor? SCADA fotoğrafında brüt ~352 MW iken 380 kV’a ~330 MW çıkıyor (iç tüketim ~22 MW). Sınır nete uygulanıyorsa 30–40 MW batarya sığar. Brüte uygulanıyorsa santral tam yükteyken bataryanın yukarı yönde ayırabileceği pay 20 MW ile sınırlanır.

## 2. Yönetmelikten çıkanlar

| Konu | Madde | Projeye etkisi |
|---|---|---|
| Fiyat nasıl oluşur | md. 18 (primer), md. 26 (sekonder) | Seçilen **en yüksek teklif herkese ödenir** (marjinal fiyat). Bataryalar çoğalınca fiyat bataryaların teklif seviyesine iner. |
| İhale | md. 13 | Gün öncesi ihale, 10:30’a kadar. **1.1.2027’den itibaren** TEİAŞ primer ihtiyacını “kaynak türü ve tepki hızına” göre ayrı ihalelere bölebilir. |
| Yükümlülük devri | md. 12(1), 13(1)(h), 17 | Primer yükümlülüğü Yükümlülük Transfer Platformu üzerinden devredilebilir. **“Primer yükünü bataryaya devret” fikrinin yasal dayanağı bu.** |
| Ceza | md. 30 | Sağlanmayan saatte ödeme yok, üstüne kapasite bedelinin %25’i ceza ve ek rezerv maliyeti payı. Batarya erişilebilirliği şartnamede garanti altına alınmalı. |
| Sekonder dengesizlik geri ödemesi | md. 28 (29.12.2025 değişikliği) | Sekonder veren ve aynı zamanda dengeleme birimi olan santrale kapasite bedeline ek olarak dengesizlik geri ödemesi yapılır. Bu, santral sekonderine ek bir gelir. |
| Çift satış yasağı | md. 12(2) | Primere ayrılan kapasite başka piyasada satılamaz. |
| 19.10.2026 değişikliği | md. 31/B–G | Yalnızca talep tarafı katılımını (toplayıcılar) değiştiriyor; primer ve sekonderi etkilemiyor. |

## 3. Türkiye’de batarya doyması

**Primer ihtiyacı:** Saatte ~275–420 MW (EPİAŞ haftalık raporlarında 46–70 bin MW/hafta).

**Primere giren bataryalar (Haziran 2026):**

| Tesis | Kurulu | Primere ayırabileceği | Tarih |
|---|---|---|---|
| Göktepe BESS (Polat, Yalova) | 108 MW / 132 MWh | ≈ 95 MW | 17.06.2026 |
| Aksa RASA müstakil depolama (Şanlıurfa) | 50 MW / 61,9 MWh | ≈ 45 MW | 15.06.2026 |

Primere ayırabilecekleri miktar 1,25 kuralından bizim hesabımız. İki tesis birlikte ≈ 140 MW, yani primer ihtiyacının **üçte biri ile yarısı** Haziran 2026’da bataryaya geçebilir durumda.

**Sıradakiler:**
- Sektör derneği EDEDER, 2026’da 1.500–2.000 MW depolamanın devreye gireceğini bekliyor.
- Bakanlık 2026’nın ilk yarısında 122 depolamalı projeyi onayladı (4,8 GW).
- 33 GW depolamalı RES/GES ön lisansı var.
- Bunlardan 30 MW ve üzeri olup iletime bağlananlar primere girebilir.

**Beklenti:** Primer piyasası 2027 içinde bataryalarla dolar. Fiyat marjinal olduğu için doyma olunca fiyat hızla düşer. Benzer bir örnek İngiltere: Dynamic Containment fiyatı doymadan sonra %86 düştü.

**Sekonder daha sağlam:**
- İhtiyaç saatte ~940 MW, primerin 2–3 katı.
- 4 saatlik blok için bataryanın MW başına 8 MWh’e ihtiyacı var; kısa süreli bataryalar bu yüzden pek giremez.
- Bu piyasa santralin yatırımsız sekonderi için iyi haber.

## 4. Sonuç ve öneri

1. Batarya boyutu 20 MW’tan **30 MW / 45 MWh**’e çıkmalı (TEİAŞ şartı).
2. 370 MW sınırının brüt mü net mi olduğu bağlantı anlaşmasından teyit edilmeli. Cevap 30 ile 40 MW arasındaki seçimi belirler.
3. Primer geliri hızlı ama geçici: geri ödemeyi doyma gelmeden tamamlamak için hızlı devreye alma (12–15 ay) şart.
4. Kalıcı gelir santralin sekonderi. Dengesizlik geri ödemesi ayrıca hesaba eklenmeli.
5. Fiyat teyidi açık: Haziran–Kasım 2026 primer fiyatları EPİAŞ Şeffaflık’tan indirilmeli. Yolu: Elektrik → Piyasalar → Yan Hizmetler → PFK Fiyatı / SFK Fiyatı → Excel. Eski `.xhtml` linkleri artık çalışmıyor.
