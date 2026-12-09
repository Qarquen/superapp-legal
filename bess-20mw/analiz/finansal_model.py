"""12 yıllık finansal model: vergi, amortisman, NBD, İVO, geri ödeme; dört fiyat yolu.
Gri hücreler Python LP modelinin yıllık katkısı (bugunku_fiyatlar.json ızgarası, kar_sistemleri.json,
gunluk_test_sonuclari.json); siyah hücreler formül; mavi hücreler girdi.
Çalıştır: python finansal_model.py   →   ../proje/01_Finansal_Model.xlsx
"""
import json, os
import numpy as np
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L

BURA = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BURA, "..", "proje", "01_Finansal_Model.xlsx")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

iz = json.load(open(os.path.join(BURA, "bugunku_fiyatlar.json"), encoding="utf-8"))["izgara"]
ks = json.load(open(os.path.join(BURA, "kar_sistemleri.json"), encoding="utf-8"))
gt = json.load(open(os.path.join(BURA, "gunluk_test_sonuclari.json"), encoding="utf-8"))


def katki(pfk, sfk="2000"):
    """Bataryanın yıllık net katkısı (M TL), LP ızgarasından doğrusal ara değer."""
    return float(np.interp(pfk, iz["pfk"], iz["tablo"][sfk]["katki"]))


OMUR = 12
yollar = [
    ("Ana: fiyat sabit (Ocak–Mart 2026)", [1879] * OMUR, None),
    ("Kademeli düşüş: 1.879 → 800", [1879, 1500, 1250, 1000] + [800] * 8, None),
    ("Pazar doyar: 2. yıl 1.000, sonra 500", [1879, 1000] + [500] * 10, None),
    ("2025 fiyatları (primer 1.050, sekonder 1.450)", [1050] * OMUR, 122.2),
]

A = "Arial"
BLUE = Font(name=A, size=10, color="0000FF"); BLK = Font(name=A, size=10); BOLD = Font(name=A, size=10, bold=True)
GRY = Font(name=A, size=10, color="595959"); NOTE = Font(name=A, size=9, italic=True, color="595959")
HDR = Font(name=A, size=10, bold=True, color="FFFFFF"); SECT = Font(name=A, size=12, bold=True, color="1F4E79")
TITLE = Font(name=A, size=15, bold=True)
HF = PatternFill("solid", fgColor="1F4E79"); YEL = PatternFill("solid", fgColor="FFFF00")
OK = PatternFill("solid", fgColor="E2EFDA"); WARN = PatternFill("solid", fgColor="FFF2CC")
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
for c, w in zip("ABCD", [46, 14, 14, 60]): g.column_dimensions[c].width = w
put(g, "A1", "Aliağa 20 MW / 40 MWh batarya — finansal model", TITLE, box=False)
put(g, "A2", "Mavi: girdi · Gri: Python LP modeli · Siyah: formül · Tutarlar milyon TL, sabit 2026 fiyatlarıyla (reel)", NOTE, box=False)
G = [("Yatırım (M TL)", 360, '#,##0.0', "7,2 milyon USD × 50 TL/USD; teklif değil, tahmin"),
     ("Ekonomik ömür (yıl)", OMUR, '0', "LFP, 40 MWh ile ek modül gerekmeden"),
     ("Kurumlar vergisi oranı", 0.25, '0%', ""),
     ("Amortisman süresi (yıl, doğrusal)", 10, '0', "Mali müşavirle teyit"),
     ("Reel iskonto oranı", 0.10, '0%', "Sabit fiyatlarla çalışıldığı için reel oran"),
     ("Santral sekonder: tahminle yakalama oranı", gt["santral_yakalama"], '0%', "Geriye dönük test: plan 7 gün önceki fiyatla yapılırsa")]
for i, (k, v, fmt, n) in enumerate(G):
    r = 4 + i
    put(g, f"A{r}", k); put(g, f"B{r}", v, BLUE if i < 5 else GRY, fmt); put(g, f"D{r}", n, NOTE, box=False)
# hücre adresleri
YAT, OMR, VRG, AMR, ISK, YAK = "Girdiler!$B$4", "Girdiler!$B$5", "Girdiler!$B$6", "Girdiler!$B$7", "Girdiler!$B$8", "Girdiler!$B$9"

put(g, "A11", "Yıllık batarya katkısı (M TL, giderler düşülmüş) — fiyat yollarına göre", SECT, box=False)
header(g, 12, ["Yıl"] + [y[0] for y in yollar], h=44)
g.column_dimensions["B"].width = 18
for i in range(4): g.column_dimensions[L(2 + i)].width = 22
for yil in range(1, OMUR + 1):
    r = 12 + yil
    put(g, f"A{r}", yil, BLK, '0', align="center")
    for j, (_, fiyatlar, sabit) in enumerate(yollar):
        put(g, f"{L(2 + j)}{r}", round(sabit if sabit else katki(fiyatlar[yil - 1]), 1), GRY, '#,##0.0')
r = 12 + OMUR + 1
put(g, f"A{r}", "Primer fiyatı (TL/MW-saat), 1. yıl → son yıl", NOTE, box=False)
for j, (_, fiyatlar, _) in enumerate(yollar):
    put(g, f"{L(2 + j)}{r}", f"{fiyatlar[0]:,} → {fiyatlar[-1]:,}".replace(",", "."), NOTE, box=False)

# ------------------------------------------------------------------ Nakit akışı (her yol için bir blok)
n = wb.create_sheet("NakitAkisi"); n.sheet_view.showGridLines = False
n.column_dimensions["A"].width = 30
for c in range(2, 2 + OMUR + 1): n.column_dimensions[L(c)].width = 10
put(n, "A1", "Vergi sonrası nakit akışı (M TL)", TITLE, box=False)
ozet = []
row = 3
for j, (ad, _, _) in enumerate(yollar):
    put(n, f"A{row}", ad, SECT, box=False)
    header(n, row + 1, ["Kalem"] + [f"Yıl {y}" for y in range(OMUR + 1)], h=22)
    R = {k: row + 2 + i for i, k in enumerate(["katki", "amort", "matrah", "vergi", "nakit", "kum"])}
    etiket = {"katki": "Batarya katkısı", "amort": "Amortisman", "matrah": "Vergi matrahı", "vergi": "Vergi",
              "nakit": "Net nakit akışı", "kum": "Kümülatif"}
    for k, rr in R.items():
        put(n, f"A{rr}", etiket[k], BOLD if k in ("nakit", "kum") else BLK)
    for y in range(OMUR + 1):
        c = L(2 + y)
        if y == 0:
            put(n, f"{c}{R['katki']}", 0, BLK, '#,##0.0'); put(n, f"{c}{R['amort']}", 0, BLK, '#,##0.0')
            put(n, f"{c}{R['matrah']}", 0, BLK, '#,##0.0'); put(n, f"{c}{R['vergi']}", 0, BLK, '#,##0.0')
            put(n, f"{c}{R['nakit']}", f"=-{YAT}", BOLD, '#,##0.0')
            put(n, f"{c}{R['kum']}", f"={c}{R['nakit']}", BOLD, '#,##0.0')
        else:
            put(n, f"{c}{R['katki']}", f"=Girdiler!{L(2 + j)}{12 + y}", BLK, '#,##0.0')
            put(n, f"{c}{R['amort']}", f"=IF({y}<={AMR},{YAT}/{AMR},0)", BLK, '#,##0.0')
            put(n, f"{c}{R['matrah']}", f"={c}{R['katki']}-{c}{R['amort']}", BLK, '#,##0.0')
            put(n, f"{c}{R['vergi']}", f"=MAX(0,{c}{R['matrah']})*{VRG}", BLK, '#,##0.0')
            put(n, f"{c}{R['nakit']}", f"={c}{R['katki']}-{c}{R['vergi']}", BOLD, '#,##0.0')
            put(n, f"{c}{R['kum']}", f"={L(1 + y)}{R['kum']}+{c}{R['nakit']}", BOLD, '#,##0.0')
    son = L(2 + OMUR)
    nakit = f"$B${R['nakit']}:${son}${R['nakit']}"
    kum = f"$B${R['kum']}:${son}${R['kum']}"
    ozet.append({"ad": ad,
                 "nbd": f"=NakitAkisi!B{R['nakit']}+NPV({ISK},NakitAkisi!C{R['nakit']}:NakitAkisi!{son}{R['nakit']})",
                 "ivo": f"=IRR(NakitAkisi!{nakit})",
                 "geri": f"=IF(COUNTIF(NakitAkisi!{kum},\"<0\")>{OMUR},\"> {OMUR} yıl\","
                         f"COUNTIF(NakitAkisi!{kum},\"<0\")-1-INDEX(NakitAkisi!{kum},COUNTIF(NakitAkisi!{kum},\"<0\"))"
                         f"/INDEX(NakitAkisi!{nakit},COUNTIF(NakitAkisi!{kum},\"<0\")+1))",
                 "toplam": f"=NakitAkisi!{son}{R['kum']}"})
    row += 10

# ------------------------------------------------------------------ Kâr sistemleri
k = wb.create_sheet("KarSistemleri"); k.sheet_view.showGridLines = False
for c, w in zip("ABCDE", [52, 16, 16, 16, 58]): k.column_dimensions[c].width = w
put(k, "A1", "Kâr sistemleri: yıllık ek kâr (M TL)", TITLE, box=False)
put(k, "A2", "Model: kusursuz fiyat bilgisiyle · Gerçekçi: santral sekonderi geriye dönük testteki yakalama oranıyla", NOTE, box=False)
header(k, 4, ["Sistem", "Yatırım (M TL)", "Model", "Gerçekçi", "Ne lazım"], h=30)
t = ks["0_temel"]; d2 = ks["2_primer_devri"]; u = ks["3_ucuz_batarya"]
KS = [("A. Batarya primer frekans (20 MW / 40 MWh)", f"={YAT}", t["batarya"], "=C5", "Primer fiyat serisi, teklif, EPDK görüşü"),
      ("B. Santral sekonder, bugünkü 50 MW bant", 0, t["santral_sekonder"], f"=C6*{YAK}", "Santralin TEİAŞ sekonder sertifikası"),
      ("C. Minimum yük 250 → 200 MW (bant 75 MW)", 0, ks["1_min_yuk_200"]["ek"], f"=C7*{YAK}", "Kazan üreticisi onayı, düşük yük verim testi"),
      ("D. Santralin primer yükümlülüğünü bataryaya devir (temkinli)", 0, d2["ek_odemeliyse"], "=C8", "Santral primeri bugün ödemeli tutuyorsa"),
      ("   D'. aynı, yükümlülük ödemesizse (iyimser)", 0, d2["ek_odemesizse"], "=C9", "Santralin bugünkü primer anlaşması"),
      ("E. Rekabetçi ihale: batarya %20 ucuz", -u["yatirim_tasarrufu"], u["batarya"] - t["batarya"], "=C10", "3+ teklif")]
for i, (ad, yat, mod, ger, ne) in enumerate(KS):
    r = 5 + i
    put(k, f"A{r}", ad, BOLD if i < 2 else BLK); put(k, f"B{r}", yat, BLK, '#,##0.0')
    put(k, f"C{r}", mod, GRY, '#,##0.0'); put(k, f"D{r}", ger, BLK, '#,##0.0'); put(k, f"E{r}", ne, NOTE)
put(k, "A12", "Bugünkü plan (A + B)", BOLD); put(k, "C12", "=C5+C6", BOLD, '#,##0.0'); put(k, "D12", "=D5+D6", BOLD, '#,##0.0', YEL)
put(k, "A13", "Hepsi, temkinli (A + B + C + D + E)", BOLD)
put(k, "C13", "=C5+C6+C7+C8+C10", BOLD, '#,##0.0'); put(k, "D13", "=D5+D6+D7+D8+D10", BOLD, '#,##0.0', OK)
put(k, "A14", "Hepsi, iyimser (D yerine D')", BOLD)
put(k, "C14", "=C5+C6+C7+C9+C10", BOLD, '#,##0.0'); put(k, "D14", "=D5+D6+D7+D9+D10", BOLD, '#,##0.0', OK)
put(k, "A15", "Toplam yatırım (M TL)", BOLD); put(k, "B15", "=B5+B10", BOLD, '#,##0.0')
put(k, "A17", "Not: Bataryanın geliri fiyat tahminine bağlı değil (geriye dönük testte %100 yakalandı); santral sekonderi bağlı.", NOTE, box=False)

# ------------------------------------------------------------------ Özet (ilk sayfa)
o = wb.create_sheet("Ozet", 0); o.sheet_view.showGridLines = False
for c, w in zip("ABCDE", [46, 16, 14, 16, 18]): o.column_dimensions[c].width = w
put(o, "A1", "Aliağa batarya projesi — finansal özet", TITLE, box=False)
put(o, "A2", "Vergi sonrası, sabit 2026 fiyatlarıyla; batarya yatırımı tek başına (santral kazancı ayrı)", NOTE, box=False)
header(o, 4, ["Fiyat yolu", "Net bugünkü değer (M TL)", "İç verim oranı", "Vergi sonrası geri ödeme (yıl)", "12 yıl toplam nakit (M TL)"], h=44)
for i, z in enumerate(ozet):
    r = 5 + i
    put(o, f"A{r}", z["ad"], BOLD if i == 0 else BLK)
    put(o, f"B{r}", z["nbd"], BOLD, '#,##0.0', YEL if i == 0 else None)
    put(o, f"C{r}", z["ivo"], BOLD, '0%')
    put(o, f"D{r}", z["geri"], BOLD, '0.0')
    put(o, f"E{r}", z["toplam"], BLK, '#,##0.0')
put(o, "A10", "Yatırım (M TL)"); put(o, "B10", f"={YAT}", BLK, '#,##0.0')
put(o, "A11", "Reel iskonto oranı"); put(o, "B11", f"={ISK}", BLK, '0%')
put(o, "A13", "Yıllık toplam ek kâr (santral + batarya, gerçekçi)", BOLD); put(o, "B13", "=KarSistemleri!D12", BOLD, '#,##0.0')
put(o, "A14", "Kâr sistemleriyle (temkinli)", BOLD); put(o, "B14", "=KarSistemleri!D13", BOLD, '#,##0.0', OK)
put(o, "A16", "Okuma: Net bugünkü değer > 0 ise yatırım, %10 reel getiri beklentisini aşar.", NOTE, box=False)

for s in wb.worksheets:
    s.page_setup.orientation = "landscape"; s.sheet_properties.pageSetUpPr.fitToPage = True
    s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0
wb.save(OUT); print("kaydedildi", OUT)
