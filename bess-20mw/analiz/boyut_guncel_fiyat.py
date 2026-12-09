"""Gerçek 2026 yan hizmet fiyatlarıyla (EPİAŞ bültenleri) boyut karşılaştırması. Çalıştır: python boyut_guncel_fiyat.py <PTF csv>"""
import sys, json

from bess_analiz import ptf_yukle, coz, VARSAYIMLAR as V
p = ptf_yukle([sys.argv[1]]).iloc[-8760:].values
V2 = {**V, "sfk_guvenlik": 1.0}
def hesap(mw, mwh, lim, **fk):
    ref = coz(p, V2, 0, 0, baglanti_limit_mw=lim, **fk)
    r = coz(p, V2, mw, mwh * 0.9, baglanti_limit_mw=lim, **fk)
    yat = (mwh*1000*V["enerji_usd_kwh"] + mw*1000*V["guc_usd_kw"]) * V["kur"] / 1e6
    gid = yat*V["bakim_orani"] + V["sistem_gideri_mtl"]
    k = r["portfoy_net_mtl"] + r["batarya_gideri_mtl"] - gid - ref["portfoy_net_mtl"]
    return yat, k, ref["santral_sekonder_mtl"], r
FIY = {"Eyl-Kas 2026 (925/2.800)": dict(pfk_fiyat=925, sfk_fiyat=2800),
       "Kasım (866/2.750)": dict(pfk_fiyat=866, sfk_fiyat=2750),
       "Aralık ilk hafta (730/1.770)": dict(pfk_fiyat=730, sfk_fiyat=1770),
       "Primer 500, sekonder 2.800": dict(pfk_fiyat=500, sfk_fiyat=2800),
       "Primer 500, sekonder 2.000": dict(pfk_fiyat=500, sfk_fiyat=2000)}
for lim, lad in [(370, "brüt"), (392, "net")]:
    for fad, fk in FIY.items():
        for mw, mwh in [(20,40),(30,45),(30,60),(30,120),(30,240)]:
            yat, k, ssek, r = hesap(mw, mwh, lim, **fk)
            print(f"{lad:4s} {fad:30s} {mw}/{mwh:<4d} yatırım {yat:6.0f} katkı {k:6.1f} geri {yat/k if k>0 else float('nan'):5.2f}  primer {r['primer_mtl']:6.1f} bat.sek {r['batarya_sekonder_mtl']:6.1f} | santral sek (tek başına) {ssek:6.1f}", flush=True)
