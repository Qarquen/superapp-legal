"""
TEİAŞ kriteri (Teknik Kriterler md. 7-8, 03.07.2026 revizyonu sunumu): depolama ancak 30 MW ve üzeri
kurulu güçle primer/sekonder hizmetine katılabilir. Bu betik 30-40 MW seçeneklerini hesaplar.

Varsayımlar:
- Primer: enerji / rezerv >= 1,25; doluluk %5-%95 arası kullanılabilir (TEİAŞ örneği: 100 MWh -> 72 MW).
  Bu yüzden modele kullanılabilir enerji (%90) verilir, yatırım tam MWh üzerinden hesaplanır.
- Sekonder: her saat için rezervin 2 katı enerji, 4 saatlik blokta 8 MWh/MW (sfk_guvenlik = 1,0).
- Bağlantı: 370 MW sınırı brüt üretime uygulanırsa (kötü durum) ve şebekeye verilen nete uygulanırsa
  (iç tüketim ~22 MW, SCADA fotoğrafı: brüt ~352, net ~330) iki durum.
Çalıştır: python boyut_30mw.py <PTF csv>     Çıktı: boyut_30mw_sonuclari.json
"""
import json, sys
from bess_analiz import ptf_yukle, coz, VARSAYIMLAR as V

p = ptf_yukle([sys.argv[1]]).iloc[-8760:].values
V2 = {**V, "sfk_guvenlik": 1.0}
FIYATLAR = {"Bugün (1.879 / 2.000)": {}, "Primer 560": dict(pfk_fiyat=560), "2025 ortalaması (1.050 / 1.450)": dict(pfk_fiyat=1050, sfk_fiyat=1450)}
SINIR = {"370 brüt (kötü durum)": 370, "370 net (iç tüketim 22 MW)": 392}
BOYUT = [(20, 40), (30, 45), (30, 60), (40, 60), (40, 80)]
out = []
for sad, lim in SINIR.items():
    for fad, fk in FIYATLAR.items():
        ref = coz(p, V2, 0, 0, baglanti_limit_mw=lim, **fk)
        for mw, mwh in BOYUT:
            r = coz(p, V2, mw, mwh * 0.9, baglanti_limit_mw=lim, **fk)
            yatirim = (mwh * 1000 * V["enerji_usd_kwh"] + mw * 1000 * V["guc_usd_kw"]) * V["kur"] / 1e6
            gider = yatirim * V["bakim_orani"] + V["sistem_gideri_mtl"]
            katki = r["portfoy_net_mtl"] + r["batarya_gideri_mtl"] - gider - ref["portfoy_net_mtl"]
            out.append(dict(sinir=sad, fiyat=fad, boyut=f"{mw}/{mwh}", teias_uygun=mw >= 30,
                            yatirim_mtl=round(yatirim, 1), katki_mtl=round(float(katki), 1),
                            geri_odeme_yil=round(yatirim / katki, 2) if katki > 0 else None,
                            ort_primer_mw=round(float(r["ort_primer_mw"]), 1),
                            santral_sekonder_degisim_mtl=round(float(r["santral_sekonder_mtl"] - ref["santral_sekonder_mtl"]), 1)))
            o = out[-1]
            print(f"{sad:28s} {fad:32s} {o['boyut']:6s} yatırım {o['yatirim_mtl']:6.0f} katkı {o['katki_mtl']:6.1f} geri {o['geri_odeme_yil']}  ort.primer {o['ort_primer_mw']} MW  santral sek. {o['santral_sekonder_degisim_mtl']}")
json.dump(out, open("boyut_30mw_sonuclari.json", "w"), ensure_ascii=False, indent=1)
