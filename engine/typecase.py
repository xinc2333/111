"""Optical edition. Pillow for rasterisation, HarfBuzz for the actual GPOS pairs."""
from pathlib import Path
from functools import lru_cache
from PIL import ImageFont
import uharfbuzz as hb
STOCK=Path('assets/edition')
SANS='C:/Windows/Fonts/NotoSansSC-VF'
SERIF='C:/Windows/Fonts/NotoSerifSC-VF'
ROMAN='cormorant_roman'
MONO='ibmplexmono'
JP='shipporimincho'
cases={}
for k,w in {'sc':485,'sans':450,'bold':675,'heavy':790,'display':720,'ui':445,'uiB':650,
            'sym':500,'math':500,'grotesk':480,'headline':655,'lead':760,'light':365,
            'body400':400,'body500':500,'body700':700,'butter':690,'narrow':710}.items():
    cases[k]=(SANS,[w])
for k in ('kai','brush','xiaowei','book'):cases[k]=(SERIF,[560])
for k in ('jp','jp500','mincho'):cases[k]=(JP,None)
for k in ('mono','mb','figures','term'):cases[k]=(MONO,None)
for k in ('en','roman','contrast','title600'):cases[k]=(ROMAN,[660 if k=='contrast' else 595])
for k in ('it','italic'):cases[k]=('cormorantgaramond',[615])
cases['facsimile']=('bodonimoda',[565,10])
FONTS={k:Path(f+'.ttf').name for k,(f,w) in cases.items()}
loaded=set()
missing=set()
texts=set()
def path(k):
    return (STOCK/(cases[k][0]+'.ttf')).resolve()
@lru_cache(None)
def font(k,size):
    p=path(k)
    f=ImageFont.truetype(str(p),size)
    weights=cases[k][1]
    if weights:f.set_variation_by_axes(weights)
    loaded.add((p.name,int(size)))
    return f
@lru_cache(None)
def hface(name):
    return hb.Face((STOCK/(name+'.ttf')).read_bytes())
@lru_cache(None)
def hfont(k):
    f,axes=cases[k]
    face=hface(f)
    out=hb.Font(face)
    if axes:out.set_variations({'wght':axes[0]})
    return out
@lru_cache(None)
def select(k,ch):
    n=ord(ch)
    if n<127:return k
    for key in (k,'sc','book','mincho','figures','roman'):
        if hfont(key).get_nominal_glyph(n):return key
    missing.add(ch)
    return 'sym'
@lru_cache(40000)
def advance(k,ch,after):
    ft=hfont(k)
    glyph=ft.get_nominal_glyph(ord(ch))
    if glyph is None:return 1.
    unit=ft.face.upem
    adv=ft.get_glyph_h_advance(glyph)/unit
    if not after or ord(ch)>0x2fff or ord(after)>0x2fff or cases[k][0]==MONO:return adv
    b=hb.Buffer();b.add_str(ch+after);b.guess_segment_properties()
    hb.shape(ft,b,{'kern':True,'liga':False,'clig':False,'calt':False})
    g=b.glyph_positions
    return g[0].x_advance/unit if len(g)==2 else adv
def layout(a,txt,k,res):
    res=max(112,int(res))
    texts.add(txt)
    roles=[select(k,ch) for ch in txt]
    gs=[]
    for i,(ch,r) in enumerate(zip(txt,roles)):
        g=a.glyph(r,ch,res)
        nextch=txt[i+1] if i+1<len(txt) and roles[i+1]==r else ''
        gs.append((advance(r,ch,nextch),*g[1:]))
    return gs,sum(g[0] for g in gs)
