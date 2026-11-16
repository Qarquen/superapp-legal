# Fizibil kılan 4 adım: nereden, kimden

*16 Kasım 2026. Linkler arama sonuçlarından; resmî metinler ilgili kurumun sitesinden teyit edilmeli.*

## 1. Primer fiyatını teyit et (Göktepe sonrası, Haziran–Ekim 2026)

- EPİAŞ Şeffaflık Platformu → Piyasalar → Yan Hizmetler: PFK fiyat, SFK fiyat, primer/sekonder rezerv miktarı (saatlik, Excel indirilebilir)
  - https://seffaflik.epias.com.tr/transparency/piyasalar/yan-hizmetler/pfk-kapasite-bedeli.xhtml
  - https://seffaflik.epias.com.tr/transparency/piyasalar/yan-hizmetler/primer-frekans-rezerv-miktari.xhtml
- Kodla indirmek: `eptr2` Python paketi (https://pypi.org/project/eptr2/), çağrı adları `anc-pfk`, `anc-sfk`, `anc-pf-qty`, `anc-sf-qty`. Hazır betik: `analiz/pfk_indir.py` (EPİAŞ kullanıcı kaydı gerekir).
- EPİAŞ haftalık/aylık rapor arşivi: https://www.epias.com.tr (Yayınlar → Raporlar). Son bulunan: 18. hafta 2026 (primer 4.728, sekonder 3.362 TL/MW).
- Günlük bülten örneği (23.06.2026, saatlik PFK/SFK): https://www.epias.com.tr/wp-content/uploads/2026/06/epias-bulten-23.06.2026.pdf
- **Karar kuralı:** Haziran–Ekim 2026 primer ortalaması ≥ 560 TL/MW-saat → proje 5 yılın altında.

## 2. Santral verisini al (iç kaynak + mevzuat)

İşletmeden istenecekler: teknik minimum yük, TEİAŞ onaylı sekonder bandı ve yük alma hızı (MW/dk), bugünkü primer/sekonder anlaşması ve faturaları, son 12 ay KGÜP ve dengesizlik kayıtları.

- Yan Hizmetler Yönetmeliği (konsolide): https://www.lexpera.com.tr/mevzuat/yonetmelikler/elektrik-piyasasi-yan-hizmetler-yonetmeligi-1
- 9 Nisan 2026 değişikliği (performans testleri ve sertifikalar 1 Eylül 2026’dan itibaren TEİAŞ’ta): https://www.alomaliye.com/2026/04/09/elektrik-piyasasi-yan-hizmetler-yonetmeliginde-degisiklik-09-04-2026/
- 19 Ekim 2026 değişikliği (metin): https://www.alomaliye.com/wp-content/uploads/2017/11/elektrik-piyasasi-yan-19-10-2026.pdf
- TEİAŞ Yan Hizmetler sayfası: https://www.teias.gov.tr/yan-hizmetler
- TEİAŞ yan hizmet anlaşmaları duyurusu (Nisan 2025): https://www.teias.gov.tr/duyurular/yan-hizmet-anlasmalari-hakkinda-duyuru-nisan-2025

## 3. Üç teklif al (20 MW / 40 MWh, anahtar teslim, kapasite garantili)

Türkiye’de iş yapmış / yerli adaylar:
- Aksa BESS (Aksa + EVE ortaklığı, 172 MWh sözleşme): https://www.aksa.com.tr/tr/medya/haberler/aksa-bess-turkiyede-enerji-depolama-alaninda-yeni-bir-donem-baslatiyor/231
- Maxxen (Kontek grubu, Aydın’da batarya fabrikası): https://www.maxxen.com/tr/industrial-energy-storage-turkish-factories-2026
- iNOVAT (Göktepe 108 MW projesinin enerji yönetim sistemi): https://www.electricityturkey.com/haber/turkiyede-enerji-depolamada-yeni-donem-ilk-primer-frekans-kontrolu-uygulamasi-devreye-alindi
- Global ENCO / StorageX Energy (EPC + depolama): https://yesilhaber.net/turkiye-enerji-depolama-ekosistemi-2026/
- Sektör listesi için EDSİS (Enerji Depolama Sistemleri Derneği), ESS Summit 2026 ve “Türkiye Depolama Haritası”: https://www.enerjibulteni.com/2026/10/09/ess-summit-2026-da-turkiyenin-enerji-depolama-haritasi-tanitildi/

Teklif şartnamesine yazılacaklar: 20 MW / 40 MWh (kullanılabilir ≥ 36 MWh), primer frekans uyumlu PCS ve EMS, 10 yıl kapasite garantisi (≥ %80), TEİAŞ testine kadar devreye alma, yangın algılama-söndürme, 370 MW güç sınırlayıcı.

Fiyat kıyası: BNEF Aralık 2025 anahtar teslim 117 USD/kWh, Ember 125 USD/kWh (bizim tahmin ~180).

## 4. Lisansı netleştir (EPDK)

- Elektrik Piyasasında Depolama Faaliyetleri Yönetmeliği: https://www.lexpera.com.tr/mevzuat/yonetmelikler/elektrik-piyasasinda-depolama-faaliyetleri-yonetmeligi-2
- Lisans Yönetmeliği 2023 değişikliği (lisanslı santrale bütünleşik depolama için tadil yolu, saha içinde kalma şartı): https://www.alomaliye.com/2023/10/15/elektrik-piyasasi-lisans-yonetmeliginde-degisiklik-14-10-2023/amp/
- Her depolama tesisi için ayrı lisans tadili (özet): https://gonen.com.tr/wp-content/uploads/2024/02/GLO_Elektrik-Piyasasi-Lisans-Yonetmeliginde-Degisiklik.pdf
- 19 Ekim 2026 Lisans Yönetmeliği değişikliği (haber): https://www.foreks.com/haber/detay/6ad53fc258b1b941c208c599/PICNEWS/tr/epdk-depolamali-elektrik-uretim-tesislerinde-lisans-kurallarini-degistirdi-19-10-26/
- 19 Ekim 2026 değişikliğinin metni (Lexpera): https://www.lexpera.com.tr/resmi-gazete/metin/elektrik-piyasasi-lisans-yonetmeliginde-degisiklik-yapilmasina-dair-yonetmelik-33122
- 2026 EPDK düzenlemeleri rehberi (hukuk bürosu): https://www.ffkpartnerhukuk.com.tr/2026-epdk-duzenlemeleri-rehberi-guncel-mevzuat-degisiklikleri-elektrik-piyasasi-ve-enerji-hukuku/

EPDK’ya yazılı olarak sorulacaklar: (1) 350 MW termik santrale bütünleşik 20 MW / 40 MWh depolama lisans tadiliyle mi eklenir? (2) Toplam çıkış 370 MW’ı aşmayacak şekilde yazılımla sınırlanırsa bağlantı anlaşması değişir mi? (3) Şarj enerjisine sistem kullanım bedeli uygulanır mı? (4) Santral durursa depolama ünitesinin lisans durumu ne olur?

## Ek: Teşvik belgesi

- Başvuru E-TUYS üzerinden (e-imza veya mali mühür gerekir), Sanayi ve Teknoloji Bakanlığı: https://www.yatirimadestek.gov.tr
- E-TUYS süreci özeti: https://alomaliye.com/2020/10/16/yatirim-tesvik-belgesi-islemlerinin-elektronik-ortamda/
