"""
Batarya boyutu karşılaştırması: 20/40 mı, 20/180 mı?

20 MW / 180 MWh = her MW için 9 MWh -> TEİAŞ sekonder (SFK) kriterini tam karşılar.
20 MW / 40 MWh  = her MW için 2 MWh -> primer (PFK) için yeterli, sekonder için değil.

Çalıştır: python boyut_karsilastirma.py <PTF csv>
Çıktı:    boyut_sonuclari.json
"""
import json, sys
from bess_analiz import ptf_yukle, coz, VARSAYIMLAR as V

p = ptf_yukle([sys.argv[1]]).iloc[-8760:].values
FIYATLAR = {
    "Bugün (primer 1.879, sekonder 2.000)": dict(),
    "Primer 560'a düşer, sekonder kalır": dict(pfk_fiyat=560),
    "Primer 300'e çöker, sekonder kalır": dict(pfk_fiyat=300),
    "İkisi de düşer (560 / 1.112)": dict(pfk_fiyat=560, sfk_fiyat=1112),
    "2025 ortalaması (1.050 / 1.450)": dict(pfk_fiyat=1050, sfk_fiyat=1450),
}
BOYUTLAR = [  # (MW, MWh, enerji USD/kWh)
    (20, 40, 95), (20, 80, 95), (20, 180, 95), (20, 180, 70), (40, 80, 95), (40, 160, 95),
]
out = []
for fad, fk in FIYATLAR.items():
    ref = coz(p, V, 0, 0, **fk)
    for mw, mwh, usd in BOYUTLAR:
        r = coz(p, V, mw, mwh, enerji_usd_kwh=usd, **fk)
        katki = r["portfoy_net_mtl"] - ref["portfoy_net_mtl"]
        out.append(dict(
            fiyat=fad, boyut=f"{mw}/{mwh}", enerji_usd_kwh=usd,
            yatirim_mtl=round(r["yatirim_mtl"], 1), katki_mtl=round(float(katki), 1),
            geri_odeme_yil=round(r["yatirim_mtl"] / katki, 2) if katki > 0 else None,
            primer_mtl=round(float(r["primer_mtl"]), 1), batarya_sekonder_mtl=round(float(r["batarya_sekonder_mtl"]), 1),
            alsat_mtl=round(float(r["alsat_mtl"]), 1),
            santral_sekonder_kaybi_mtl=round(float(r["santral_sekonder_mtl"] - ref["santral_sekonder_mtl"]), 1),
        ))
        print(f"{fad:40s} {mw}/{mwh} @{usd}: yatırım {out[-1]['yatirim_mtl']:7.1f}  katkı {out[-1]['katki_mtl']:6.1f}  geri {out[-1]['geri_odeme_yil']}")
json.dump(out, open("boyut_sonuclari.json", "w"), ensure_ascii=False, indent=1)
