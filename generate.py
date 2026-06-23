#!/usr/bin/env python3
# BIST AVWAP Panosu - gunluk uretici. Yahoo Finance verisiyle tek dosya public/index.html uretir.
import yfinance as yf, pandas as pd, numpy as np, json, os
from datetime import datetime, timezone, timedelta

CANDS=['AEFES', 'AGHOL', 'AKBNK', 'AKCNS', 'AKFGY', 'AKFYE', 'AKSA', 'AKSEN', 'ALARK', 'ALBRK', 'ALFAS', 'ALTNY', 'ANSGR', 'ARCLK', 'ARDYZ', 'ASELS', 'ASTOR', 'AYDEM', 'BERA', 'BIMAS', 'BINHO', 'BRSAN', 'BRYAT', 'BTCIM', 'CANTE', 'CCOLA', 'CIMSA', 'CLEBI', 'CWENE', 'DOAS', 'DOHOL', 'ECILC', 'ECZYT', 'EGEEN', 'EKGYO', 'ENERY', 'ENJSA', 'ENKAI', 'EREGL', 'EUPWR', 'FROTO', 'GARAN', 'GESAN', 'GLYHO', 'GSDHO', 'GUBRF', 'HALKB', 'HEKTS', 'IPEKE', 'ISCTR', 'ISGYO', 'ISMEN', 'IZENR', 'KARSN', 'KAYSE', 'KCAER', 'KCHOL', 'KLSER', 'KMPUR', 'KONTR', 'KONYA', 'KOZAA', 'KOZAL', 'KRDMD', 'KTLEV', 'LMKDC', 'MAVI', 'MGROS', 'MIATK', 'MOGAN', 'MPARK', 'OBAMS', 'ODAS', 'OTKAR', 'OYAKC', 'PEKGY', 'PETKM', 'PGSUS', 'REEDR', 'SAHOL', 'SASA', 'SDTTR', 'SISE', 'SKBNK', 'SMRTG', 'SOKM', 'TABGD', 'TARKM', 'TAVHL', 'TCELL', 'THYAO', 'TKFEN', 'TOASO', 'TSKB', 'TTKOM', 'TTRAK', 'TUKAS', 'TUPRS', 'TUREX', 'ULKER', 'VAKBN', 'VESBE', 'VESTL', 'YEOTK', 'YKBNK', 'ZOREN', 'ZRGYO', 'PASEU', 'CEMTS', 'DMSAS', 'BOBET', 'KARTN', 'BFREN', 'GENIL', 'SAYAS', 'PLTUR', 'FENER', 'GOLTS', 'QUAGR', 'ZBANK']
IDX_AVWAP=['XU030','XU100','XBANK']
IDX_PRICE=['XLBNK','X10XB']
NAMES={'AEFES': 'Anadolu Efes', 'AGHOL': 'AG Anadolu Grubu', 'AKBNK': 'Akbank', 'AKCNS': 'Akçansa', 'AKFGY': 'Akfen GYO', 'AKFYE': 'Akfen Yenilenebilir', 'AKSA': 'Aksa', 'AKSEN': 'Aksa Enerji', 'ALARK': 'Alarko Holding', 'ALBRK': 'Albaraka Türk', 'ALFAS': 'Alfa Solar', 'ALTNY': 'Altınay Savunma', 'ANSGR': 'Anadolu Sigorta', 'ARCLK': 'Arçelik', 'ARDYZ': 'ARD Bilişim', 'ASELS': 'Aselsan', 'ASTOR': 'Astor Enerji', 'AYDEM': 'Aydem Enerji', 'BERA': 'Bera Holding', 'BIMAS': 'BİM', 'BINHO': 'Bien Holding', 'BRSAN': 'Borusan Boru', 'BRYAT': 'Borusan Yatırım', 'BTCIM': 'Batıçim', 'CANTE': 'Çan2 Termik', 'CCOLA': 'Coca-Cola İçecek', 'CIMSA': 'Çimsa', 'CLEBI': 'Çelebi', 'CWENE': 'CW Enerji', 'DOAS': 'Doğuş Otomotiv', 'DOHOL': 'Doğan Holding', 'ECILC': 'Eczacıbaşı İlaç', 'ECZYT': 'Eczacıbaşı Yatırım', 'EGEEN': 'Ege Endüstri', 'EKGYO': 'Emlak Konut GYO', 'ENERY': 'Enerya', 'ENJSA': 'Enerjisa', 'ENKAI': 'Enka İnşaat', 'EREGL': 'Ereğli Demir Çelik', 'EUPWR': 'Europower', 'FROTO': 'Ford Otosan', 'GARAN': 'Garanti BBVA', 'GESAN': 'Girişim Elektrik', 'GLYHO': 'Global Yatırım', 'GSDHO': 'GSD Holding', 'GUBRF': 'Gübre Fabrikaları', 'HALKB': 'Halkbank', 'HEKTS': 'Hektaş', 'ISCTR': 'İş Bankası (C)', 'ISGYO': 'İş GYO', 'ISMEN': 'İş Yatırım', 'IZENR': 'İzdemir Enerji', 'KARSN': 'Karsan', 'KAYSE': 'Kayseri Şeker', 'KCAER': 'Kocaer Çelik', 'KCHOL': 'Koç Holding', 'KLSER': 'Kaleseramik', 'KMPUR': 'Kimteks Poliüretan', 'KONTR': 'Kontrolmatik', 'KONYA': 'Konya Çimento', 'KRDMD': 'Kardemir (D)', 'KTLEV': 'Katılımevim', 'LMKDC': 'Limak Doğu Çimento', 'MAVI': 'Mavi Giyim', 'MGROS': 'Migros', 'MIATK': 'Mia Teknoloji', 'MOGAN': 'Mogan Enerji', 'MPARK': 'MLP Sağlık', 'OBAMS': 'Oba Makarna', 'ODAS': 'Odaş Elektrik', 'OTKAR': 'Otokar', 'OYAKC': 'Oyak Çimento', 'PEKGY': 'Peker GYO', 'PETKM': 'Petkim', 'PGSUS': 'Pegasus', 'REEDR': 'Reeder Teknoloji', 'SAHOL': 'Sabancı Holding', 'SASA': 'Sasa Polyester', 'SDTTR': 'SDT Uzay', 'SISE': 'Şişecam', 'SKBNK': 'Şekerbank', 'SMRTG': 'Smart Güneş', 'SOKM': 'Şok Marketler', 'TABGD': 'Tab Gıda', 'TARKM': 'Tarım Kredi', 'TAVHL': 'TAV Havalimanları', 'TCELL': 'Turkcell', 'THYAO': 'Türk Hava Yolları', 'TKFEN': 'Tekfen Holding', 'TOASO': 'Tofaş', 'TSKB': 'TSKB', 'TTKOM': 'Türk Telekom', 'TTRAK': 'Türk Traktör', 'TUKAS': 'Tukaş', 'TUPRS': 'Tüpraş', 'TUREX': 'Turex Turizm', 'ULKER': 'Ülker', 'VAKBN': 'VakıfBank', 'VESBE': 'Vestel Beyaz Eşya', 'VESTL': 'Vestel', 'YEOTK': 'Yeo Teknoloji', 'YKBNK': 'Yapı Kredi', 'ZOREN': 'Zorlu Enerji', 'ZRGYO': 'Ziraat GYO', 'PASEU': 'Pasifik Eurasia', 'CEMTS': 'Çemtaş', 'DMSAS': 'Demisaş', 'BOBET': 'Bogazici Beton', 'KARTN': 'Kartonsan', 'BFREN': 'Bosch Fren', 'GENIL': 'Gen İlaç', 'SAYAS': 'Say Reklam', 'PLTUR': 'Platform Turizm', 'FENER': 'Fenerbahçe', 'GOLTS': 'Göltaş Çimento', 'QUAGR': 'QUA Granite', 'XU030': 'BIST 30', 'XU100': 'BIST 100', 'XBANK': 'BIST Banka', 'XLBNK': 'BIST Likit Banka', 'X10XB': 'BIST Likit 10 Banka Dışı'}
TRMONTHS=['','Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık']

today=datetime.now(timezone(timedelta(hours=3)))
CY,CM=today.year,today.month
if CM==1: PM,PY=12,CY-1
else: PM,PY=CM-1,CY
cmYM=f'{CY:04d}-{CM:02d}'; pmYM=f'{PY:04d}-{PM:02d}'
dl_start=min(f'{CY}-01-01', f'{PY:04d}-{PM:02d}-01')
ANAMES=['Yılbaşı','Yıl Yük','Yıl Düş',
        f'{TRMONTHS[PM]} Baş',f'{TRMONTHS[PM]} Yük',f'{TRMONTHS[PM]} Düş',
        f'{TRMONTHS[CM]} Baş',f'{TRMONTHS[CM]} Yük',f'{TRMONTHS[CM]} Düş']

print('Indiriliyor...', dl_start)
raw=yf.download([s+'.IS' for s in CANDS+IDX_AVWAP], start=dl_start,
                group_by='ticker', progress=False, threads=True)

series={}
for s in CANDS+IDX_AVWAP:
    try:
        df=raw[s+'.IS'].dropna(subset=['Close']).copy()
        df.index=pd.to_datetime(df.index)
        if len(df)>=40 and (df['Volume']>0).sum()>=20:
            series[s]=df
    except Exception: pass

def rec(sym, is_index=False):
    df=series[sym]; n=len(df)
    H=df['High'].values; L=df['Low'].values; C=df['Close'].values
    V=np.nan_to_num(df['Volume'].values); tp=(H+L+C)/3
    DT=[d.strftime('%Y-%m-%d') for d in df.index]
    ym=[x[:7] for x in DT]; yr=[x[:4] for x in DT]
    def amax(p):
        bi,bv=-1,-1e18
        for k in range(n):
            if p(k) and H[k]>bv: bv=H[k]; bi=k
        return bi
    def amin(p):
        bi,bv=-1,1e18
        for k in range(n):
            if p(k) and L[k]<bv: bv=L[k]; bi=k
        return bi
    isY=lambda k: yr[k]==str(CY); isP=lambda k: ym[k]==pmYM; isC=lambda k: ym[k]==cmYM
    fy=next((k for k in range(n) if isY(k)),-1)
    fp=next((k for k in range(n) if isP(k)),-1)
    fc=next((k for k in range(n) if isC(k)),-1)
    if fy<0: fy=0
    A=[fy,amax(isY),amin(isY), fp,amax(isP),amin(isP), fc,amax(isC),amin(isC)]
    def av(a):
        if a<0: return None
        pv=vv=0; o=[None]*n
        for k in range(a,n):
            pv+=tp[k]*V[k]; vv+=V[k]; o[k]= pv/vv if vv>0 else None
        return o
    S=[av(a) for a in A]
    last=float(C[-1]); prev=float(C[-2])
    avs=[(round(s[-1],2) if (s and s[-1] is not None) else None) for s in S]
    flags=[(1 if (s and s[-1] is not None and last>=s[-1]) else (0 if (s and s[-1] is not None) else None)) for s in S]
    cross=[]
    for a,s in zip(A,S):
        if a<0 or a>n-2 or s is None or s[-1] is None or s[-2] is None: cross.append(None); continue
        fpr=prev>=s[-2]; fla=last>=s[-1]
        cross.append(1 if (not fpr and fla) else (-1 if (fpr and not fla) else 0))
    valid=[f for f in flags if f is not None]; score=sum(valid)
    anchors=[(df.index[a].strftime('%d.%m') if a>=0 else None) for a in A]
    r=dict(sym=sym,name=NAMES.get(sym,sym),last=round(last,2),chg=round((last/prev-1)*100,2),
           avs=avs,flags=flags,score=score,nflag=len(valid),cov=round(float((V>0).mean()),2),
           anchors=anchors,cross=cross,_df=df)
    if is_index: r['is_index']=True
    return r

stocks=[rec(s) for s in CANDS if s in series]
idxs=[rec(s,True) for s in IDX_AVWAP if s in series]

alld=set()
for r in stocks+idxs: alld|=set(r['_df'].index)
dates=sorted(alld); diso=[d.strftime('%Y-%m-%d') for d in dates]
for r in stocks+idxs:
    df=r['_df']; o=[];h=[];l=[];c=[];v=[]
    for d in dates:
        if d in df.index:
            x=df.loc[d]
            o.append(round(float(x['Open']),2));h.append(round(float(x['High']),2))
            l.append(round(float(x['Low']),2));c.append(round(float(x['Close']),2))
            v.append(int(x['Volume']) if not np.isnan(x['Volume']) else 0)
        else: o.append(None);h.append(None);l.append(None);c.append(None);v.append(0)
    r['o'],r['h'],r['l'],r['c'],r['v']=o,h,l,c,v
    del r['_df']

price_only=[]
for s in IDX_PRICE:
    try:
        d=yf.Ticker(s+'.IS').history(period='5d')
        if len(d): price_only.append(dict(sym=s,name=NAMES.get(s,s),last=round(float(d['Close'].iloc[-1]),2)))
    except Exception: pass

last_bar=diso[-1] if diso else ''
meta=dict(updated=today.strftime('%d.%m.%Y %H:%M')+' (TR)', last_bar=last_bar, n=len(stocks),
          year=str(CY), pmYM=pmYM, cmYM=cmYM, anames=ANAMES)
payload=dict(meta=meta,dates=diso,stocks=stocks,indices=idxs,price_only=price_only)
DATA_JSON=json.dumps(payload,ensure_ascii=False,separators=(',',':'))
print('Hisse:',len(stocks),'| Endeks:',len(idxs),'| Son bar:',last_bar)

TEMPLATE = r'''<!DOCTYPE html><html lang="tr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>BIST · AVWAP Panosu</title>
<style>
:root{--bg:#0d1117;--surface:#151b23;--line:#232c37;--txt:#e6edf3;--muted:#8b96a5;
--up:#22c79a;--down:#f0616d;--na:#3a4450;--gold:#e0b24a;--chip:#1f2933;}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg);color:var(--txt);
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}
.mono{font-variant-numeric:tabular-nums;font-family:ui-monospace,"SF Mono",Menlo,Consolas,monospace;}
.wrap{max-width:1180px;margin:0 auto;padding:20px 16px 60px;}
header{display:flex;flex-wrap:wrap;align-items:baseline;gap:10px 16px;
border-bottom:1px solid var(--line);padding-bottom:14px;margin-bottom:16px;}
h1{font-size:21px;margin:0;letter-spacing:.4px;font-weight:700;} h1 .b{color:var(--gold);}
.meta{color:var(--muted);font-size:12.5px;} .meta b{color:var(--txt);font-weight:600;}
.idxstrip{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 18px;}
.idx{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:9px 12px;min-width:128px;}
.idx.clk{cursor:pointer;} .idx.clk:hover{border-color:var(--gold);}
.idx .nm{font-size:11px;color:var(--muted);letter-spacing:.3px;}
.idx .pr{font-size:17px;font-weight:700;margin-top:2px;}
.idx .sub{font-size:11.5px;margin-top:3px;display:flex;gap:8px;align-items:center;}
.mini{display:inline-flex;gap:2px;} .mini i{width:7px;height:7px;border-radius:2px;display:inline-block;}
.controls{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:14px;}
.search{flex:1;min-width:200px;background:var(--surface);border:1px solid var(--line);
color:var(--txt);border-radius:9px;padding:10px 12px;font-size:14px;outline:none;}
.search:focus{border-color:var(--gold);}
.filters{display:flex;flex-wrap:wrap;gap:6px;}
.fbtn{background:var(--chip);border:1px solid var(--line);color:var(--muted);border-radius:7px;
padding:7px 11px;font-size:12.5px;cursor:pointer;transition:.12s;white-space:nowrap;}
.fbtn:hover{color:var(--txt);border-color:#33414f;}
.fbtn.on{background:var(--gold);color:#1a1206;border-color:var(--gold);font-weight:700;}
.fbtn.up.on{background:var(--up);color:#062018;border-color:var(--up);}
.fbtn.down.on{background:var(--down);color:#2a0608;border-color:var(--down);}
.count{color:var(--muted);font-size:12.5px;margin:2px 0 10px;}
table{width:100%;border-collapse:collapse;font-size:13px;}
thead th{position:sticky;top:0;background:var(--bg);color:var(--muted);font-weight:600;text-align:left;
padding:9px 8px;border-bottom:1px solid var(--line);font-size:11.5px;letter-spacing:.3px;white-space:nowrap;}
thead th.sortable{cursor:pointer;} thead th.sortable:hover{color:var(--txt);}
thead th .ar{opacity:.5;font-size:10px;} .ladhdr{padding-left:12px;}
tbody td{padding:9px 8px;border-bottom:1px solid #1a212a;}
tbody tr{cursor:pointer;} tbody tr:hover{background:var(--surface);}
.sym{font-weight:700;letter-spacing:.3px;} .nm{color:var(--muted);font-size:12px;}
.right{text-align:right;} .chg.up{color:var(--up);} .chg.down{color:var(--down);}
.score{display:inline-flex;align-items:center;justify-content:center;min-width:38px;
padding:3px 7px;border-radius:6px;font-weight:700;font-size:12px;}
.ladder{display:inline-flex;gap:3px;}
.lg{display:inline-flex;gap:3px;padding:0 4px;border-left:1px solid #283340;}
.lg:first-child{border-left:none;padding-left:0;}
.cell{width:15px;height:15px;border-radius:3px;background:var(--na);display:inline-flex;
align-items:center;justify-content:center;font-size:9px;font-weight:900;color:#0d1117;line-height:1;}
.cell.up{background:var(--up);} .cell.down{background:var(--down);}
.cell.cross{box-shadow:0 0 0 1.6px var(--gold);}
.q{display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--gold);margin-left:5px;vertical-align:middle;}
footer{margin-top:26px;color:var(--muted);font-size:12px;line-height:1.6;border-top:1px solid var(--line);padding-top:14px;}
.legend{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin-top:8px;font-size:12px;color:var(--muted);}
.legend span{display:inline-flex;align-items:center;gap:5px;}
.dotu{width:11px;height:11px;border-radius:3px;background:var(--up);display:inline-block;}
.dotd{width:11px;height:11px;border-radius:3px;background:var(--down);display:inline-block;}
.dotn{width:11px;height:11px;border-radius:3px;background:var(--na);display:inline-block;}
/* modal */
#ov{position:fixed;inset:0;background:rgba(3,6,10,.78);display:none;align-items:center;
justify-content:center;z-index:50;padding:16px;}
#ov.show{display:flex;}
.modal{background:var(--surface);border:1px solid var(--line);border-radius:14px;
width:min(940px,100%);max-height:92vh;overflow:auto;padding:16px 18px 20px;}
.mhead{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:6px;}
.mtitle{font-size:17px;font-weight:700;} .mtitle small{color:var(--muted);font-weight:500;font-size:13px;}
.close{background:var(--chip);border:1px solid var(--line);color:var(--txt);border-radius:8px;
padding:6px 12px;cursor:pointer;font-size:13px;} .close:hover{border-color:var(--gold);}
.close.on{background:var(--gold);color:#1a1206;border-color:var(--gold);font-weight:700;}
#cv{width:100%;display:block;}
.clegend{display:flex;flex-wrap:wrap;gap:8px 14px;margin-top:10px;font-size:12px;}
.clegend span{display:inline-flex;align-items:center;gap:5px;color:var(--muted);}
.clegend i{width:14px;height:3px;border-radius:2px;display:inline-block;}
.sigbar{display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin:6px 0 10px;font-size:12px;}
.sgl{color:var(--muted);margin-right:2px;}
.sgroup{display:inline-flex;gap:4px;padding:0 5px;border-left:1px solid #2a3340;}
.sgroup:first-of-type{border-left:none;padding-left:0;}
.schip{border:1px solid var(--line);background:var(--chip);color:var(--muted);border-radius:6px;
padding:3px 9px;cursor:pointer;font-size:11.5px;font-weight:700;transition:.1s;}
.schip:hover{color:var(--txt);border-color:#3a4654;}
@media(max-width:680px){.nm{display:none}.hidem{display:none}h1{font-size:18px}}
</style></head><body>
<div class="wrap">
  <header><h1>BIST · <span class="b">AVWAP</span> Panosu</h1>
  <span class="meta">Güncelleme: <b id="m-upd"></b> · Son bar: <b id="m-bar"></b> · <b id="m-n"></b> hisse · bugün kesişen: <b id="m-x" style="color:var(--gold)"></b> · <span style="color:var(--gold)">satıra tıkla → grafik</span></span></header>
  <div class="idxstrip" id="idxstrip"></div>
  <div class="controls">
    <input class="search" id="search" placeholder="Hisse ara… (sembol veya isim)">
    <div class="filters" id="filters"></div>
  </div>
  <div class="count" id="count"></div>
  <table><thead><tr>
    <th class="sortable" data-k="sym">Sembol <span class="ar"></span></th>
    <th class="hidem">İsim</th>
    <th class="sortable right" data-k="last">Fiyat <span class="ar"></span></th>
    <th class="sortable right" data-k="chg">%Değ <span class="ar"></span></th>
    <th class="sortable right" data-k="score">Skor <span class="ar"></span></th>
    <th class="ladhdr">AVWAP&nbsp; <span style="color:#56616e;font-weight:400">Bu Yıl · Geçen Ay · Bu Ay</span></th>
  </tr></thead><tbody id="tbody"></tbody></table>
  <footer><div class="legend">
    <span><i class="dotu"></i> Fiyat AVWAP üzerinde</span><span><i class="dotd"></i> AVWAP altında</span>
    <span><i class="dotn"></i> veri yok</span><span><i class="q"></i> düşük Yahoo hacim verisi</span>
    <span><span style="display:inline-flex;width:15px;height:15px;border-radius:3px;background:var(--up);align-items:center;justify-content:center;font-size:9px;font-weight:900;color:#0d1117;box-shadow:0 0 0 1.6px var(--gold)">▲</span> önceki kapanışa göre bugün o AVWAP'i kesti</span></div>
    <p>9 çapa: Yılbaşı · Yıl Yük/Düş · Geçen Ay Baş/Yük/Düş · Bu Ay Baş/Yük/Düş. Fiyat=(H+L+C)/3, her çapadan kümülatif VWAP.
    Yüksek/düşük çapaları gün-içi fitil ekstreminin olduğu güne sabit. Veri: Yahoo Finance. Yatırım tavsiyesi değildir.</p></footer>
</div>

<div id="ov"><div class="modal">
  <div class="mhead"><div class="mtitle" id="mt"></div><button class="close" id="cl">Kapat ✕</button></div>
  <div class="sigbar" id="sigbar"></div>
  <canvas id="cv"></canvas><div class="clegend" id="clg"></div>
</div></div>

<script>
const DATA=__DATA__;
const D=DATA.dates;
const ANAMES=DATA.meta.anames;
const ATYPE=['s','h','l','s','h','l','s','h','l'];
const COLORS=['#4f9dff','#ff9f40','#2ebd85','#e5484d','#a974ff','#b5835a','#ff6fb5','#9aa4b2','#e0b24a'];
const BY={}; // sym -> item
document.getElementById('m-upd').textContent=DATA.meta.updated;
document.getElementById('m-bar').textContent=DATA.meta.last_bar;
document.getElementById('m-n').textContent=DATA.meta.n;
document.getElementById('m-x').textContent=DATA.stocks.filter(s=>s.cross&&s.cross.some(c=>c)).length;

function miniLadder(f){return '<span class="mini">'+f.map(x=>'<i style="background:'+(x===1?'var(--up)':x===0?'var(--down)':'var(--na)')+'"></i>').join('')+'</span>';}
const strip=document.getElementById('idxstrip');
DATA.indices.forEach(x=>{BY[x.sym]=x;const c=x.chg>=0?'up':'down';
  strip.insertAdjacentHTML('beforeend',`<div class="idx clk" data-sym="${x.sym}"><div class="nm">${x.name} · ${x.sym}</div>
  <div class="pr mono">${x.last.toLocaleString('tr-TR')}</div>
  <div class="sub"><span class="chg ${c} mono">${x.chg>=0?'+':''}${x.chg}%</span>${miniLadder(x.flags)}<span class="mono" style="color:var(--muted)">${x.score}/${x.nflag}</span></div></div>`);});
DATA.price_only.forEach(x=>strip.insertAdjacentHTML('beforeend',`<div class="idx"><div class="nm">${x.name} · ${x.sym}</div>
  <div class="pr mono">${x.last.toLocaleString('tr-TR')}</div><div class="sub" style="color:var(--muted)">AVWAP yok (Yahoo geçmişi tek gün)</div></div>`));

const FILTERS=[['all','Tümü',''],['xup','Bugün ▲','up'],['xdn','Bugün ▼','down'],
['up9','9/9 üzeri','up'],['dn9','Tüm altı','down'],
['upY','Yıl ▲','up'],['dnY','Yıl ▼','down'],['upM','G.Ay ▲','up'],['dnM','G.Ay ▼','down'],
['upC','B.Ay ▲','up'],['dnC','B.Ay ▼','down']];
let active='all',sortK='score',sortDir=-1;
const fc=document.getElementById('filters');
FILTERS.forEach(([k,l,cl])=>{const b=document.createElement('button');
  b.className='fbtn '+cl+(k==='all'?' on':'');b.textContent=l;
  b.onclick=()=>{active=k;[...fc.children].forEach(x=>x.classList.remove('on'));b.classList.add('on');render();};
  fc.appendChild(b);});
const grp=(f,a,b,v)=>{for(let i=a;i<=b;i++)if(f[i]!==v)return false;return true;};
function pass(s){const f=s.flags;switch(active){
  case'xup':return s.cross&&s.cross.some(c=>c===1);case'xdn':return s.cross&&s.cross.some(c=>c===-1);
  case'up9':return s.score===s.nflag&&s.nflag===9;case'dn9':return s.score===0&&s.nflag===9;
  case'upY':return grp(f,0,2,1);case'dnY':return grp(f,0,2,0);
  case'upM':return grp(f,3,5,1);case'dnM':return grp(f,3,5,0);
  case'upC':return grp(f,6,8,1);case'dnC':return grp(f,6,8,0);default:return true;}}
document.querySelectorAll('th.sortable').forEach(th=>th.onclick=()=>{const k=th.dataset.k;
  if(sortK===k)sortDir*=-1;else{sortK=k;sortDir=(k==='sym')?1:-1;}render();});

function ladder(s){const cell=i=>{const f=s.flags[i];const cl=f===1?'up':f===0?'down':'';
  const cr=s.cross?s.cross[i]:null;const ar=cr===1?'▲':cr===-1?'▼':'';
  const ct=cr===1?' · bugün ↑ kesti':cr===-1?' · bugün ↓ kesti':'';
  const t=s.avs[i]!=null?`${ANAMES[i]} (${s.anchors[i]}) · AVWAP ${s.avs[i]}${ct}`:`${ANAMES[i]} · veri yok`;
  return `<span class="cell ${cl}${cr?' cross':''}" title="${t}">${ar}</span>`;};
  return `<span class="ladder"><span class="lg">${cell(0)}${cell(1)}${cell(2)}</span><span class="lg">${cell(3)}${cell(4)}${cell(5)}</span><span class="lg">${cell(6)}${cell(7)}${cell(8)}</span></span>`;}
function scoreColor(s,n){const r=n?s/n:0;return`hsl(${Math.round(r*140)} 55% 22%)`;}

const tbody=document.getElementById('tbody'),search=document.getElementById('search');
search.oninput=render;
DATA.stocks.forEach(s=>BY[s.sym]=s);
function render(){let rows=DATA.stocks.filter(pass);
  const q=search.value.trim().toLowerCase();
  if(q)rows=rows.filter(s=>s.sym.toLowerCase().includes(q)||s.name.toLowerCase().includes(q));
  rows.sort((a,b)=>{let x=a[sortK],y=b[sortK];if(sortK==='sym')return x<y?-sortDir:x>y?sortDir:0;return(x-y)*sortDir;});
  document.getElementById('count').textContent=rows.length+' hisse gösteriliyor';
  document.querySelectorAll('th.sortable .ar').forEach(a=>a.textContent='');
  const th=document.querySelector(`th.sortable[data-k="${sortK}"] .ar`);if(th)th.textContent=sortDir>0?'▲':'▼';
  tbody.innerHTML=rows.map(s=>{const c=s.chg>=0?'up':'down';
    const qd=s.cov<0.8?'<span class="q" title="Düşük hacim verisi"></span>':'';
    return `<tr data-sym="${s.sym}"><td><span class="sym">${s.sym}</span>${qd}</td>
    <td class="nm hidem">${s.name}</td><td class="right mono">${s.last.toLocaleString('tr-TR')}</td>
    <td class="right mono chg ${c}">${s.chg>=0?'+':''}${s.chg}</td>
    <td class="right"><span class="score mono" style="background:${scoreColor(s.score,s.nflag)}">${s.score}/${s.nflag}</span></td>
    <td>${ladder(s)}</td></tr>`;}).join('');}
render();

// ---- click -> chart ----
document.addEventListener('click',e=>{const r=e.target.closest('[data-sym]');if(r)openChart(r.dataset.sym);});
const ov=document.getElementById('ov');
document.getElementById('cl').onclick=()=>ov.classList.remove('show');
ov.onclick=e=>{if(e.target===ov)ov.classList.remove('show');};
document.addEventListener('keydown',e=>{if(e.key==='Escape')ov.classList.remove('show');});
let curIt=null,showBands=new Array(9).fill(false);
const sigbar=document.getElementById('sigbar');
function buildSigbar(){sigbar.innerHTML='<span class="sgl">σ bantları:</span>';
  [[0,1,2],[3,4,5],[6,7,8]].forEach(g=>{const wrap=document.createElement('span');wrap.className='sgroup';
    g.forEach(ci=>{const b=document.createElement('button');b.className='schip'+(showBands[ci]?' on':'');
      b.textContent=(ci+1);b.title=ANAMES[ci]+' ±1/2/3σ';
      if(showBands[ci]){b.style.background=COLORS[ci];b.style.borderColor=COLORS[ci];b.style.color='#0d1117';}
      b.onclick=()=>{showBands[ci]=!showBands[ci];buildSigbar();if(curIt)draw(curIt);};
      wrap.appendChild(b);});sigbar.appendChild(wrap);});}
buildSigbar();

function computeAnchorsAndLines(it){
  // valid bars
  const idx=[];for(let i=0;i<D.length;i++)if(it.c[i]!=null)idx.push(i);
  const O=idx.map(i=>it.o[i]),H=idx.map(i=>it.h[i]),L=idx.map(i=>it.l[i]),
        C=idx.map(i=>it.c[i]),V=idx.map(i=>it.v[i]),DT=idx.map(i=>D[i]);
  const n=idx.length;const tp=C.map((c,k)=>(H[k]+L[k]+C[k])/3);
  const mo=DT.map(s=>+s.slice(5,7));
  const ym=DT.map(s=>s.slice(0,7)),yr=DT.map(s=>s.slice(0,4));
  const YR=DATA.meta.year,PM=DATA.meta.pmYM,CM=DATA.meta.cmYM;
  const argmax=(arr,f)=>{let bi=-1,bv=-Infinity;for(let k=0;k<arr.length;k++){if(f(k)&&arr[k]>bv){bv=arr[k];bi=k;}}return bi;};
  const argmin=(arr,f)=>{let bi=-1,bv=Infinity;for(let k=0;k<arr.length;k++){if(f(k)&&arr[k]<bv){bv=arr[k];bi=k;}}return bi;};
  const isYear=k=>yr[k]===YR,isPrev=k=>ym[k]===PM,isCur=k=>ym[k]===CM;
  const firstYear=Math.max(0,yr.indexOf(YR)),firstPrev=ym.indexOf(PM),firstCur=ym.indexOf(CM);
  const A=[firstYear,argmax(H,isYear),argmin(L,isYear),
           firstPrev,argmax(H,isPrev),argmin(L,isPrev),
           firstCur,argmax(H,isCur),argmin(L,isCur)];
  const lines=A.map(a=>{if(a<0)return null;let pv=0,vv=0;const ln=new Array(n).fill(null);
    for(let k=a;k<n;k++){pv+=tp[k]*V[k];vv+=V[k];if(vv>0)ln[k]=pv/vv;}return ln;});
  // her capa icin AVWAP std (capadan itibaren hacim-agirlikli)
  const stds=A.map(a=>{if(a<0)return null;let pv=0,vv=0,p2=0;const sd=new Array(n).fill(null);
    for(let k=a;k<n;k++){pv+=tp[k]*V[k];vv+=V[k];p2+=tp[k]*tp[k]*V[k];
      if(vv>0){const vw=pv/vv;sd[k]=Math.sqrt(Math.max(p2/vv-vw*vw,0));}}return sd;});
  return {n,O,H,L,C,DT,mo,tp,A,lines,stds};
}

function openChart(sym){const it=BY[sym];if(!it||!it.c)return;
  document.getElementById('mt').innerHTML=`${it.name} <small>· ${it.sym} · ${it.last.toLocaleString('tr-TR')} (${it.chg>=0?'+':''}${it.chg}%)</small>`;
  const lg=document.getElementById('clg');
  lg.innerHTML=ANAMES.map((a,k)=>`<span><i style="background:${COLORS[k]}"></i>${k+1} ${a}</span>`).join('')
    +`<span><i style="background:#cbd5e1;height:8px;width:8px;border-radius:50%"></i>mum: yeşil↑ / kırmızı↓</span>`
    +`<span><i style="border-top:2px dashed #9aa4b2;height:0;width:16px"></i>kesik: seçili AVWAP ±1/2/3σ (renk = çapa)</span>`;
  ov.classList.add('show');curIt=it;
  requestAnimationFrame(()=>draw(it));
}
function draw(it){
  const M=computeAnchorsAndLines(it);
  const cv=document.getElementById('cv');
  const cssW=cv.clientWidth||880, cssH=Math.round(Math.min(480,Math.max(360,cssW*0.52)));
  const dpr=window.devicePixelRatio||1;
  cv.width=cssW*dpr;cv.height=cssH*dpr;cv.style.height=cssH+'px';
  const x=cv.getContext('2d');x.scale(dpr,dpr);x.clearRect(0,0,cssW,cssH);
  const PL=46,PR=28,PT=12,PB=24,W=cssW-PL-PR,Hh=cssH-PT-PB;
  // y-domain
  let lo=Infinity,hi=-Infinity;
  for(let k=0;k<M.n;k++){lo=Math.min(lo,M.L[k]);hi=Math.max(hi,M.H[k]);}
  M.lines.forEach(ln=>{if(ln)ln.forEach(v=>{if(v!=null){lo=Math.min(lo,v);hi=Math.max(hi,v);}});});
  for(let ci=0;ci<9;ci++){if(!showBands[ci]||!M.lines[ci]||!M.stds[ci])continue;
    for(let k=0;k<M.n;k++){const v=M.lines[ci][k],s=M.stds[ci][k];if(v!=null&&s!=null){lo=Math.min(lo,v-3*s);hi=Math.max(hi,v+3*s);}}}
  const pad=(hi-lo)*0.05;lo-=pad;hi+=pad;
  const X=k=>PL+(M.n<=1?W/2:k*(W/(M.n-1)));
  const Y=v=>PT+Hh-(v-lo)/(hi-lo)*Hh;
  // grid + y labels
  x.font='11px ui-monospace,monospace';x.textBaseline='middle';
  for(let g=0;g<=4;g++){const v=lo+(hi-lo)*g/4,yy=Y(v);
    x.strokeStyle='#1c242e';x.beginPath();x.moveTo(PL,yy);x.lineTo(cssW-PR,yy);x.stroke();
    x.fillStyle='#6b7785';x.textAlign='right';x.fillText(v.toFixed(2),PL-6,yy);}
  // month labels
  x.textAlign='center';x.textBaseline='top';
  for(let k=0;k<M.n;k++){if(k===0||M.mo[k]!==M.mo[k-1]){
    const mn=['','Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara'][M.mo[k]];
    x.fillStyle='#6b7785';x.fillText(mn,X(k),cssH-PB+6);
    x.strokeStyle='#161d26';x.beginPath();x.moveTo(X(k),PT);x.lineTo(X(k),PT+Hh);x.stroke();}}
  // candles
  const bw=Math.max(1.2,Math.min(6,W/M.n*0.62));
  for(let k=0;k<M.n;k++){const up=M.C[k]>=M.O[k];const col=up?'#22c79a':'#f0616d';
    x.strokeStyle=col;x.fillStyle=col;x.lineWidth=1;
    x.beginPath();x.moveTo(X(k),Y(M.H[k]));x.lineTo(X(k),Y(M.L[k]));x.stroke();
    const yo=Y(M.O[k]),yc=Y(M.C[k]);x.fillRect(X(k)-bw/2,Math.min(yo,yc),bw,Math.max(1,Math.abs(yc-yo)));}
  // AVWAP std bantlari (her aktif capa, kendi renginde kesik cizgi)
  {const act=[];for(let ci=0;ci<9;ci++)if(showBands[ci])act.push(ci);const onlyOne=act.length===1;
   act.forEach(ci=>{const vw=M.lines[ci],sd=M.stds[ci];if(!vw||!sd)return;
     [1,2,3].forEach((m,mi)=>{const al=[0.62,0.42,0.28][mi];
       [1,-1].forEach(sgn=>{x.setLineDash([4,4]);x.globalAlpha=al;x.strokeStyle=COLORS[ci];x.lineWidth=1;
         x.beginPath();let st=false,lastY=null;
         for(let k=0;k<M.n;k++){const v=vw[k],s=sd[k];if(v==null||s==null)continue;
           const py=Y(v+sgn*m*s);lastY=py;if(!st){x.moveTo(X(k),py);st=true;}else x.lineTo(X(k),py);}
         x.stroke();x.globalAlpha=1;x.setLineDash([]);
         if(onlyOne&&lastY!=null){x.fillStyle=COLORS[ci];x.font='10px ui-monospace,monospace';
           x.textAlign='left';x.textBaseline='middle';x.fillText((sgn>0?'+':'−')+m+'σ',cssW-PR+2,lastY);}
       });});});}
  // avwap lines
  M.lines.forEach((ln,ci)=>{if(!ln)return;x.strokeStyle=COLORS[ci];x.lineWidth=1.4;x.beginPath();let started=false;
    for(let k=0;k<M.n;k++){if(ln[k]==null)continue;const px=X(k),py=Y(ln[k]);
      if(!started){x.moveTo(px,py);started=true;}else x.lineTo(px,py);}x.stroke();});
  // markers at wick tips
  M.A.forEach((a,ci)=>{if(a<0)return;const t=ATYPE[ci];const px=X(a);
    let py,shape;if(t==='h'){py=Y(M.H[a]);shape='down';}else if(t==='l'){py=Y(M.L[a]);shape='up';}
    else{py=Y(M.tp[a]);shape='dot';}
    x.fillStyle=COLORS[ci];x.strokeStyle='#fff';x.lineWidth=1;const r=5;
    x.beginPath();
    if(shape==='dot'){x.arc(px,py,r-0.5,0,7);}
    else if(shape==='up'){x.moveTo(px,py-r);x.lineTo(px-r,py+r);x.lineTo(px+r,py+r);x.closePath();}
    else{x.moveTo(px,py+r);x.lineTo(px-r,py-r);x.lineTo(px+r,py-r);x.closePath();}
    x.fill();x.stroke();});
}
window.addEventListener('resize',()=>{if(ov.classList.contains('show')&&curIt)draw(curIt);});
</script></body></html>'''

html=TEMPLATE.replace('__DATA__',DATA_JSON)
os.makedirs('public',exist_ok=True)
open('public/index.html','w',encoding='utf-8').write(html)
print('public/index.html yazildi (%d KB)'%(len(html)//1024))
