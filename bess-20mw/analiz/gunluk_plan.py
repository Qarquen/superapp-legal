"""Günlük çalışma planı (EMS'in karar motoru) ve geriye dönük test.

İki iş yapar:
1) Yarının saatlik fiyat tahmini verilince santral + bataryanın saat saat planını çıkarır:
   santral üretimi, 4 saatlik bloklarda santral sekonder bandı, batarya primer MW'ı, şarj/deşarj.
2) Geriye dönük test: geçen yılın her günü için planı "bir hafta önceki aynı gün" fiyatlarıyla
   (basit tahmin) yapar, gerçek fiyatlarla değerlendirir ve kusursuz öngörüyle kıyaslar.
   Böylece modeldeki "her şeyi önceden bilme" varsayımının ne kadar iyimser olduğu ölçülür.

Kullanım:
  python gunluk_plan.py <PTF csv> test                 # geriye dönük test (yaklaşık 1-2 dk)
  python gunluk_plan.py <PTF csv> plan 2026-04-20      # o gün için plan (tahmin = 7 gün önceki fiyatlar)
"""
import sys, json
import numpy as np
import pandas as pd
from bess_analiz import ptf_yukle, coz, VARSAYIMLAR as V

MW, MWH = 20, 40


def plan_yap(fiyat24, v=V, mw=MW, mwh=MWH):
    """24 saatlik fiyat tahmininden plan çıkarır (LP)."""
    r = coz(np.asarray(fiyat24, float), v, mw, mwh, vektor=True)
    return r["vektor"]


def gercek_kazanc(vek, p, v=V):
    """Bir planın gerçek fiyatlarla ek kazancı (TL), 'yan hizmetsiz santral' referansına göre.
    Kapasite bedelleri plana göre kesin; enerji ve al-sat gerçek fiyattan."""
    T, av, mc = v["sfk_blok_saat"], v["kullanilabilirlik"], v["santral_mc"]
    asinma = v["enerji_usd_kwh"] * 1000 * v["kur"] / v["cevrim_omru"]
    g, c, d, rp, rs, sp = (vek[k] for k in ("g", "c", "d", "rp", "rs", "sp"))
    enerji = np.sum((p - mc) * g)
    referans = np.sum((p - mc) * np.where(p > mc, v["santral_max_mw"], v["santral_min_mw"]))
    yan = (sp.sum() * T * v["sfk_fiyat"] + rs.sum() * T * v["sfk_fiyat"] + rp.sum() * v["pfk_fiyat"]) * av
    alsat = v["alsat_yakalama"] * np.dot(p, d - c) - asinma * d.sum()
    return enerji - referans + yan + alsat


def gun_gun_test(s, v=V, mw=MW, mwh=MWH):
    gunler = sorted(set(s.index.normalize()))
    satir = []
    for gun in gunler[7:]:
        gercek = s[s.index.normalize() == gun].values
        tahmin = s[s.index.normalize() == gun - pd.Timedelta(days=7)].values
        if len(gercek) != 24 or len(tahmin) != 24:
            continue
        for ad, b_mw, b_mwh in (("portfoy", mw, mwh), ("santral", 0, 0)):
            plan_t = plan_yap(tahmin, v, b_mw, b_mwh)
            plan_k = plan_yap(gercek, v, b_mw, b_mwh)
            satir.append({"gun": gun.date().isoformat(), "kurgu": ad,
                          "tahminle": gercek_kazanc(plan_t, gercek, v) / 1e6,
                          "kusursuz": gercek_kazanc(plan_k, gercek, v) / 1e6})
    df = pd.DataFrame(satir)
    ozet = df.groupby("kurgu")[["tahminle", "kusursuz"]].sum()
    ozet["yakalama"] = ozet["tahminle"] / ozet["kusursuz"]
    return df, ozet


if __name__ == "__main__":
    s = ptf_yukle([sys.argv[1]]).iloc[-8760:]
    if sys.argv[2] == "test":
        df, ozet = gun_gun_test(s)
        gun_sayisi = df["gun"].nunique()
        olcek = 365 / gun_sayisi
        sonuc = {
            "gun_sayisi": int(gun_sayisi),
            "portfoy_kusursuz_yillik": round(ozet.loc["portfoy", "kusursuz"] * olcek, 1),
            "portfoy_tahminle_yillik": round(ozet.loc["portfoy", "tahminle"] * olcek, 1),
            "portfoy_yakalama": round(ozet.loc["portfoy", "yakalama"], 3),
            "santral_kusursuz_yillik": round(ozet.loc["santral", "kusursuz"] * olcek, 1),
            "santral_tahminle_yillik": round(ozet.loc["santral", "tahminle"] * olcek, 1),
            "santral_yakalama": round(ozet.loc["santral", "yakalama"], 3),
            "not": "Yıllık değerler batarya giderinden ÖNCE; tahmin = 7 gün önceki aynı günün fiyatları.",
        }
        b_k = sonuc["portfoy_kusursuz_yillik"] - sonuc["santral_kusursuz_yillik"]
        b_t = sonuc["portfoy_tahminle_yillik"] - sonuc["santral_tahminle_yillik"]
        sonuc["batarya_kusursuz_yillik"] = round(b_k, 1)
        sonuc["batarya_tahminle_yillik"] = round(b_t, 1)
        sonuc["batarya_yakalama"] = round(b_t / b_k, 3)
        json.dump(sonuc, open("gunluk_test_sonuclari.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(json.dumps(sonuc, ensure_ascii=False, indent=1))
    else:
        gun = pd.Timestamp(sys.argv[3])
        tahmin = s[s.index.normalize() == gun - pd.Timedelta(days=7)].values
        vek = plan_yap(tahmin)
        blok = np.repeat(vek["sp"], V["sfk_blok_saat"])
        plan = pd.DataFrame({"saat": range(24), "fiyat_tahmini": tahmin.round(0),
                             "santral_MW": vek["g"].round(1), "santral_sekonder_MW": blok.round(1),
                             "batarya_primer_MW": vek["rp"].round(1),
                             "sarj_MW": vek["c"].round(1), "desarj_MW": vek["d"].round(1)})
        print(plan.to_string(index=False))
        plan.to_csv(f"plan_{gun.date()}.csv", index=False)
        print(f"Kaydedildi: plan_{gun.date()}.csv")
