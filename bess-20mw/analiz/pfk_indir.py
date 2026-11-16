"""Adım 1: Primer ve sekonder frekans fiyatlarını EPİAŞ Şeffaflık'tan indir.

Kurulum (bir kere):   pip install eptr2 pandas openpyxl
EPİAŞ Şeffaflık Platformu'nda ücretsiz kullanıcı kaydı gerekir (kullanıcı adı = kayıt e-postası).
Çalıştır:             python pfk_indir.py
Çıktı:                pfk_sfk_fiyatlari.xlsx  (saatlik veri + aylık ortalamalar)

Not: Bu ortamda EPİAŞ hesabı olmadığı için betik çalıştırılarak denenmedi.
"""
import getpass
import pandas as pd
from eptr2 import EPTR2

BASLANGIC = "2025-01-01"
BITIS = "2026-11-15"

kullanici = input("EPİAŞ kullanıcı adı (e-posta): ")
sifre = getpass.getpass("EPİAŞ şifre: ")
eptr = EPTR2(username=kullanici, password=sifre)

tablolar = {}
for ad, cagri in [("primer_fiyat", "anc-pfk"), ("sekonder_fiyat", "anc-sfk"),
                  ("primer_miktar", "anc-pf-qty"), ("sekonder_miktar", "anc-sf-qty")]:
    print("İndiriliyor:", ad)
    tablolar[ad] = eptr.call(cagri, start_date=BASLANGIC, end_date=BITIS)

with pd.ExcelWriter("pfk_sfk_fiyatlari.xlsx") as yaz:
    for ad, df in tablolar.items():
        df.to_excel(yaz, sheet_name=ad, index=False)
        sayisal = df.select_dtypes("number")
        tarih = next((c for c in df.columns if "date" in c.lower()), None)
        if tarih is not None and not sayisal.empty:
            aylik = sayisal.groupby(pd.to_datetime(df[tarih]).dt.to_period("M")).mean()
            aylik.to_excel(yaz, sheet_name=ad[:24] + "_aylik")
            print(ad, "aylık ortalama:\n", aylik.round(0).tail(12))

print("Kaydedildi: pfk_sfk_fiyatlari.xlsx")
print("Kontrol: Haziran 2026 sonrası primer ortalaması 560 TL/MW-saatin üstünde mi?")
