"""
EPİAŞ günlük bültenlerinden (herkese açık PDF) saatlik PFK/SFK fiyat ve rezerv miktarlarını çeker.
Gerekenler: curl, pdftotext. Çalıştır: python bulten_fiyat_cek.py  -> CIKTI/bulten_yh.json
Sonra: python bulten_fiyat_cek.py --ozet  -> yan_hizmet_aylik_2026.json
"""
import datetime as dt, re, subprocess, json, os, sys, collections
OUT = os.environ.get("CIKTI", "/tmp/bulten")
os.makedirs(OUT, exist_ok=True)
def ozet(kaynak, hedef):
    r = json.load(open(kaynak)); ay = collections.defaultdict(list)
    for k, v in r.items():
        for (pf, pq, sf, sq) in v["saat"].values(): ay[k[:7]].append((pf, pq, sf, sq))
    out = {m: {"gun": len(x) // 24, "pfk_ort": round(sum(a[0] for a in x) / len(x)), "pfk_min": min(a[0] for a in x),
               "pfk_max": max(a[0] for a in x), "pfk_mw_ort": round(sum(a[1] for a in x) / len(x)),
               "sfk_ort": round(sum(a[2] for a in x) / len(x)), "sfk_mw_ort": round(sum(a[3] for a in x) / len(x))} for m, x in sorted(ay.items())}
    json.dump({"kaynak": "EPİAŞ günlük bültenleri, Yan Hizmetler Piyasası tablosu (saatlik), TL/MW", "aylar": out}, open(hedef, "w"), ensure_ascii=False, indent=1)
if "--ozet" in sys.argv:
    ozet(f"{OUT}/bulten_yh.json", "yan_hizmet_aylik_2026.json"); sys.exit()
rows_all = {}
d = dt.date(2026, 1, 1); son = dt.date(2026, 12, 8)
satir = re.compile(r"^\s*(\d{1,2})\s+([\d.]+,\d+)\s+([\d.]+,\d+)\s+([\d.]+,\d+)\s+([\d.]+,\d+)")
sayi = lambda s: float(s.replace(".", "").replace(",", "."))
def isle(d):
    ok = False
    for ay in [d, (d.replace(day=1) + dt.timedelta(days=32))]:
        url = f"https://www.epias.com.tr/wp-content/uploads/{ay:%Y/%m}/epias-bulten-{d:%d.%m.%Y}.pdf"
        pdf = f"{OUT}/b_{d}.pdf"
        r = subprocess.run(["curl", "-s", "-o", pdf, "-w", "%{http_code}", url], capture_output=True, text=True)
        if r.stdout == "200" and open(pdf, "rb").read(4) == b"%PDF":
            ok = True; break
    if ok:
        txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
        m = re.search(r"Günlük Raporu\s+(\d\d\.\d\d\.\d{4})", txt)
        i = txt.find("PFK Fiyatı   PFK Rezerv")
        saat = {}
        if i >= 0:
            for line in txt[i:].splitlines():
                mm = satir.match(line)
                if mm and int(mm.group(1)) not in saat and int(mm.group(1)) < 24:
                    saat[int(mm.group(1))] = [sayi(mm.group(k)) for k in range(2, 6)]
                if len(saat) == 24: break
        rows_all[str(d)] = {"rapor_tarihi": m.group(1) if m else None, "url": url, "saat": saat}
        print(d, m.group(1) if m else "?", len(saat), flush=True)
        os.remove(pdf)
    else:
        print(d, "yok", flush=True)
from concurrent.futures import ThreadPoolExecutor
gunler = []
while d <= son:
    gunler.append(d); d += dt.timedelta(days=1)
with ThreadPoolExecutor(8) as ex:
    list(ex.map(isle, gunler))
json.dump(rows_all, open(f"{OUT}/bulten_yh.json", "w"), ensure_ascii=False)
print("bitti")
