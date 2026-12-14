# 08 – Kademeli Büyüme: Kârla Batarya Eklemeye Devam Edersek?

Tarih: 14.12.2026. Model: `analiz/kademeli_buyume.py`, `analiz/kademeli_net392.py` (HiGHS MIP, 8.760 saat, devir senaryosu).
Fiyatlar (primer / sekonder, TL/MW-saat): bugün 925 / 2.800, orta 500 / 2.000, doyma 300 / 1.770.

## 1. Aynı santrale ikinci, üçüncü batarya (370 MW brüt sınır)

| Boyut | Yatırım (M TL) | Yıllık katkı, bugün | Orta | Doyma | Bataryanın sattığı primer |
|---|---|---|---|---|---|
| 30/45 | 469 | **313,5** | 231,8 | 215,0 | ≈20 MW |
| 60/90 (+30/45) | 938 | 303,2 (**−10**) | 222,5 | 204,2 | ≈23 MW |
| 90/135 (+30/45) | 1.406 | 291,8 (**−12**) | 211,0 | 191,0 | ≈25 MW |
| 60/180 (+30/135) | 1.365 | 310,4 (**−3**) | 214,4 | 193,6 | 4–15 MW primer + 7–19 MW sekonder |

**Ek batarya para kaybettiriyor.** Sebep bağlantı sınırı. Santral 350 MW'ta çalışırken sınıra yalnız ≈20 MW kalıyor. İlk batarya bu 20 MW'ı dolduruyor; ikincisinin satacağı yer yok, sadece bakım gideri getiriyor.

## 2. Sınır NET ise (≈392 MW brüt, Ö5)

| Fiyat | 30/45 katkı | 60/90 katkı | İkinci 30/45'in getirisi | İkinci kademenin geri ödemesi |
|---|---|---|---|---|
| Bugün | 370,1 | 430,8 | +60,7 M TL/yıl | ≈7,7 yıl |
| Doyma | 229,5 | 245,1 | +15,6 M TL/yıl | ≈30 yıl |

Burada da ikinci kademe zayıf. Model kendi girişimizin primer fiyatını düşürmesini de saymıyor (primer piyasası ≈430 MW); gerçekte daha da kötü.

## 3. 10 yıllık kümülatif nakit (brüt sınır, fiyat doymaya iniyor, batarya fiyatı yılda %5 düşüyor)

| Plan | Yıl 1 | Yıl 2 | Yıl 3 | Yıl 5 | Yıl 10 |
|---|---|---|---|---|---|
| A: yalnız 30/45 | −155 | 77 | 308 | 738 | **1.813** |
| B: +30/45 (2. yıl), +30/45 (4. yıl) | −155 | 77 | −124 | −110 | 845 |
| C: +30/135 (2. yıl) | −155 | 77 | −518 | −131 | 837 |

(M TL, yıl sonu kasa.) Aynı noktada büyümek 10 yılda ≈1 milyar TL kaybettiriyor.

## 4. O zaman kâr nereye?

1. **İlk boyutu doğru seç.** Ö5 cevabı "net" ise baştan ≈40 MW'a kadar çık; sonradan ikinci kademe kurmak (ikinci EPC, ikinci TEİAŞ testi) daha pahalı.
2. **Mevcut bataryayı sağlıklı tut.** Kârın bir kısmı ek modüle (augmentation) ayrılır; 30 MW'lık belgeli kapasite korunur.
3. **Başka bağlantı noktası.** Aynı model, sınırında boşluk olan başka bir santralde tekrar edilebilir (grubun diğer santralleri).
   - İzmir Demir Çelik tarafı büyüme alanı değil (ark ocağı yükü batarya ile dengelenmez). Ama harmonik sorununa **bataryanın PCS'i kısmen yardım edebilir**: bkz. bölüm 5.
4. **Bağımsız depolama lisansı** zor: 33 GW ön lisans birikmiş, bağlantı kapasitesi kıt.

**Sonuç:** Bu santralde batarya "bir kere doğru boyutta" yapılacak iş. Büyüme, kârı başka bağlantı noktalarına taşımakla olur.

## 5. Harmonik: bataryadan yan fayda

- **Batarya çözmez, ama yardım eder.** Ark ocağının flicker ve harmonik sorununun asıl çözümü kaynağında, İDÇ ocak barasında SVC/STATCOM ve pasif filtrelerdir.
- **Bataryanın PCS'i aslında bir STATCOM'dur.** Uygun seçilirse:
  - reaktif güç verir,
  - düşük dereceli harmonikleri (≈2.–13.) aktif olarak süzer,
  - grid-forming tipte ise gerilimi tutar.
  Bunun için şartnamede şu istenir: PCS **≈%20 fazla MVA** (30 MW için ≈36 MVA; tam aktif güçte ≈20 Mvar boş kalır), STATCOM modu ve aktif harmonik filtre fonksiyonu **ayrı fiyatlı opsiyon** olarak.
- **Sınır:** Batarya santral 34,5 kV barasına bağlanırsa kendi bağlantı noktasındaki harmoniği süzer, İDÇ'nin barasındakini değil. Etki ortak trafo merkezinde kısmi kalır. Ark ocağı yükü onlarca MVA ve milisaniyede oynar; 36 MVA'lık PCS bunun tamamını karşılayamaz.
- **Ters risk:** Kirli barada evirici korumaları açabilir. Şartnamede PCS'in ölçülen THD ve flicker seviyesinde **açmadan** çalışacağı garanti edilmeli. Yoksa primer kullanılabilirliği (ve %25 ceza) tehlikeye girer.
- **Para:** Harmonik açmalarının santrale maliyeti (kayıp üretim, yan hizmet cezası) E1 verisiyle hesaplanır. Bu, PCS opsiyonunun ve gerekirse İDÇ tarafında ayrı bir STATCOM projesinin gerekçesi olur.
