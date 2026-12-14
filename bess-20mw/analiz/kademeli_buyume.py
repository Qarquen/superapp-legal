"""
Kademeli büyüme: ilk 30/45 kendini öder, sonra kârla batarya eklemeye devam edersek ne olur?

1) Marjinal değer: aynı santral + bağlantı sınırında (brüt 370 MW) 30/45, 60/90, 90/135, 60/180 bataryaların
   yıllık katkısı (devir_analizi.coz2 ile, bataryasız bugünkü santrale göre). Fark = ek kademenin getirisi.
2) Nakit akışı (10 yıl): fiyatlar doyma ile düşerken
   A) yalnız 30/45, B) 30/45 + 2. yılda +30/45 + 4. yılda +30/45, C) 30/45 + 2. yılda +30/135 (uzun süreli).
Çalıştır: python kademeli_buyume.py <PTF csv>   Çıktı: kademeli_sonuclari.json
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from bess_analiz import ptf_yukle, VARSAYIMLAR as V
from devir_analizi import coz2

FIYAT = {"bugun": (925, 2800), "orta": (500, 2000), "doyma": (300, 1770)}
BOY = [(0, 0), (30, 45), (60, 90), (90, 135), (60, 180)]


def yatirim(mw, mwh, indirim=1.0):
    return (mwh * 1000 * V["enerji_usd_kwh"] + mw * 1000 * V["guc_usd_kw"]) * V["kur"] / 1e6 * indirim


def gider(mw, mwh):
    return yatirim(mw, mwh) * V["bakim_orani"] + (V["sistem_gideri_mtl"] if mw else 0)


def is_(arg):
    fad, mw, mwh = arg
    pf, sf = FIYAT[fad]
    r = coz2(P, mw, mwh, pf, sf, 370, zaman=240)
    return fad, mw, mwh, r


def init(p):
    global P
    P = p


if __name__ == "__main__":
    p = ptf_yukle([sys.argv[1]]).iloc[-8760:].values
    isler = [(f, mw, mwh) for f in FIYAT for mw, mwh in BOY]
    sonuc = {}
    with ProcessPoolExecutor(4, initializer=init, initargs=(p,)) as ex:
        for fad, mw, mwh, r in ex.map(is_, isler):
            sonuc[(fad, mw, mwh)] = r
            print(fad, mw, mwh, round(r["obj"], 1), r["durum"], flush=True)

    # yıllık katkı = gelir farkı - işletme gideri (bataryasız santrale göre)
    katki = {}
    for f in FIYAT:
        ref = sonuc[(f, 0, 0)]["obj"]
        for mw, mwh in BOY[1:]:
            katki[(f, mw, mwh)] = sonuc[(f, mw, mwh)]["obj"] - ref - gider(mw, mwh)

    tablo = []
    for f in FIYAT:
        onceki = 0.0
        for mw, mwh in [(30, 45), (60, 90), (90, 135)]:
            k = katki[(f, mw, mwh)]
            ek = k - onceki
            tablo.append(dict(fiyat=f, boyut=f"{mw}/{mwh}", yatirim=round(yatirim(mw, mwh)), katki=round(k, 1),
                              ek_kademe_katki=round(ek, 1), ek_kademe_geri=round(yatirim(30, 45) / ek, 2) if ek > 0 else None,
                              bat_pfk=round(sonuc[(f, mw, mwh)]["bat_pfk_mw"], 1), bat_sfk=round(sonuc[(f, mw, mwh)]["bat_sfk_mw"], 1),
                              durum=sonuc[(f, mw, mwh)]["durum"]))
            onceki = k
        k6 = katki[(f, 60, 180)]; ek6 = k6 - katki[(f, 30, 45)]
        tablo.append(dict(fiyat=f, boyut="60/180", yatirim=round(yatirim(60, 180)), katki=round(k6, 1),
                          ek_kademe_katki=round(ek6, 1),
                          ek_kademe_geri=round((yatirim(60, 180) - yatirim(30, 45)) / ek6, 2) if ek6 > 0 else None,
                          bat_pfk=round(sonuc[(f, 60, 180)]["bat_pfk_mw"], 1), bat_sfk=round(sonuc[(f, 60, 180)]["bat_sfk_mw"], 1),
                          durum=sonuc[(f, 60, 180)]["durum"]))

    # 10 yıllık nakit akışı: fiyat yolu (yıl 1 bugün, 2-3 orta, 4+ doyma), batarya fiyatı yılda %5 düşer
    yol = ["bugun", "orta", "orta"] + ["doyma"] * 7
    planlar = {
        "A: yalnız 30/45": {0: (30, 45)},
        "B: 30/45, 2. yıl +30/45, 4. yıl +30/45": {0: (30, 45), 2: (60, 90), 4: (90, 135)},
        "C: 30/45, 2. yıl +30/135 (uzun)": {0: (30, 45), 2: (60, 180)},
    }
    akis = {}
    for ad, adimlar in planlar.items():
        kasa, boy, satir, en_dusuk = 0.0, (0, 0), [], 0.0
        for y in range(10):
            if y in adimlar:
                yeni = adimlar[y]
                ek_yat = yatirim(*yeni, 0.95 ** y) - yatirim(*boy, 0.95 ** y)
                kasa -= ek_yat; boy = yeni
            en_dusuk = min(en_dusuk, kasa)
            kasa += katki[(yol[y], *boy)]
            satir.append(round(kasa))
        akis[ad] = dict(kumulatif=satir, en_dusuk_kasa=round(en_dusuk), son=satir[-1])
        print(ad, satir)
    json.dump(dict(marjinal=tablo, nakit=akis, fiyat_yolu=yol), open("kademeli_sonuclari.json", "w"), ensure_ascii=False, indent=1)
    for t in tablo: print(t)
