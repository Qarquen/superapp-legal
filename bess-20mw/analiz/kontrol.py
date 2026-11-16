"""Baştan sona kontrol: veri doğrulama, ana rakamların bağımsız sağlaması, stres senaryoları.
Çalıştır:  python kontrol.py <PTF csv yolu>"""
import sys, json
import numpy as np
from bess_analiz import ptf_yukle, coz, esik_bul, VARSAYIMLAR as V

s = ptf_yukle([sys.argv[1]]).iloc[-8760:]
p = s.values
out = {}

# 1) Veri
tem = s[(s.index >= "2025-07-01") & (s.index < "2025-08-01")].mean()
out["veri"] = {"saat": len(p), "ilk": str(s.index[0]), "son": str(s.index[-1]), "ort_ptf": round(float(p.mean()), 1),
               "temmuz_2025_ort": round(float(tem), 2), "temmuz_beklenen": 2965.16, "eksik": int(np.isnan(p).sum())}

def senaryo(mw, mwh, **kw):
    sfk = kw.get("sfk_fiyat", V["sfk_fiyat"])
    ortak = {k: v for k, v in kw.items() if k in ("sfk_fiyat", "santral_min_mw")}
    ref = coz(p, V, 0, 0, **ortak)
    r = coz(p, V, mw, mwh, **kw)
    katki = r["portfoy_net_mtl"] - ref["portfoy_net_mtl"]
    return {"yatirim": round(r["yatirim_mtl"], 1), "katki": round(katki, 1), "geri_odeme": round(r["yatirim_mtl"] / katki, 2),
            "santral_net": round(ref["portfoy_net_mtl"], 1), "primer_mw": round(r["ort_primer_mw"], 1),
            "primer_gelir": round(r["primer_mtl"], 1), "gider": round(r["batarya_gideri_mtl"], 1)}

S = {
 "ana_20_40": senaryo(20, 40),
 "fiyat_2025_ort": senaryo(20, 40, pfk_fiyat=1050, sfk_fiyat=1450),
 "primer_669": senaryo(20, 40, pfk_fiyat=669),
 "kur_62": senaryo(20, 40, kur=62),
 "maliyet_arti_20": senaryo(20, 40, enerji_usd_kwh=95 * 1.2, guc_usd_kw=170 * 1.2),
 "stres_uclu": senaryo(20, 40, pfk_fiyat=1000, sfk_fiyat=1450, kur=62, enerji_usd_kwh=95 * 1.2, guc_usd_kw=170 * 1.2),
 "kucuk_10_20": senaryo(10, 20),
 "ucuz_batarya_eksi_20": senaryo(20, 40, enerji_usd_kwh=95 * 0.8, guc_usd_kw=170 * 0.8),
 "santral_min_200": senaryo(20, 40, santral_min_mw=200),
}
out["senaryolar"] = S

# 2) Bağımsız el hesabı (LP kullanmadan)
brut = 20 * 6500 * 1879 / 1e6
yat = (40 * 1000 * 95 + 20 * 1000 * 170) * 50 / 1e6
gider = yat * 0.04 + 5
out["el_hesabi"] = {"yatirim": yat, "primer_brut": round(brut, 1), "gider": round(gider, 1), "net": round(brut - gider, 1),
                    "geri_odeme": round(yat / (brut - gider), 2), "lp_katki": S["ana_20_40"]["katki"],
                    "fark_yuzde": round(100 * (S["ana_20_40"]["katki"] - (brut - gider)) / (brut - gider), 1)}

# 3) Santral sekonder sağlaması: saat saat, LP'siz üst sınır (blok kısıtı yok)
mc, bant, av, f = V["santral_mc"], 50, V["kullanilabilirlik"], V["sfk_fiyat"]
kazanc = np.maximum(bant * f * av - bant * np.abs(p - mc), 0).sum() / 1e6
out["santral_saglama"] = {"saatlik_ust_sinir": round(float(kazanc), 1), "lp_4saat_blok": S["ana_20_40"]["santral_net"]}

# 4) Fiyat düşüş yolu (yıl yıl), 360 M TL
def yol(fiyatlar):
    kalan, yil = 360.0, 0.0
    for pf in fiyatlar:
        k = senaryo(20, 40, pfk_fiyat=pf)["katki"]
        if k >= kalan: return round(yil + kalan / k, 2)
        kalan -= k; yil += 1
    return None
out["dusus_yollari"] = {"1879_1000_500": yol([1879, 1000] + [500] * 8), "1000_500": yol([1000] + [500] * 9), "hep_500": yol([500] * 10)}

# 5) Eşik
out["esik_5_yil"] = round(esik_bul(p, V), 0)

json.dump(out, open("kontrol_sonuclari.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
