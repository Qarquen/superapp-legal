"""
Santral bugün primer (PFK) ve sekonder (SFK) veriyor. Soru: bu yükü bataryaya devredip santralin
satılabilir kapasitesini artırırsak (AES Angamos modeli) ne kazanırız?

Model (HiGHS MIP, 8.760 saat):
- Santral: g + primer + sekonder <= Gmax, g - primer - sekonder >= Gmin.
  Santral primeri en fazla `santral_pfk_max` MW.
- Batarya: aynı 4 saatlik blokta ya primer ya sekonder verir (TEİAŞ Teknik Kriterler md. 10(3)), ikisini birden değil.
  Primer: enerji/rezerv >= 1,25. Sekonder: saat başına 2x rezerv enerji, 4 saatlik blokta 8 MWh/MW.
  Doluluğun %90'ı kullanılabilir.
- Bağlantı: santral + batarya, tüm yukarı yedekler dahil <= sınır.
- Primer yükümlülüğü (kurulu gücün %5'i = 17,5 MW) her saat santral ya da batarya tarafından tutulur (devir, md. 17).
- Referans = bugünkü durum: aynı santral, bataryasız; 17,5 MW primeri kendisi tutuyor, kalan bantta sekonder veriyor.
Çalıştır: python devir_analizi.py <PTF csv>   Çıktı: devir_sonuclari.json
"""
import json, sys
import highspy
import numpy as np
from bess_analiz import ptf_yukle, VARSAYIMLAR as V


def coz2(p, Pb, mwh, pfk, sfk, lim=370, gmax=350, gmin=250, santral_pfk_max=17.5, yukumluluk=17.5, mc=1500, zaman=180):
    T = 4; n = len(p) // T * T; p = np.asarray(p[:n], float); B = n // T
    E = mwh * 0.9; eta = V["verim"] ** 0.5; av = V["kullanilabilirlik"]; yak = V["alsat_yakalama"]
    asinma = V["enerji_usd_kwh"] * 1000 * V["kur"] / V["cevrim_omru"]
    # kolonlar: g c d s rp rq | rs sp z
    ig, ic, id_, is_, irp, irq = (k * n for k in range(6)); irs = 6 * n; isp = irs + B; iz = isp + B; nv = iz + B
    lo, up, cost = np.zeros(nv), np.zeros(nv), np.zeros(nv)
    lo[ig:ic], up[ig:ic], cost[ig:ic] = gmin, gmax, p - mc
    up[ic:id_], cost[ic:id_] = Pb, -yak * p
    up[id_:is_], cost[id_:is_] = Pb, yak * p - asinma
    up[is_:irp] = E
    up[irp:irq], cost[irp:irq] = Pb, pfk * av
    up[irq:irs], cost[irq:irs] = santral_pfk_max, pfk * av
    up[irs:isp], cost[irs:isp] = Pb, T * sfk * av
    up[isp:iz], cost[isp:iz] = (gmax - gmin) / 2, T * sfk * av
    up[iz:] = 1 if Pb > 0 else 0
    h = highspy.Highs(); h.setOptionValue("output_flag", False); h.setOptionValue("time_limit", float(zaman))
    h.setOptionValue("mip_rel_gap", 0.002); inf = highspy.kHighsInf
    h.addVars(nv, lo, up); h.changeColsCost(nv, np.arange(nv, dtype=np.int32), cost)
    h.changeObjectiveSense(highspy.ObjSense.kMaximize)
    if Pb > 0:
        h.changeColsIntegrality(B, np.arange(iz, nv, dtype=np.int32), np.array([highspy.HighsVarType.kInteger] * B))
    L, U, S, I, A = [], [], [], [], []
    def k(a, b, cols, vals): S.append(len(I)); I.extend(cols); A.extend(vals); L.append(a); U.append(b)
    for t in range(n):
        b = t // T
        if t == 0: k(E / 2, E / 2, [is_, ic, id_], [1, -eta, 1 / eta])
        else: k(0, 0, [is_ + t, is_ + t - 1, ic + t, id_ + t], [1, -1, -eta, 1 / eta])
        k(-inf, gmax, [ig + t, irq + t, isp + b], [1, 1, 1])
        k(gmin, inf, [ig + t, irq + t, isp + b], [1, -1, -1])
        k(-inf, lim, [ig + t, irq + t, isp + b, id_ + t, irp + t, irs + b], [1, 1, 1, 1, 1, 1])
        k(-inf, Pb, [id_ + t, irp + t, irs + b], [1, 1, 1])
        k(-inf, Pb, [ic + t, irp + t, irs + b], [1, 1, 1])
        k(0, inf, [is_ + t, irp + t, irs + b], [1, -0.625, -4])
        k(-inf, E, [is_ + t, irp + t, irs + b], [1, 0.625, 4])
        k(-inf, 0, [irp + t, iz + b], [1, -Pb])            # primer yalnız z=1 bloklarında
        if t % T == 0: k(-inf, Pb, [irs + b, iz + b], [1, Pb])  # sekonder yalnız z=0 bloklarında
        k(yukumluluk, inf, [irq + t, irp + t], [1, 1])       # %5 primer yükümlülüğü: santral ya da batarya tutar
    k(E / 2, E / 2, [is_ + n - 1], [1])
    h.addRows(len(L), np.array(L), np.array(U), len(I), np.array(S, dtype=np.int32), np.array(I, dtype=np.int32), np.array(A))
    h.run()
    x = np.array(h.getSolution().col_value); obj = h.getInfo().objective_function_value
    g, rq, sp, rp, rs = x[ig:ic], x[irq:irs], x[isp:iz], x[irp:irq], x[irs:isp]
    return dict(obj=obj / 1e6, uretim_gwh=g.sum() / 1e3, santral_pfk_mw=rq.mean(), santral_sfk_mw=sp.mean(),
                bat_pfk_mw=rp.mean(), bat_sfk_mw=rs.mean(), durum=h.modelStatusToString(h.getModelStatus()))


if __name__ == "__main__":
    p = ptf_yukle([sys.argv[1]]).iloc[-8760:].values
    FIY = {"Eyl-Kas 2026 (925 / 2.800)": (925, 2800), "Primer 500, sekonder 2.800": (500, 2800),
           "Aralık eğilimi (730 / 1.770)": (730, 1770)}
    BOY = [(30, 45), (30, 120), (30, 240)]
    out = []
    for lim, lad in [(370, "brüt"), (392, "net")]:
        for fad, (pf, sf) in FIY.items():
            ref = coz2(p, 0, 0, pf, sf, lim)
            print(f"\n[{lad} | {fad}] bugün: santral primer {ref['santral_pfk_mw']:.1f} MW, sekonder ±{ref['santral_sfk_mw']:.1f} MW, üretim {ref['uretim_gwh']:.0f} GWh", flush=True)
            for mw, mwh in BOY:
                r = coz2(p, mw, mwh, pf, sf, lim)
                yat = (mwh * 1000 * V["enerji_usd_kwh"] + mw * 1000 * V["guc_usd_kw"]) * V["kur"] / 1e6
                gid = yat * V["bakim_orani"] + V["sistem_gideri_mtl"]
                katki = r["obj"] - ref["obj"] - gid
                o = dict(sinir=lad, fiyat=fad, boyut=f"{mw}/{mwh}", yatirim=round(yat), katki=round(katki, 1),
                         geri=round(yat / katki, 2) if katki > 0 else None,
                         ek_uretim_gwh=round(r["uretim_gwh"] - ref["uretim_gwh"], 1),
                         santral_pfk_once=round(ref["santral_pfk_mw"], 1), santral_pfk_sonra=round(r["santral_pfk_mw"], 1),
                         santral_sfk_once=round(ref["santral_sfk_mw"], 1), santral_sfk_sonra=round(r["santral_sfk_mw"], 1),
                         bat_pfk=round(r["bat_pfk_mw"], 1), bat_sfk=round(r["bat_sfk_mw"], 1), durum=r["durum"])
                out.append(o)
                print(f"  {o['boyut']:7s} yatırım {o['yatirim']:5d}  katkı {o['katki']:6.1f}  geri {o['geri']}  ek üretim {o['ek_uretim_gwh']} GWh  "
                      f"santral primer {o['santral_pfk_once']}→{o['santral_pfk_sonra']}  sekonder {o['santral_sfk_once']}→{o['santral_sfk_sonra']}  "
                      f"batarya primer {o['bat_pfk']} / sekonder {o['bat_sfk']}  [{o['durum']}]", flush=True)
    json.dump(out, open("devir_sonuclari.json", "w"), ensure_ascii=False, indent=1)
