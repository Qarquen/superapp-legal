# Kâr Sistemleri — Projeden En Fazla Kârı Çıkarmak

*Rakamlar Python LP modelinden (`analiz/kar_sistemleri.py`, `analiz/gunluk_plan.py`). Yıllık, milyon TL.*

“Model” sütunu yılın fiyatlarını önceden bilen ideal plandır. “Gerçekçi” sütunu, santral sekonderini gün gün test ettiğimiz basit fiyat tahmininin yakaladığı orana (%71) indirir. Bataryanın geliri fiyat tahminine bağlı değil: testte %100 yakalandı.

## Özet tablo

| Sistem | Yatırım | Model | Gerçekçi | Ne lazım |
|---|---|---|---|---|
| **A. Batarya primer frekans** (20 MW / 40 MWh) | 360 | 226 | **226** | Fiyat serisi, teklif, EPDK |
| **B. Santral sekonder**, bugünkü 50 MW bant | 0 | 129 | **92** | TEİAŞ sekonder sertifikası |
| **Bugünkü plan (A + B)** | **360** | **355** | **318** | |
| C. Santral minimum yükü 250 → 200 MW | 0 | +64 | +46 | Kazan üreticisi onayı |
| D. Santralin primer yükümlülüğünü bataryaya devir | 0 | +29 ile +243 | +29 ile +243 | Santralin bugünkü primer anlaşması |
| E. Rekabetçi ihale (%20 ucuz batarya) | −72 | +3 | +3 | 3+ teklif |
| **Hepsi (temkinli)** | **288** | **452** | **396** | |
| **Hepsi (iyimser, D ödemesizse)** | 288 | 665 | 610 | |

## Sistemler tek tek

### A. Batarya primer frekans — çekirdek iş
Batarya her saat 20 MW’ı primer rezervde tutar; ödeme kapasiteye yapılır. Fiyat tahminine bağlı değildir, bu yüzden en sağlam gelir budur. 40 MWh ömür boyunca 20 MW’ın tamamını satmaya yeter.

### B. Santral sekonder
Santral 250–350 MW aralığında 50 MW’lık bandı sekondere ayırır. Kazanç, hangi 4 saatlik bloklarda bant ayrılacağını doğru seçmeye bağlıdır: ucuz saatlerde santral aşağı yedek için yüksek yükte kalmak zorunda kalır. **Basit tahminle (7 gün önceki fiyat) 127’nin 90’ı yakalanır.** Gün öncesi fiyatlar teklif saatinden önce açıklanıyorsa yakalama %100’e yaklaşır; bu, TEİAŞ’ın teklif takvimiyle teyit edilecek.

### C. Santral esnekliği: minimum yük
Bant = (350 − minimum yük) ÷ 2. Her 25 MW genişleme yılda ≈+64 M TL (model). Yatırım gerektirmez; ama düşük yükte verim kaybı ve aşınma test edilmeden taahhüt edilmemeli.

### D. Primer yükümlülüğünün devri
Şebeke Yönetmeliği her üniteden kurulu gücünün en az %5’i kadar primer kabiliyeti istiyor (350 MW için 17,5 MW). Santral bunu bugün kendisi tutuyorsa yukarıda ve aşağıda 17,5 MW pay bırakmak zorunda. Yan Hizmetler Yönetmeliği yükümlülüğün devrine izin veriyor: batarya üstlenirse santral bu payı geri alır (+243 M TL marj). Ama santral bu primer için bugün ödeme alıyorsa o geliri (≈214 M TL) kaybeder: net +29. **Hangisi olduğunu santralin faturaları söyler (veri talebi B1–B2).**

### E. Rekabetçi ihale
Bizim maliyet tahminimiz (≈180 USD/kWh) piyasa ortalamasının (117–125) üstünde. %20 ucuz teklif yatırımı 72 M TL düşürür, geri ödemeyi 1,6’dan 1,3 yıla indirir.

## İşletme sistemleri (kârı korur)

1. **Günlük plan motoru (EMS’in beyni):** `analiz/gunluk_plan.py` ertesi günün fiyat tahminiyle santral ve bataryanın saatlik planını çıkarır. Kurulumda EMS’ye bu mantık verilecek; iyi fiyat tahmini santral sekonder kazancını 90’dan 127’ye taşır (+37 M TL/yıl).
2. **Esnek mod değiştirme:** Primer fiyatı 560 TL’nin altına inerse batarya otomatik olarak sekondere veya al-sata geçer. Pazar doyduğunda bile geliri korur.
3. **Dengesizlik azaltma:** Santral planından saptığında batarya farkı kapatır. Değeri santralin dengesizlik kayıtlarıyla hesaplanacak (veri talebi C1–C2).
4. **Aylık performans raporu:** Gerçekleşen primer/sekonder gelirleri modelle kıyaslanır; sapma > %10 ise plan gözden geçirilir.

## Değmeyenler (şimdilik)

- **40 MW’a büyümek:** Bugünkü fiyatla ek 20 MW 5,2 yılda döner, çünkü 370 MW sınırında santralin sekonderini yerinden eder. Fiyatlar yüksek kalırsa 2. faz olarak tekrar bakılır.
- **Reaktif güç, harmonik, oturan sistemi toparlama:** Ödeme yok ya da yayımlanmış bedel yok. Batarya bu kabiliyetlere sahip olacak ama gelir olarak sayılmadı.
- **Sadece al-sat:** 20 MW’ın tamamı al-sat yapsa bile işletme giderini karşılamıyor.
