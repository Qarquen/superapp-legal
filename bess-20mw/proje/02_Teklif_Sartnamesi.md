# Teklif Şartnamesi (RFQ): 30 MW / 45 MWh Batarya Enerji Depolama Sistemi

*İzdemir Enerji Elektrik Üretim A.Ş. · Aliağa, İzmir · Taslak, rev. 2 · Aralık 2026*

> **Rev. 2'de değişenler:**
> - Boyut 20/40'tan **30/45**'e çıktı. Sebep TEİAŞ depolama kriterleri: primer ve sekonder için en az 30 MW, enerji/rezerv ≥ 1,25.
> - Bataryanın görevi santralin primer yükümlülüğünü devralmak.
> - PCS'e STATCOM ve aktif harmonik filtre opsiyonu eklendi.
> - Fiyat tablosu ayrıştırıldı.
> - Gümrük ve teslim şartları güncellendi.

## 1. Kapsam

Mevcut 350 MW ithal kömür santralinin sahasında **anahtar teslim** bir batarya enerji depolama sistemi (BESS) kurulacak ve santralin şalt sahasına bağlanacak. Kapsam:
- tasarım, tedarik, nakliye, montaj, inşaat;
- şebeke bağlantısı;
- devreye alma ve kabul testleri;
- **TEİAŞ primer frekans kontrol (PFK) yeterlilik testlerinin** başarıyla tamamlanması.

**İşletme amacı:** Batarya santralin primer frekans yükümlülüğünü (≈17,5 MW, kurulu gücün %5'i) ve ek primer rezervi devralacak. Santral böylece bandının tamamını sekonder frekans kontrolüne (SFK) ayırabilecek. Sistem SFK ve enerji al-sat için de hazır olacak.

## 2. Teknik şartlar

| Kalem | Şart |
|---|---|
| Nominal aktif güç | **30 MW** (AC, bağlantı noktasında), şarj ve deşarj yönünde sürekli |
| Enerji | **45 MWh** etiket. İşletmeye alışta bağlantı noktasında AC ölçülen toplam enerji **≥ 45 MWh** olmalı. TEİAŞ hesabıyla 30 MW primer için en az 41,7 MWh gerekir: %5–95 doluluk aralığında ≥ 37,5 MWh, 1,25 saat. |
| Alternatif | **50 MWh** etiket için ayrı fiyat (bozunma payı) |
| Kimya | LFP (lityum demir fosfat), prizmatik hücre |
| Konteyner | Standart ≈5 MWh DC blok (9–10 adet) |
| Çevrim verimi | AC-AC ≥ %85, bağlantı noktasında. Yardımcı tüketim ayrıca kW olarak beyan edilir (bekleme ve tam yük). |
| Tepki süresi | Primer frekansta tam güce ≤ 1 s. Ölü bant ve droop TEİAŞ ayarlarına göre ayarlanabilir. |
| TEİAŞ uyumu | Depolama Teknik Kriterleri md. 7–10: PFK enerji/rezerv ≥ 1,25 saat; SFK 4 saatlik blok kabiliyeti; aynı blokta PFK ve SFK'nın ayrılması |
| Bağlantı | **Tercih:** santral 34,5 kV barası, boş fider (Q1/Q2). **Alternatif:** teklif verenin önereceği ayrı trafo. Her ikisi için tek hat şeması ve fiyat istenir. |
| Güç sınırlayıcı | Santral + batarya toplam çıkışı ve tüm yukarı yönlü rezervler **bağlantı anlaşmasındaki sınırı (370 MW) aşmayacak**. Sınırlayıcı otomatik çalışacak ve santral SCADA'sından anlık ölçüm alacak. |
| EMS | Primer, sekonder, al-sat ve dengesizlik modları. Gün öncesi plan girişi. TEİAŞ AGC arayüzü. Yükümlülük devri için santral ile ortak çalışma. Açık veri dışa aktarımı. |
| Yangın güvenliği | NFPA 855 ve IEC 62933-5-2 uyumu. Konteyner içi algılama ve söndürme, gaz tahliyesi, konteynerler arası mesafe hesabı. |
| Ortam | Aliağa iklimi; kıyı ve tozlu kömür sahası için IP ve korozyon sınıfı (C4 veya üstü) |

### 2.1 PCS ve güç kalitesi

Santral, ark ocaklı bir çelik tesisiyle (İzmir Demir Çelik) aynı trafo merkezine bağlıdır. Barada harmonik ve flicker yüksektir; geçmişte harmonik kaynaklı açmalar olmuştur. Bu yüzden:

| Kalem | Şart |
|---|---|
| **Bağışıklık (zorunlu)** | PCS, bağlantı barasında ölçülen THD, harmonik ve ara harmonik ile flicker seviyelerinde **açmadan** çalışacak. Ölçüm verisi teklif aşamasında verilecek. En az IEC 61000-2-12 uyumluluk seviyelerinde. Bu özellik garanti kapsamındadır. |
| Kendi emisyonu (zorunlu) | Elektrik Şebeke Yönetmeliği harmonik sınırları |
| Harmonik etüdü (zorunlu) | Rezonans analizi; santral kabloları ve çelik tesisi filtreleri dahil |
| Reaktif güç (zorunlu) | Tam aktif güçte 0,95 güç faktörü bandı |
| **Opsiyon P1: Büyük PCS ve STATCOM modu** | PCS görünür gücü **≥ 36 MVA**. Böylece 30 MW'ta ≈20 Mvar boş kalır. Reaktif güç aktif gücün sıfır olduğu durumda ve batarya dolu ya da boşken de verilebilmeli. Gerilim ve reaktif güç kontrol modları olacak. |
| **Opsiyon P2: Aktif harmonik filtre** | 2.–13. harmonikleri aktif süzme. Harmonik başına akım kapasitesi (A veya nominal akımın %'si) beyan edilecek. Flicker azaltma kabiliyeti ve sınırları yazılı olarak verilecek. |
| **Opsiyon P3: Grid-forming** | Grid-forming evirici kontrolü: sentetik atalet ve zayıf şebekede gerilim tutma. Referans projeler istenir. |

> Not: Opsiyonların değeri, santralden istenen harmonik açma kayıtları ve güç kalitesi ölçümleriyle (Veri Talebi E1–E5) değerlendirilecek. Opsiyon seçilmezse temel PCS yine bağışıklık şartını karşılamalıdır.

## 3. Garantiler (zorunlu)

1. **Kapasite garantisi.** İki seçenek de fiyatlanacak:
   - **(a)** 10 yıl boyunca bağlantı noktasında ölçülen toplam enerji ≥ 41,7 MWh, yani 30 MW primer belgesinin korunması. Bunu sağlamak için ek modül (augmentation) teklif verenin sorumluluğundadır.
   - **(b)** Ek modülsüz; 10. yıl sonunda ≥ %70 (≥ 31,5 MWh). Bu seçenekte ek modül birim fiyatı (USD/kWh) 10 yıl için sabit verilecek.
   - Her iki seçenekte yıllık 365 tam çevrim eşdeğerine kadar geçerli.
2. **Kullanılabilirlik garantisi.** Yıllık ≥ %97. Altında kalan her puan için cezai şart, en az yan hizmet kaybı kadar. Teslim edilemeyen rezervde ödeme yapılmaz ve kapasite bedelinin %25'i ceza olarak uygulanır (Yan Hizmetler Yön. md. 30).
3. **Performans garantisi.** Çevrim verimi, yardımcı tüketim, tepki süresi ve güç kalitesi bağışıklığı.
4. **Hizmet.** 10 yıllık bakım sözleşmesi (LTSA), ayrı fiyatlı. Uzaktan izleme ve yedek parça stoku dahil.
5. **Teslim.** Siparişten itibaren en geç **12 ay** içinde ticari işletme, TEİAŞ testleri dahil. Gecikme cezası günlük olarak belirlenecek (her ay gecikmenin işverene maliyeti ≈25 M TL).

## 4. Fiyat tablosu (teklif veren dolduracak)

Fiyatlar USD ve KDV hariç verilecek. Teslim şekli DAP Aliağa.

| Kalem | Birim | Tutar (USD) |
|---|---|---|
| DC bloklar (hücre, raf, BMS, konteyner) | USD/kWh | |
| PCS (30 MW / temel) | USD/kW | |
| OG trafo ve hücreler | götürü | |
| Şebeke bağlantısı: 34,5 kV fider, kablo, koruma | götürü | |
| Şebeke bağlantısı alternatifi: ayrı trafo | götürü | |
| EMS, SCADA, TEİAŞ AGC entegrasyonu | götürü | |
| İnşaat, temel, kablo kanalları, montaj | götürü | |
| Yangın algılama ve söndürme | götürü | |
| Devreye alma, kapasite testi, TEİAŞ testleri | götürü | |
| Nakliye ve sigorta | götürü | |
| **Toplam anahtar teslim (temel)** | | |
| Opsiyon P1: 36 MVA PCS ve STATCOM modu (fark) | götürü | |
| Opsiyon P2: aktif harmonik filtre (fark) | götürü | |
| Opsiyon P3: grid-forming (fark) | götürü | |
| Alternatif: 50 MWh (fark) | götürü | |
| Kapasite garantisi (a): ek modül dahil (fark) | götürü | |
| Ek modül birim fiyatı, seçenek (b) | USD/kWh | |
| LTSA | USD/yıl | |

**Gümrük ve vergiler:**
- LFP hücrelerdeki %30 ilave gümrük vergisinin sıfır uygulaması 31.12.2026'da bitiyor (CB Kararı 11508, GTİP 8507.60.00.00.21). Bu yüzden iki fiyat istenir:
  - (i) 2027 tarifesiyle, ilave vergi dahil;
  - (ii) yatırım teşvik belgesiyle gümrük muafiyetli.
- Çin'in ihracat KDV iadesi 1.1.2027'de kalkıyor. Hücre fiyatının geçerlilik süresi ve endeks maddesi (LFP hücre fiyat endeksi) açıkça belirtilecek.

## 5. Teklifte istenen belgeler

- Benzer referanslar: primer frekans hizmeti veren projeler. Türkiye'de TEİAŞ testini geçmiş projeler öncelikli.
- Hücre ve konteyner sertifikaları: IEC 62619, IEC 62933, UL 9540A test raporu.
- PCS'in güç kalitesi bağışıklık test raporları; harmonik emisyon ve aktif filtre performans verisi.
- Tek hat şeması (her iki bağlantı alternatifi) ve yerleşim planı (≈2.000 m²).
- İş programı (Gantt). TEİAŞ test takvimi ayrıca gösterilecek.
- Garanti, LTSA ve kullanılabilirlik cezası taslak metinleri.

## 6. Değerlendirme

| Ölçüt | Ağırlık |
|---|---|
| Toplam fiyat (anahtar teslim + 10 yıl LTSA + kapasite garantisi) | %40 |
| Garantiler (kapasite, kullanılabilirlik, güç kalitesi bağışıklığı) | %20 |
| Referans ve primer frekans / TEİAŞ deneyimi | %15 |
| Teslim süresi | %15 |
| PCS ve güç kalitesi kabiliyeti (P1–P3) | %10 |

---

**İç not (teklif verenlere gönderilmez):**
- Yatırım modeli bağlantı ve inşaat hariç anahtar teslim için **≈9,4 M USD** varsayıyor.
- Bağlantı, inşaat ve yangın dahil gerçekçi hedef **≤ 11,7 M USD**. Beklenmeyen gider ayrı tutulur (bkz. 07_Maliyet_Kontrolu.md).
- Gecikmenin maliyeti ayda ≈25 M TL. Teslim süresi fiyat kadar önemli.

*Not: Bu taslak teklif toplamak içindir. Bağlayıcı sözleşme şartları hukuk birimiyle ayrıca hazırlanır.*
