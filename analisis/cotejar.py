"""Comprueba, letra a letra, que la edición es lo que da la tabla v2. Uso: python3 -I analisis/cotejar.py ."""
import sys,re
from pathlib import Path
R=Path(sys.argv[1]); sys.path.insert(0,str(R/'analisis')); import tabla_1632_v2 as T
def carga(f): return {l.split(' ',1)[0]:l.rstrip('\n').split(' ',1)[1] for l in open(R/'resultados'/f,encoding='utf8') if l[0]!='#'}
S={**carga('transcripcion_v1_trabajo.txt'),**carga('transcripcion_v2_reserva.txt')}; E=carga('edicion_v1.txt'); assert S.keys()==E.keys()
n=d=0
for k in E:
    a=re.sub(r'[ %]','',T.leer(S[k])); b=re.sub(r'<.*?>|[ {}]','',E[k]).replace('{','')
    n+=1
    if a!=b: d+=1; print(k,a,'|',b)
sg=[c for k in S for c in re.sub(r'\{.*?\}',"",S[k]) if c not in " []%'"]
print('líneas',n,'distintas',d,'· signos',len(sg),'· formas',len(set(sg)))
for k,t in carga('transcripcion_v1_otras_cartas.txt').items(): print(k,T.leer(t))
