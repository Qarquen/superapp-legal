"""Kâr sistemleri: her birinin yıllık değerini modelle hesaplar.

Çalıştır: python kar_sistemleri.py <PTF csv>
Çıktı:    kar_sistemleri.json
"""
import sys, json
from bess_analiz import ptf_yukle, coz, VARSAYIMLAR as V

p = ptf_yukle([sys.argv[1]]).iloc[-8760:].values


def santral_mutlak(**kw):
    """Bataryasız santralin yan hizmetli toplam marjı (M TL), referans çıkarılmadan."""
    r = coz(p, V, 0, 0, vektor=True, **kw)
    return r["portfoy_net_mtl"] + r["vektor"]["referans_mtl"]


def batarya_katki(**kw):
    ortak = {k: kw[k] for k in ("sfk_fiyat", "santral_min_mw", "santral_max_mw") if k in kw}
    ref = coz(p, V, 0, 0, **ortak)
    r = coz(p, V, 20, 40, **kw)
    return r["portfoy_net_mtl"] - ref["portfoy_net_mtl"], r["yatirim_mtl"]


out = {}
k0, y0 = batarya_katki()
s0 = coz(p, V, 0, 0)["portfoy_net_mtl"]
out["0_temel"] = {"batarya": round(k0, 1), "santral_sekonder": round(s0, 1), "toplam": round(k0 + s0, 1), "yatirim": y0}

# 1) Santral esnekliği: minimum yük
for mn in (200, 150):
    s = coz(p, V, 0, 0, santral_min_mw=mn)["portfoy_net_mtl"]
    out[f"1_min_yuk_{mn}"] = {"santral_sekonder": round(s, 1), "ek": round(s - s0, 1)}

# 2) Santralin %5 primer yükümlülüğünü bataryaya devretmek.
#    Santral bugün 17,5 MW primeri kendisi tutuyorsa yukarıda ve aşağıda 17,5 MW pay bırakmak zorunda:
#    çalışma aralığı 267,5–332,5 MW'a daralır. Devir bu payı geri verir.
pay = 0.05 * V["santral_max_mw"]
ile = santral_mutlak()
olmadan = santral_mutlak(santral_max_mw=V["santral_max_mw"] - pay, santral_min_mw=V["santral_min_mw"] + pay)
serbest = ile - olmadan                                     # santrale geri dönen enerji + sekonder marjı
santral_pfk_geliri = pay * V["pfk_fiyat"] * V["kullanilabilirlik"] * 8760 / 1e6  # santral o primer için ödeme alıyorsa kaybeder
out["2_primer_devri"] = {"pay_mw": pay, "serbest_kalan_marj": round(serbest, 1),
                         "santralin_kaybettigi_primer_geliri": round(santral_pfk_geliri, 1),
                         "ek_odemeliyse": round(serbest - santral_pfk_geliri, 1),
                         "ek_odemesizse": round(serbest, 1),
                         "not": "Yalnız santral bugün 17,5 MW primeri kendisi tutuyorsa geçerli. Ödemeli ise küçük, ödemesiz zorunluluk ise büyük kazanç."}

# 3) Rekabetçi ihale: batarya %20 ucuz
k3, y3 = batarya_katki(enerji_usd_kwh=95 * 0.8, guc_usd_kw=170 * 0.8)
out["3_ucuz_batarya"] = {"yatirim": round(y3, 1), "batarya": round(k3, 1), "geri_odeme": round(y3 / k3, 2),
                         "yatirim_tasarrufu": round(y0 - y3, 1)}

# 4) Hepsi birlikte: min yük 200 + devir + ucuz batarya
s4 = coz(p, V, 0, 0, santral_min_mw=200)["portfoy_net_mtl"]
dev = out["2_primer_devri"]
out["4_hepsi"] = {"santral_sekonder": round(s4, 1), "batarya": round(k3, 1), "yatirim": round(y3, 1),
                  "toplam_temkinli": round(s4 + dev["ek_odemeliyse"] + k3, 1),
                  "toplam_iyimser": round(s4 + dev["ek_odemesizse"] + k3, 1)}

json.dump(out, open("kar_sistemleri.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
