# Aliağa 20 MW / 40 MWh Batarya Projesi — Proje Planı

*İzdemir Enerji, Aliağa · Aralık 2026 · Ön fizibilite aşaması*

## 1. Proje tanımı

| | |
|---|---|
| **Ne** | 350 MW ithal kömür santralinin sahasına, mevcut bağlantıyı kullanan 20 MW / 40 MWh lityum (LFP) batarya |
| **Neden** | Bağlantı sınırı 370 MW, santral 350 MW: aradaki 20 MW boş. Batarya burada primer frekans satar. |
| **İş bölümü** | Batarya primer frekans tutar, santral sekonder frekans tutar. Toplam çıkış hiçbir saatte 370 MW’ı aşmaz. |
| **Yatırım** | 360 milyon TL (7,2 milyon USD, kur 50; tahmin, teklif değil) |
| **Getiri** | Batarya yılda ≈226 M TL net; vergi öncesi geri ödeme 1,6 yıl, vergi sonrası 2,0 yıl |
| **Santral ek kazancı** | Sekonderden yatırımsız ≈92 M TL/yıl (gerçekçi tahminle; kusursuz bilgiyle 129) |

## 2. Hedefler ve başarı ölçütleri

1. Batarya vergi sonrası **5 yıldan kısa** sürede kendini ödesin. Bugünkü hesap 2,0 yıl, en kötü senaryo 3,6 yıl.
2. Net bugünkü değer (%10 reel iskonto) **sıfırın üstünde** olsun. Dört fiyat yolunun dördünde de pozitif: 173–852 M TL.
3. Batarya, TEİAŞ primer testini geçip **sipariş tarihinden itibaren 12 ay içinde** işletmeye girsin.

## 3. Karar kapıları

Her kapıda “devam / dur” kararı verilir. Bir kapı geçilmeden sonrakine para harcanmaz.

| Kapı | Ne zaman | Geçme şartı |
|---|---|---|
| **K1 · Veri** | 30. gün | Haziran–Kasım 2026 primer ortalaması ≥ 560 TL/MW-saat. Santralin primer/sekonder durumu öğrenildi. |
| **K2 · Teklif ve lisans** | 60. gün | En az 3 teklif ve en iyisi ≤ 7,2 M USD. EPDK’dan olumlu ya da engelsiz görüş. |
| **K3 · Yatırım kararı** | 90. gün | Güncel teklif ve fiyatla vergi sonrası geri ödeme < 5 yıl. Yönetim onayı. |
| **K4 · Kabul** | Sipariş + 10–12 ay | Kapasite testi (≥ 36 MWh kullanılabilir), TEİAŞ primer testi, sigorta. |

## 4. İş paketleri ve takvim

| # | İş paketi | Sorumlu | Süre | Çıktı |
|---|---|---|---|---|
| İP1 | Fiyat verisi (EPİAŞ PFK/SFK serisi) | Proje ekibi | 0–15. gün | `analiz/pfk_indir.py` ile indirilen seri, modelin güncel çalıştırması |
| İP2 | Santral verisi | Santral işletme | 0–30. gün | `04_Santral_Veri_Talebi.md` cevapları |
| İP3 | Tedarikçi teklifleri | Satın alma | 15–60. gün | `02_Teklif_Sartnamesi.md` ile 3+ teklif, karşılaştırma tablosu |
| İP4 | Lisans ve bağlantı | Hukuk / mevzuat | 15–60. gün | `03_EPDK_Gorus_Talebi.md` yazısı, EPDK cevabı, TEİAŞ bağlantı görüşü |
| İP5 | Teşvik belgesi | Mali işler | 30–75. gün | E-TUYS başvurusu (gümrük muafiyeti ≈57 M TL) |
| İP6 | Finansman | Finans | 30–90. gün | Banka görüşmesi (USD kredi ile kur riskini eşleştirme) |
| İP7 | Yatırım kararı | Yönetim | 90. gün | Güncel finansal model ile karar |
| İP8 | Kurulum | EPC yüklenicisi | Sipariş + 6–9 ay | Konteynerler, PCS, trafo, EMS, yangın sistemi |
| İP9 | Devreye alma ve testler | EPC + TEİAŞ | Sipariş + 9–12 ay | Kapasite testi, TEİAŞ primer sertifikası |
| İP10 | Ticari işletme | Piyasa masası | İşletmeden itibaren | Günlük plan (`analiz/gunluk_plan.py`), aylık performans raporu |

## 5. Bütçe (tahmin)

| Kalem | USD | M TL (kur 50) |
|---|---|---|
| Enerji tarafı: LFP konteyner, BMS, HVAC, yangın (95 USD/kWh × 40 MWh) | 3,80 M | 190 |
| Güç tarafı: PCS, trafo, EPC, EMS-SCADA, devreye alma (170 USD/kW × 20 MW) | 3,40 M | 170 |
| **Toplam** | **7,20 M** | **360** |
| İşletme gideri: bakım (yatırımın %4’ü) + sistem kullanımı | | 19,4 / yıl |

Piyasa kıyası: BNEF Aralık 2025 anahtar teslim ortalaması 117 USD/kWh, Ember 125 USD/kWh. Bizim tahmin ≈180 USD/kWh, yani temkinli.

## 6. Belgeler

| Dosya | Ne işe yarar |
|---|---|
| `01_Finansal_Model.xlsx` | 12 yıllık vergi sonrası nakit akışı, net bugünkü değer, iç verim oranı, kâr sistemleri |
| `02_Teklif_Sartnamesi.md` | Tedarikçilere gönderilecek teknik şartname |
| `03_EPDK_Gorus_Talebi.md` | EPDK’ya yazılı görüş talebi taslağı |
| `04_Santral_Veri_Talebi.md` | Santral işletmesinden istenecek veriler |
| `05_Kar_Sistemleri.md` | Kârı artıracak sistemler ve değerleri |
| `../ADIMLAR_KAYNAKLAR.md` | Her adım için resmî kaynak linkleri |
| `../analiz/` | Python modeli, kontrol, günlük plan ve kâr sistemi hesapları |

## 7. Riskler (özet)

| Risk | Etki | Önlem |
|---|---|---|
| Yeni bataryalar primer fiyatını düşürür (Göktepe 108 MW, Haziran 2026) | Yüksek | Hızlı geri ödeme; primer düşerse sekondere/al-sata geçiş; K1 kapısı |
| Lisans yolu belirsiz | Yüksek | Sipariş öncesi EPDK yazılı görüşü (K2) |
| 370 MW sınırı aşılır | Yüksek | EMS’de otomatik güç sınırlayıcı (şartnamede zorunlu) |
| Santral sekonder kazancı tahmine bağlı | Orta | Gün öncesi fiyat netleşince teklif; geriye dönük testte %71 yakalama |
| Kur, maliyet | Orta | USD kredi; 3+ teklif. Kur 62’de bile 2,0 yıl |
| Yangın / sigorta | Yüksek | NFPA 855 / IEC 62933 uyumu, konteynerler arası mesafe, söndürme |
