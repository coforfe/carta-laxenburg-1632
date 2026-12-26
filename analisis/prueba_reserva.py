"""Prueba 1: la tabla cerrada, sin cambios, en la reserva. Uso: python3 -I analisis/prueba_reserva.py .
Naturalidad por cuartetos de letras del Quijote, contra 1.000 tablas barajadas; signos sin valor; palabras conocidas."""
import sys,re,random,json,math,unicodedata
from collections import Counter
from pathlib import Path
R=Path(sys.argv[1]); sys.path.insert(0,str(R/'analisis')); import tabla_1632 as T
SEED=20320001
def lim(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','\1')) if c.isalpha() or c=='\1').replace('\1','ñ').replace('v','u').replace('j','i')
Q=(R/'datos/referencia/pg2000_es_quijote.txt').read_text(encoding='utf8'); W=Counter(lim(w) for w in re.findall(r'\w+',Q)); W.pop('',None)
q=lim(Q); G=Counter(q[i:i+4] for i in range(len(q)-3)); G3=Counter(q[i:i+3] for i in range(len(q)-2))
def nat(s): return sum(math.log10((G[s[i:i+4]]+.1)/(G3[s[i:i+3]]+3)) for i in range(len(s)-3))/max(1,len(s)-3)
L=[l.rstrip('\n').split(' ',1)[1] for l in open(R/'resultados/transcripcion_v1_reserva.txt',encoding='utf8') if l[0]!='#']
L=[re.sub(r'\{.*?\}|%','',l) for l in L]; J=''.join(L).replace(' ','')
def dec(t,V):
    s='';i=0
    while i<len(t):
        if t[i:i+2] in T.MARCA: s+=T.MARCA[t[i:i+2]];i+=2;continue
        if t[i]!="'": s+=V.get(t[i],'?')
        i+=1
    return s
signos=[c for c in J if c!="'"]; sin=Counter(c for c in signos if c not in T.VALOR); marca=sum(J.count(c+"'") for c in 'rqi')
val=nat(lim(dec(J,T.VALOR).replace('?','')))
rng=random.Random(SEED); K=list(T.VALOR); B=[]
for _ in range(1000):
    v=list(T.VALOR.values()); rng.shuffle(v); B.append(nat(lim(dec(J,dict(zip(K,v))).replace('?',''))))
# palabras: se quitan las de fin de renglón cortado; se parten las pegadas
def corta(w):
    best={0:0}
    for i in range(1,len(w)+1):
        c=[best[j] for j in range(i) if j in best and W[w[j:i]]>=(3 if i-j>2 else 200)]
        if c: best[i]=min(c)+1
    return len(w) in best
def voc(V):
    ok=n=0
    for l in open(R/'resultados/transcripcion_v1_reserva.txt',encoding='utf8'):
        if l[0]=='#': continue
        t=re.sub(r'\{.*?\}',' ',l.rstrip('\n').split(' ',1)[1]); ws=t.split(); ws=ws[:-1] if t.endswith('%') else ws
        for w in ws:
            d=dec(w,V)
            if len(d)<3: continue
            n+=1; ok+=('?' not in d) and corta(lim(d))
    return ok,n
ok,n=voc(T.VALOR); bv=[]
for _ in range(200):
    v=list(T.VALOR.values()); rng.shuffle(v); a,b=voc(dict(zip(K,v))); bv.append(a/max(1,b))
# control positivo: trozos del Quijote del mismo largo, 3 % de letras cambiadas
al='abcdefghilmnopqrstu'; P=[]
for _ in range(200):
    i=rng.randrange(len(q)-len(signos)); P.append(nat(''.join(rng.choice(al) if rng.random()<.03 else c for c in q[i:i+len(signos)])))
res=dict(signos=len(signos),sin_valor=dict(sin),marcas_sin_valor=marca,naturalidad=round(val,3),barajadas_mejor=round(max(B),3),barajadas_media=round(sum(B)/1000,3),
 control_quijote=[round(min(P),3),round(sum(P)/200,3),round(max(P),3)],palabras=f'{ok}/{n}',palabras_barajadas_mejor=round(max(bv),3))
(R/'resultados/prueba1_reserva.json').write_text(json.dumps(res,ensure_ascii=False,indent=1)+'\n',encoding='utf8'); print(res)
