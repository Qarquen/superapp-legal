"""12 yıllık finansal model, 30 MW / 45 MWh, devir senaryosu (batarya primeri alır, santral bandının tamamını sekondere satar).

Gri hücreler: Python MIP modelinin (devir_analizi.py, kademeli_buyume.py) yıllık gelir farkı (bataryasız bugünkü santrale göre).
Mavi hücreler: girdi (tahmin, teklif değil). Siyah hücreler: formül.
Tüm yatırım ve gider kalemleri Excel'de formülle bağlı; mavi bir hücre değişince her şey yeniden hesaplanır.
Çalıştır: python finansal_model.py   →   ../proje/01_Finansal_Model.xlsx
"""
import json, os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L

BURA = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BURA, "..", "proje", "01_Finansal_Model.xlsx")

# MIP sonuçları: katkı = gelir farkı - modelin içindeki işletme gideri (469 M TL × %4 + 5 M TL). Burada geri ekleniyor,
# gider Excel'de girdilerden yeniden hesaplanıyor.
MODEL_GIDER = 469 * 0.04 + 5.0
dv = json.load(open(os.path.join(BURA, "devir_sonuclari.json"), encoding="utf-8"))
kd = json.load(open(os.path.join(BURA, "kademeli_sonuclari.json"), encoding="utf-8"))["marjinal"]


def bul(kaynak, sinir, fiyat_basi, boyut="30/45"):
    for r in kaynak:
        if r.get("sinir", "brüt") == sinir and r["fiyat"].startswith(fiyat_basi) and r["boyut"] == boyut:
            return r["katki"]
    raise KeyError((sinir, fiyat_basi, boyut))


# (kod, ad, primer, sekonder, brüt sınırda katkı, net sınırda katkı veya None)
SEN = [
    ("bugun", "Eyl–Kas 2026", 925, 2800, bul(kd, "brüt", "bugun"), bul(dv, "net", "Eyl-Kas")),
    ("p500", "Primer düşer", 500, 2800, bul(dv, "brüt", "Primer 500"), bul(dv, "net", "Primer 500")),
    ("orta", "Orta doyma", 500, 2000, bul(kd, "brüt", "orta"), None),
    ("aralik", "Aralık 2026 eğilimi", 730, 1770, bul(dv, "brüt", "Aralık"), bul(dv, "net", "Aralık")),
    ("doyma", "Tam doyma", 300, 1770, bul(kd, "brüt", "doyma"), None),
]
OMUR = 12
YOLLAR = [
    ("Ana: bugünkü fiyat sürer", ["bugun"] * OMUR),
    ("Kademeli doyma (1. yıl bugün, 2–3 orta, 4+ tam doyma)", ["bugun", "orta", "orta"] + ["doyma"] * 9),
    ("Aralık eğilimi sürer (730 / 1.770)", ["aralik"] * OMUR),
    ("Sert doyma (1. yıl orta, sonra tam doyma)", ["orta"] + ["doyma"] * 11),
]

A = "Arial"
BLUE = Font(name=A, size=10, color="0000FF"); BLK = Font(name=A, size=10); BOLD = Font(name=A, size=10, bold=True)
GRY = Font(name=A, size=10, color="595959"); NOTE = Font(name=A, size=9, italic=True, color="595959")
HDR = Font(name=A, size=10, bold=True, color="FFFFFF"); SECT = Font(name=A, size=12, bold=True, color="1F4E79")
TITLE = Font(name=A, size=15, bold=True)
HF = PatternFill("solid", fgColor="1F4E79"); YEL = PatternFill("solid", fgColor="FFFF00")
OK = PatternFill("solid", fgColor="E2EFDA")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(top=thin, bottom=thin, left=thin, right=thin)


def put(ws, ref, v, f=BLK, fmt=None, fill=None, box=True, wrap=False, align=None):
    c = ws[ref]; c.value = v; c.font = f
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    if box: c.border = BOX
    c.alignment = Alignment(wrap_text=wrap, vertical="center", horizontal=align)


def header(ws, row, labels, col0=1, h=30):
    for i, t in enumerate(labels):
        c = ws.cell(row=row, column=col0 + i, value=t); c.font = HDR; c.fill = HF; c.border = BOX
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row].height = h


wb = openpyxl.Workbook()

# ------------------------------------------------------------------ Girdiler
g = wb.active; g.title = "Girdiler"; g.sheet_view.showGridLines = False
for c, w in zip("ABCDEFG", [50, 14, 12, 14, 16, 16, 50]): g.column_dimensions[c].width = w
put(g, "A1", "Aliağa 30 MW / 45 MWh batarya: finansal model (devir senaryosu)", TITLE, box=False)
put(g, "A2", "Mavi: girdi (tahmin, teklif değil) · Gri: Python MIP modeli · Siyah: formül · Tutarlar milyon, sabit 2026 fiyatlarıyla (reel)", NOTE, box=False)

GIR = [  # (anahtar, etiket, değer, biçim, not)
    ("kur", "Kur (TL/USD)", 50, '0.0', "Teklif günü kuruyla güncelle"),
    ("bat", "Batarya anahtar teslim (M USD)", 9.375, '0.000', "45 MWh × 95 $/kWh + 30 MW × 170 $/kW; tahmin"),
    ("bag", "Şebeke bağlantısı (M USD)", 1.2, '0.00', "Santral 34,5 kV fideri; ayrı trafo + 380 kV gerekirse 3–5"),
    ("ins", "İnşaat, yangın, SCADA/AGC, TEİAŞ testleri (M USD)", 1.1, '0.00', "07_Maliyet_Kontrolu.md"),
    ("bek", "Beklenmeyen (M USD)", 1.0, '0.00', "≈%10"),
    ("gum", "Gümrük: LFP %30 ilave vergi (M USD)", 0.0, '0.00', "Teşvik belgesiyle 0; belgesiz ≈0,8 (2027 tarifesi)"),
    ("pcs", "PCS opsiyonu P1+P2, STATCOM + harmonik filtre (M USD)", 0.0, '0.00', "Teklifle gelecek; seçilirse gir"),
    ("vap", "VAP hibesi (M TL, yatırımdan düşer)", 0.0, '0.0', "Kabul edilirse en çok ≈27 M TL (2026); belirsiz"),
    ("om", "Bakım (LTSA), anahtar teslimin %'si / yıl", 0.04, '0.0%', "İhtiyatlı; piyasa %1,5–2,5"),
    ("sis", "Sistem kullanım + dengesizlik (M TL/yıl)", 5.0, '0.0', ""),
    ("sig", "Sigorta, toplam yatırımın %'si / yıl", 0.004, '0.0%', "%0,3–0,5"),
    ("yrd", "Yardımcı tüketim: klima, soğutma (M TL/yıl)", 1.5, '0.0', "≈0,5 GWh/yıl"),
    ("asn", "Santral aşınma ve verim kaybı (santral kazancının %'si)", 0.10, '0%', "Daha çok sekonder = daha çok yük değişimi; santralden öğrenilecek"),
    ("tah", "Tahmin payı (modelin kusursuz öngörüsüne göre)", 0.95, '0%', "Devir kazancı tahmine az bağlı; batarya primeri gün öncesi ihalede"),
    ("eky", "Ek modül yılı", 6, '0', "Kapasite 41,7 MWh altına inmeden"),
    ("ekm", "Ek modül tutarı (M USD)", 0.4, '0.00', "≈5 MWh × 80 $/kWh; garanti seçeneği (a) seçilirse 0"),
    ("vrg", "Kurumlar vergisi oranı", 0.25, '0%', ""),
    ("amr", "Amortisman süresi (yıl, doğrusal)", 10, '0', "Mali müşavirle teyit"),
    ("isk", "Reel iskonto oranı", 0.10, '0%', "Sabit fiyatlarla çalışıldığı için reel oran"),
    ("yuk", "Primer yükümlülüğü (MW)", 17.5, '0.0', "Kurulu gücün %5'i; santral kazancı formülünde"),
    ("saat", "Santral çalışma saati (saat/yıl)", 6500, '#,##0', ""),
]
H = {}
put(g, "A4", "Girdiler", SECT, box=False)
for i, (key, et, v, fmt, nt) in enumerate(GIR):
    r = 5 + i
    put(g, f"A{r}", et); put(g, f"B{r}", v, BLUE, fmt); put(g, f"G{r}", nt, NOTE, box=False)
    H[key] = f"Girdiler!$B${r}"
r = 5 + len(GIR) + 1
put(g, f"A{r}", "Toplam yatırım (M USD)", BOLD)
put(g, f"B{r}", f"={H['bat']}+{H['bag']}+{H['ins']}+{H['bek']}+{H['gum']}+{H['pcs']}", BOLD, '0.00')
H["yat_usd"] = f"Girdiler!$B${r}"
put(g, f"A{r+1}", "Toplam yatırım (M TL, VAP düşülmüş)", BOLD)
put(g, f"B{r+1}", f"={H['yat_usd']}*{H['kur']}-{H['vap']}", BOLD, '#,##0.0', YEL)
H["yat"] = f"Girdiler!$B${r+1}"
put(g, f"A{r+2}", "Sabit yıllık gider (M TL): bakım + sistem + sigorta + yardımcı", BOLD)
put(g, f"B{r+2}", f"={H['bat']}*{H['kur']}*{H['om']}+{H['sis']}+{H['yat']}*{H['sig']}+{H['yrd']}", BOLD, '#,##0.0')
H["gid"] = f"Girdiler!$B${r+2}"

# senaryo tablosu
r0 = r + 4
put(g, f"A{r0}", "Fiyat senaryoları ve model sonucu (brüt 370 MW sınır)", SECT, box=False)
header(g, r0 + 1, ["Senaryo", "Primer (TL/MW-saat)", "Sekonder (TL/MW-saat)", "Gelir farkı (M TL)",
                   "Santral kazancı, yaklaşık (M TL)", "Net katkı (M TL/yıl)", "Not"], h=44)
SR = {}
for i, (kod, ad, pf, sf, katki, _) in enumerate(SEN):
    rr = r0 + 2 + i; SR[kod] = rr
    put(g, f"A{rr}", ad); put(g, f"B{rr}", pf, GRY, '#,##0'); put(g, f"C{rr}", sf, GRY, '#,##0')
    put(g, f"D{rr}", round(katki + MODEL_GIDER, 1), GRY, '#,##0.0')
    put(g, f"E{rr}", f"={H['yuk']}*(C{rr}-B{rr})*{H['saat']}/1e6", BLK, '#,##0.0')
    put(g, f"F{rr}", f"=D{rr}*{H['tah']}-{H['gid']}-E{rr}*{H['asn']}", BOLD, '#,##0.0')
    put(g, f"G{rr}", "Santral kazancı ≈ 17,5 MW × (sekonder − primer) × saat; yalnız aşınma payı için", NOTE, box=False)
rn = r0 + 2 + len(SEN) + 1
put(g, f"A{rn}", "Gelir farkı: bataryalı santral − bugünkü bataryasız santral (enerji + primer + sekonder), kusursuz öngörü.", NOTE, box=False)
put(g, f"A{rn+1}", "Net katkı = gelir farkı × tahmin payı − sabit gider − santral aşınması. Ek modül nakit akışında ayrıca düşülür.", NOTE, box=False)

# yıllık katkı tablosu (yollar)
ry = rn + 3
put(g, f"A{ry}", "Yıllık net katkı (M TL) — fiyat yollarına göre", SECT, box=False)
header(g, ry + 1, ["Yıl"] + [y[0] for y in YOLLAR], h=56)
for yil in range(1, OMUR + 1):
    rr = ry + 1 + yil
    put(g, f"A{rr}", yil, BLK, '0', align="center")
    for j, (_, yol) in enumerate(YOLLAR):
        put(g, f"{L(2 + j)}{rr}", f"=$F${SR[yol[yil - 1]]}", BLK, '#,##0.0')
YK = ry + 1  # yıl 1 satırı = YK + 1

# ------------------------------------------------------------------ Nakit akışı
n = wb.create_sheet("NakitAkisi"); n.sheet_view.showGridLines = False
n.column_dimensions["A"].width = 30
for c in range(2, 2 + OMUR + 1): n.column_dimensions[L(c)].width = 10
put(n, "A1", "Vergi sonrası nakit akışı (M TL)", TITLE, box=False)
ozet = []
row = 3
for j, (ad, _) in enumerate(YOLLAR):
    put(n, f"A{row}", ad, SECT, box=False)
    header(n, row + 1, ["Kalem"] + [f"Yıl {y}" for y in range(OMUR + 1)], h=22)
    keys = ["katki", "ekm", "amort", "matrah", "vergi", "nakit", "kum"]
    R = {k: row + 2 + i for i, k in enumerate(keys)}
    et = {"katki": "Net katkı", "ekm": "Ek modül", "amort": "Amortisman", "matrah": "Vergi matrahı",
          "vergi": "Vergi", "nakit": "Net nakit akışı", "kum": "Kümülatif"}
    for k_, rr in R.items():
        put(n, f"A{rr}", et[k_], BOLD if k_ in ("nakit", "kum") else BLK)
    for y in range(OMUR + 1):
        c = L(2 + y)
        if y == 0:
            for k_ in ("katki", "ekm", "amort", "matrah", "vergi"):
                put(n, f"{c}{R[k_]}", 0, BLK, '#,##0.0')
            put(n, f"{c}{R['nakit']}", f"=-{H['yat']}", BOLD, '#,##0.0')
            put(n, f"{c}{R['kum']}", f"={c}{R['nakit']}", BOLD, '#,##0.0')
        else:
            put(n, f"{c}{R['katki']}", f"=Girdiler!{L(2 + j)}{YK + y}", BLK, '#,##0.0')
            put(n, f"{c}{R['ekm']}", f"=IF({y}={H['eky']},-{H['ekm']}*{H['kur']},0)", BLK, '#,##0.0')
            put(n, f"{c}{R['amort']}", f"=IF({y}<={H['amr']},{H['yat']}/{H['amr']},0)", BLK, '#,##0.0')
            put(n, f"{c}{R['matrah']}", f"={c}{R['katki']}+{c}{R['ekm']}-{c}{R['amort']}", BLK, '#,##0.0')
            put(n, f"{c}{R['vergi']}", f"=MAX(0,{c}{R['matrah']})*{H['vrg']}", BLK, '#,##0.0')
            put(n, f"{c}{R['nakit']}", f"={c}{R['katki']}+{c}{R['ekm']}-{c}{R['vergi']}", BOLD, '#,##0.0')
            put(n, f"{c}{R['kum']}", f"={L(1 + y)}{R['kum']}+{c}{R['nakit']}", BOLD, '#,##0.0')
    son = L(2 + OMUR)
    nakit = f"$B${R['nakit']}:${son}${R['nakit']}"
    kum = f"$B${R['kum']}:${son}${R['kum']}"
    ozet.append({"ad": ad,
                 "basit": f"={H['yat']}/NakitAkisi!C{R['katki']}",
                 "nbd": f"=NakitAkisi!B{R['nakit']}+NPV({H['isk']},NakitAkisi!C{R['nakit']}:NakitAkisi!{son}{R['nakit']})",
                 "ivo": f"=IRR(NakitAkisi!{nakit})",
                 "geri": f"=IF(COUNTIF(NakitAkisi!{kum},\"<0\")>{OMUR},\"> {OMUR} yıl\","
                         f"COUNTIF(NakitAkisi!{kum},\"<0\")-1-INDEX(NakitAkisi!{kum},COUNTIF(NakitAkisi!{kum},\"<0\"))"
                         f"/INDEX(NakitAkisi!{nakit},COUNTIF(NakitAkisi!{kum},\"<0\")+1))",
                 "toplam": f"=NakitAkisi!{son}{R['kum']}"})
    row += 11

# ------------------------------------------------------------------ Model sonuçları (referans)
m = wb.create_sheet("ModelSonuclari"); m.sheet_view.showGridLines = False
for c, w in zip("ABCDE", [34, 12, 16, 16, 60]): m.column_dimensions[c].width = w
put(m, "A1", "MIP model sonuçları (referans, M TL/yıl; model içi gider düşülmüş)", TITLE, box=False)
put(m, "A2", "Model içi gider: 469 M TL × %4 bakım + 5 M TL sistem. Kusursuz öngörü. Kaynak: devir_sonuclari.json, kademeli_sonuclari.json", NOTE, box=False)
header(m, 4, ["Senaryo", "Boyut", "Brüt sınır (370)", "Net sınır (≈392)", "Not"], h=30)
rr = 5
for kod, ad, pf, sf, kb, kn in SEN:
    put(m, f"A{rr}", f"{ad} ({pf:,} / {sf:,})".replace(",", ".")); put(m, f"B{rr}", "30/45")
    put(m, f"C{rr}", kb, GRY, '#,##0.0'); put(m, f"D{rr}", kn if kn is not None else "—", GRY, '#,##0.0'); rr += 1
for r_ in kd:
    if r_["boyut"] == "30/45": continue
    put(m, f"A{rr}", {"bugun": "Eyl–Kas 2026", "orta": "Orta doyma", "doyma": "Tam doyma"}[r_["fiyat"]]); put(m, f"B{rr}", r_["boyut"])
    put(m, f"C{rr}", r_["katki"], GRY, '#,##0.0'); put(m, f"D{rr}", "—", GRY)
    put(m, f"E{rr}", f"Ek kademe: {r_['ek_kademe_katki']:+.1f} M TL/yıl", NOTE); rr += 1
put(m, f"A{rr+1}", "Okuma: aynı bağlantıda büyük batarya katkıyı artırmıyor (370 MW sınırı); bkz. 08_Kademeli_Buyume.md.", NOTE, box=False)

# ------------------------------------------------------------------ Özet (ilk sayfa)
o = wb.create_sheet("Ozet", 0); o.sheet_view.showGridLines = False
for c, w in zip("ABCDEF", [52, 16, 16, 14, 16, 18]): o.column_dimensions[c].width = w
put(o, "A1", "Aliağa 30 MW / 45 MWh batarya: finansal özet", TITLE, box=False)
put(o, "A2", "Devir senaryosu: batarya santralin primerini alır, santral bandının tamamını sekondere satar. Sabit 2026 fiyatları, tahmini maliyet.", NOTE, box=False)
header(o, 4, ["Fiyat yolu", "Basit geri ödeme, 1. yıl (yıl)", "Vergi sonrası geri ödeme (yıl)",
              "İç verim oranı", "Net bugünkü değer (M TL)", "12 yıl toplam nakit (M TL)"], h=44)
for i, z in enumerate(ozet):
    r = 5 + i
    put(o, f"A{r}", z["ad"], BOLD if i == 0 else BLK)
    put(o, f"B{r}", z["basit"], BOLD, '0.0')
    put(o, f"C{r}", z["geri"], BOLD, '0.0', YEL if i == 0 else None)
    put(o, f"D{r}", z["ivo"], BOLD, '0%')
    put(o, f"E{r}", z["nbd"], BOLD, '#,##0.0')
    put(o, f"F{r}", z["toplam"], BLK, '#,##0.0')
put(o, "A10", "Toplam yatırım (M USD)"); put(o, "B10", f"={H['yat_usd']}", BLK, '0.00')
put(o, "A11", "Toplam yatırım (M TL)"); put(o, "B11", f"={H['yat']}", BLK, '#,##0.0')
put(o, "A12", "  bunun batarya anahtar teslim kısmı (M TL)"); put(o, "B12", f"={H['bat']}*{H['kur']}", BLK, '#,##0.0')
put(o, "A13", "Sabit yıllık gider (M TL)"); put(o, "B13", f"={H['gid']}", BLK, '#,##0.0')
put(o, "A14", "Reel iskonto oranı"); put(o, "B14", f"={H['isk']}", BLK, '0%')
put(o, "A16", "En büyük belirsizlik: santralin sekonder bandı ±50 MW'a çıkabilir mi (Ö2)? Çıkamazsa devir kazancı küçülür.", NOTE, box=False)
put(o, "A17", "Maliyet tahminleri teklif değildir (02_Teklif_Sartnamesi.md ile 3 teklif istenecek). Girdiler sayfasındaki mavi hücreleri değiştirin.", NOTE, box=False)

for s in wb.worksheets:
    s.page_setup.orientation = "landscape"; s.sheet_properties.pageSetUpPr.fitToPage = True
    s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0
wb.save(OUT); print("kaydedildi", OUT)
