# Proje dosyası — Aliağa 20 MW / 40 MWh Batarya

Okuma sırası:

1. `00_PROJE_PLANI.md` — ne, neden, karar kapıları, iş paketleri, takvim, bütçe, riskler
2. `01_Finansal_Model.xlsx` — 12 yıllık vergi sonrası model; Özet sayfası tek bakışta sonuç
3. `05_Kar_Sistemleri.md` — kârı artıracak sistemler ve değerleri
4. Gönderilecek belgeler:
   - `02_Teklif_Sartnamesi.md` → tedarikçilere
   - `03_EPDK_Gorus_Talebi.md` → hukuk birimi üzerinden EPDK’ya
   - `04_Santral_Veri_Talebi.md` → santral işletmesine

Hesapların kaynağı `../analiz/`:

| Betik | Ne yapar |
|---|---|
| `bess_analiz.py` | Santral + batarya için 8.760 saatlik optimizasyon modeli |
| `kontrol.py` | Veri doğrulama, bağımsız el hesabı, stres senaryoları |
| `kar_sistemleri.py` | Kâr sistemlerinin yıllık değeri |
| `gunluk_plan.py` | Günlük çalışma planı ve geriye dönük test |
| `finansal_model.py` | `01_Finansal_Model.xlsx` dosyasını üretir |
| `pfk_indir.py` | EPİAŞ’tan primer/sekonder fiyat serisini indirir |

Veri: EPİAŞ saatlik PTF, `github.com/oskkee/epias-ptf-data` (25.04.2025–24.04.2026). Örnek:

```
pip install pandas numpy highspy openpyxl
python kar_sistemleri.py Piyasa_Takas_Fiyati-25042025-25042026.csv
python gunluk_plan.py Piyasa_Takas_Fiyati-25042025-25042026.csv test
```
