# 07 – Maliyet Analizi Kontrolü (30 MW / 45 MWh, devir senaryosu)

Tarih: 14.12.2026. Durum: tahminler kontrol edildi, teklif yok.

## 1. Modelde ne var

| Kalem | Model değeri | Not |
|---|---|---|
| Enerji (kWh) | 95 USD/kWh | Tahmin |
| Güç (kW) | 170 USD/kW | Tahmin |
| Toplam yatırım | 9,375 M USD ≈ 469 M TL (kur 50) | ≈208 USD/kWh |
| Bakım (O&M) | Yatırımın %4'ü/yıl ≈ 18,8 M TL | |
| Sistem kullanım + dengesizlik | 5 M TL/yıl | |
| Çevrim verimi | %88 | Enerji dengesinde var |
| Aşınma | Deşarj başına (6.000 çevrim) | Var |

**Piyasayla karşılaştırma:**

- BNEF 2025 anahtar teslim ortalaması 117 USD/kWh: 2 saatlik 124, 4 saatlik 110. Çin 73, Avrupa 177, ABD 219 USD/kWh.
- Ember'e göre ABD/Çin dışında her şey dahil ≈125 USD/kWh.
- 1,5 saatlik sistemde kWh başına fiyat yükselir, çünkü güç elektroniği az enerjiye bölünür. Bu yüzden 208 USD/kWh **makul**. Ama içinde bağlantı, inşaat ve beklenmeyen gider **yok**.

## 2. Eksik ya da belirsiz kalemler

| # | Kalem | Modelde | Tahmini etki | Kimden öğrenilir |
|---|---|---|---|---|
| 1 | Şebeke bağlantısı | Yok | Santral 34,5 kV barası/trafosu kullanılırsa ≈0,8–1,5 M USD. Yeni trafo + 380 kV fider gerekirse ≈3–5 M USD | Santral elektrik, TEİAŞ |
| 2 | İnşaat, yangın, SCADA/AGC arayüzü, TEİAŞ testleri, mühendislik | Yok | ≈0,8–1,5 M USD | EPC teklifi |
| 3 | Beklenmeyen gider | Yok | %10 ≈ 1 M USD | – |
| 4 | Gümrük | Yok | LFP hücrede %30 ilave vergi **31.12.2026'ya kadar %0** (CB Kararı 11508). Uzatma haberi yok. Geç teslimde ≈+0,8 M USD | Gümrük müşaviri, tedarikçi |
| 5 | Çin ihracat KDV iadesi | Yok | 1.1.2027'de tamamen kalkıyor. Hücrede ≈%2–4 artış bekleniyor | Tedarikçi |
| 6 | KDV / teşvik belgesi | Yok | KDV iade edilir, ama nakit bağlar. Teşvik belgesiyle gümrük muafiyeti ve KDV istisnası olabilir | Mali müşavir, Sanayi Bakanlığı |
| 7 | Kapasite kaybı | Yok | Model ≈20 MW primer satıyor. 45 MWh, %65 kapasiteye kadar bunu taşır. **Ama** TEİAŞ'ın "≥30 MW" şartı belgelenen rezerv için de aranıyorsa ilk yıllarda ek modül gerekir | TEİAŞ (soru), tedarikçi garantisi |
| 8 | Yardımcı tüketim (klima, soğutma) | Yok | ≈0,5 GWh/yıl ≈ 1–1,5 M TL/yıl | Tedarikçi veri sayfası |
| 9 | Sigorta | Yok | Yatırımın %0,3–0,5'i ≈ 2–3 M TL/yıl | Sigortacı |
| 10 | O&M / LTSA | %4 | Piyasada genelde %1,5–2,5 + garanti. Muhtemelen **ihtiyatlı** | 3 teklif |
| 11 | Santral tarafı: daha çok sekonder | Yok | Daha çok yük değişimi demek: aşınma, kısmi yükte ısı oranı. Bilinmiyor; santral kazancının %10–20'si varsayıldı (≈20–40 M TL/yıl) | Santral bakım ve işletme |
| 12 | Ceza | Yok | Teslim edilemeyen saatte ödeme yok + %25 ceza. %97 kullanılabilirlikle ≈1–3 M TL/yıl | – |
| 13 | Vergi | Yok | Kurumlar vergisi %25, 10 yıl amortisman | – |
| 14 | Kur / finansman | Kur 50 sabit | Yatırım USD, gelir TL. Geri ödeme USD bazında da izlenmeli | Finans |

## 3. Hassasiyet (brüt bağlantı sınırı, mükemmel öngörü)

| Senaryo | Yatırım | Yıllık katkı | Geri ödeme | Vergi sonrası |
|---|---|---|---|---|
| 1. Model | 469 M TL (9,4 M$) | 313,5 M TL | **1,5 yıl** | 1,9 yıl |
| 2. Gerçekçi maliyet¹, bugünkü fiyat | 634 M TL (12,7 M$) | 288 M TL | **2,2 yıl** | 2,7 yıl |
| 3. Gerçekçi maliyet, Aralık fiyatı² | 634 M TL | 198 M TL | **3,2 yıl** | 3,9 yıl |
| 4. Kötü maliyet³, Aralık fiyatı | 844 M TL (16,9 M$) | 176 M TL | **4,8 yıl** | 5,5 yıl |

1. Bağlantı +1,2 M$, inşaat/yangın/SCADA +1,1 M$ ve beklenmeyen +1 M$. Gidere sigorta, yardımcı tüketim ve %10 santral aşınması eklendi.
2. Primer 730, sekonder 1.770 TL/MW-saat.
3. Yeni trafo + 380 kV fider (+4 M$), inşaat +1,5 M$, beklenmeyen +1,2 M$ ve gümrük +0,8 M$. Santral aşınması %20.

**Sonuç:**

- Maliyet tarafındaki belirsizlik geri ödemeyi 1,5 yıldan ≈2–3 yıla çeker. En kötü birleşik durumda ancak 5 yıla dayanır.
- Proje maliyetten çok **Ö2'ye** bağlı: santral sekonder bandının ±50 MW'a çıkıp çıkamayacağı.

## 4. Öğrenilmesi gerekenler

**Tedarikçiden (en az 3 teklif, 30 MW / 45–50 MWh):**

- Ayrıştırılmış fiyat:
  - Hücre ve DC blok (USD/kWh)
  - PCS (USD/kW)
  - Trafo ve OG
  - EMS/SCADA
  - İnşaat ve montaj
  - Devreye alma ve TEİAŞ testleri
- Teslim tarihi ve gümrük durumu: 31.12.2026 öncesi mi, sonrası mı. Fiyat iki durum için ayrı verilmeli.
- Kapasite garantisi:
  - 10 yıl sonunda en az %70–80
  - Ek modül (augmentation) fiyatı
  - Yardımcı tüketim (kW)
  - LTSA fiyatı (USD/yıl)
  - Kullanılabilirlik garantisi

**Santralden:**

- Bağlantı noktası: 34,5 kV barada boş fider var mı? 160/180 MVA trafoda yer var mı?
- Değişken maliyet (TL/MWh).
- Sekonder artışının aşınma ve verim etkisi.
- Mevcut yan hizmet faturaları (Ö1–Ö5).

**TEİAŞ'tan:**

- "≥30 MW" şartı kurulu güç için mi, belgelenen rezerv için mi?
- Santral içi bağlantıda ayrı fider veya trafo isteniyor mu?
- Test maliyeti ve süresi.

**Mali müşavirden:**

- Teşvik belgesi: gümrük muafiyeti ve KDV istisnası.
- Amortisman süresi.
- Finansman.

## 5. VAP hibesi (Enerji Bakanlığı, Verimlilik Artırıcı Proje)

Kaynak: VAP Destek Programı Uygulama Usul ve Esasları (25.11.2024 tarihli eski metni yürürlükten kaldıran güncel metin, Lexpera).

**Ne veriyor:** Proje bedelinin (KDV hariç) en fazla %30'u, ama yıllık üst limitle (md. 7(4)). 2026 üst limiti ≈27,09 M TL (danışman kaynakları; Bakanlık duyurusundan teyit edilmeli). Bizim 470–630 M TL'lik projede bu **≈%4–6** demek: yaklaşık **1 aylık kâr**. Geri ödemeyi 2,2 → ≈2,1 yıla çeker.

**Şartlar (md. 5):** EVDES üyeliği, enerji yöneticisi, bilgi verme yükümlülüğü, **ISO 50001 belgesi**. Ekipman işletme sınırı içinde ve mülkiyeti başvuranda olmalı (md. 6(8)).

**Engeller:**
- Proje "verimsizlik ve kayıpları gidermek" için olmalı (md. 6(1)); tasarruf öncesi/sonrası ölçülür, ödeme için gerçekleşen tasarruf %90'ın üstünde olmalı. Batarya kendi başına enerji tasarrufu yapmaz, kayıp ekler.
- **Yeni tesis kurulumu** ve leasing projeleri kapsam dışı (md. 6(7)). Batarya "yeni tesis" sayılabilir.
- Uygulamasına başlanmış projeye destek yok; **proje başlangıç tarihinden önce kesilen faturaya ödeme yapılmaz** (md. 6(7)a, 15). Bakanlık başvuru dönemlerini kendisi ilan eder.
- Başka kamu desteği alınan ekipmana VAP başvurusu yapılamaz (md. 15(1)). **Yatırım teşvik belgesiyle çakışabilir** (gümrük muafiyeti, KDV istisnası).

**Savunulabilir gerekçe:** Kömür santrali primer rezervi genelde türbin vanalarını kısarak tutar; bu ısı oranını bozar. Primeri bataryaya devredince vanalar açılır, santralin birim yakıt tüketimi düşer. Bu ölçülebilir bir verimlilik artışıdır ve asgari tasarruf eşiği (sanayi/enerji için ≈150 kW) kolayca aşılır. Ama kabul Bakanlık komisyonunun takdirinde (md. 6(7)ı).

**Karar notu:**
- Hibe ≈27 M TL, gecikmenin maliyeti ≈25 M TL/ay. Başvuru, siparişi bir aydan fazla geciktirecekse değmez.
- VAP ile teşvik belgesi arasında seçim gerekebilir. 2027'de LFP'deki %30 ilave gümrük vergisi geri gelirse teşvik belgesinin gümrük muafiyeti (≈40 M TL) VAP'tan büyük olabilir. Mali müşavirle karşılaştırılmalı.

**Santralden öğrenilecek:** ISO 50001 ve enerji yöneticisi var mı? Primer bugün vana kısmayla mı tutuluyor, kaç % ısı oranı kaybı var? EVDES üyeliği var mı?

## Kaynaklar

- BNEF / Ember 2025 BESS fiyatları
- CB Kararı 11508 (RG 11.07.2026), GTİP 8507.60.00.00.21
- Çin Maliye Bakanlığı, 9.1.2026: pil ihracat KDV iadesi 1.4.2026'da %9'dan %6'ya iniyor, 1.1.2027'de sıfırlanıyor
- VAP Destek Programı Hakkında Uygulama Usul ve Esasları (Lexpera metni), md. 5, 6, 7, 15
