# Kademeli büyüme kontrolü: 370 MW sınırı NET ise (≈392 brüt) ikinci 30/45 ne katar? Çıktı ekrana; sonuçlar proje/08_Kademeli_Buyume.md'de.
import sys; sys.path.insert(0,'.')
from concurrent.futures import ProcessPoolExecutor
from bess_analiz import ptf_yukle, VARSAYIMLAR as V
from devir_analizi import coz2
p = ptf_yukle(['/home/user/oskkee/epias-ptf-data/Piyasa_Takas_Fiyati-25042025-25042026.csv']).iloc[-8760:].values
def y(mw,mwh): return (mwh*1000*V["enerji_usd_kwh"]+mw*1000*V["guc_usd_kw"])*V["kur"]/1e6
def g(mw,mwh): return y(mw,mwh)*V["bakim_orani"]+(V["sistem_gideri_mtl"] if mw else 0)
def f(a):
    pf,sf,mw,mwh=a; return a, coz2(p,mw,mwh,pf,sf,392,zaman=240)
if __name__=='__main__':
    isler=[(pf,sf,mw,mwh) for pf,sf in [(925,2800),(300,1770)] for mw,mwh in [(0,0),(30,45),(60,90)]]
    with ProcessPoolExecutor(4) as ex: r=dict(ex.map(f,isler))
    for pf,sf in [(925,2800),(300,1770)]:
        ref=r[(pf,sf,0,0)]['obj']
        for mw,mwh in [(30,45),(60,90)]:
            x=r[(pf,sf,mw,mwh)]; k=x['obj']-ref-g(mw,mwh)
            print(pf,sf,mw,mwh,'katki',round(k,1),'bat_pfk',round(x['bat_pfk_mw'],1),'bat_sfk',round(x['bat_sfk_mw'],1),x['durum'])
