"""¿Las dos lecturas llevan el texto en cifra igual, letra a letra, que la edición? Uso: python3 -I analisis/comprobar_lecturas.py ."""
import sys,re,unicodedata
from pathlib import Path
R=Path(sys.argv[1]).resolve()
def norma(s):
    s=s.lower().replace('ñ','\1'); s=''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() or c=='\1'); return s.replace('v','u')
ed=' '.join(l.split(' ',1)[1] for l in open(R/'resultados/edicion_v1.txt',encoding='utf8') if l[0]!='#')
E=norma(re.sub(r'<.*?>|\[.*?\]|\{.*?\}','',ed)); T=[]
for f,a,b in (('lectura_carta_laxenburg_1632.md','**En cifra**','**Sin cifra**'),('lectura_carta_laxenburg_1632.en.md','**In cipher**','**In clear**')):
    t=(R/f).read_text(encoding='utf8'); i=t.index(a)+len(a); x=t[i:t.index(b,i)]; T.append(x.strip())
    x=norma(re.sub(r'\([a-h]\)|\[.*?\]|\{.*?\}|\*.*?\*','',x,flags=re.S))
    enl=[m for m in re.findall(r'\]\((?!http)([^)]+)\)',t) if not (R/m).exists()]
    d=next((k for k in range(min(len(x),len(E))) if x[k]!=E[k]),None)
    print(f,'igual que la edición:',x==E,'' if x==E else (E[max(0,d-15):d+15],x[max(0,d-15):d+15]),'· letras',len(E),'· enlaces rotos',enl)
print('mismo texto en las dos:',T[0]==T[1])
