"""Escribe en los dos README la clave y el texto de la lectura, entre sus marcas <!-- … -->. Uso: python3 -I analisis/clave_en_readme.py .
Los valores salen de tabla_1632_v2.py y las cuentas, de las transcripciones: no se corrigen a mano."""
import sys,re
from pathlib import Path
from collections import Counter
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis')); import tabla_1632_v2 as T
def lin(f): return [re.sub(r'\{.*?\}','',l.rstrip('\n').split(' ',1)[1]) for l in open(R/'resultados'/f,encoding='utf8') if l[0]!='#']
J=' '.join(lin('transcripcion_v1_trabajo.txt')+lin('transcripcion_v2_reserva.txt')); N=Counter(c for c in J if c not in " []%'"); M=Counter(re.findall(r".'",J)); tot=sum(N.values()); miles=f'{tot:,}'.replace(',','.'); assert (tot,len(N))==(1165,22),(tot,len(N))
FORMA={'+':('una cruz','a cross'),'b':('un 6 de asta recta','a 6 with a straight stem'),'E':('una sigma, Σ','a sigma, Σ'),'g':('un 6 con el asta ondulada','a 6 with a wavy stem'),'a':('una o con un rasgo a la derecha','an o with a stroke to the right'),'f':('un 7 cruzado','a crossed 7'),
 '7':('un 7 sin cruzar, con un gancho abajo','an uncrossed 7, with a hook below'),'p':('una o cruzada de arriba abajo, φ','an o crossed from top to bottom, φ'),'q':('una q','a q'),'J':('una j larga','a long j'),'d':('una d vuelta, con lazo','a reversed d, with a loop'),'e':('una o con una raya debajo','an o with a line below'),
 '=':('dos rayas','two lines'),'y':('una y de caído largo','a y with a long tail'),'o':('una o cruzada de lado a lado','an o crossed from side to side'),'s':('una s larga','a long s'),'r':('un 3 de cabeza grande','a 3 with a large head'),'c':('una e con la cola hacia abajo','an e with its tail downwards'),
 'l':('una l con lazo','an l with a loop'),'i':('una i','an i'),'x':('una equis redonda','a rounded x'),'z':('una z','a z')}
VAL={'b':'b, v','E':'c, ç','i':'u, v'}; assert set(N)==set(FORMA)==set(T.VALOR),(set(T.VALOR)^set(FORMA))
MAR=[("s'",'que'),("d'",'ll'),("='",'ñ'),("r'",'rr')]; assert all(T.MARCA[a]==b for a,b in MAR); sinx=sum(M[a] for a in T.ACENTO)
def bloque(lang):
    e=lang=='es'; t=lambda a,b:a if e else b
    fila=lambda s:f"| **{VAL.get(s,T.VALOR[s])}** | {FORMA[s][0 if e else 1]} | `{s}` | {N[s]} |"
    orden=sorted(N,key=lambda s:T.VALOR[s])
    return f'''## {t("La clave y el sistema de cifrado","The key and the cipher system")}

{t("**Qué sistema es.** Una **sustitución simple**: cada letra se cambia siempre por el mismo signo. Es el más sencillo de los que hemos visto en estas cartas. No hay sílabas ni una lista de palabras con signo propio, y las palabras van casi siempre separadas. Los números y algunas palabras se dejan en claro. Siruela lo llama «zifrilla».","**What system it is.** A **simple substitution**: each letter is always replaced by the same sign. It is the plainest of those we have seen in these letters. There are no syllables and no list of words with their own sign, and the words are nearly always kept apart. Numbers and a few words are left in clear. Siruela calls it a “zifrilla”, a little cipher.")}

{t("**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** a partir de la propia carta, por las palabras cortas que se repiten.","**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** from the letter itself, through the short words that keep coming back.")}

![{t("Cartilla con una foto de cada signo y, debajo en rojo, la letra que vale","Chart with a photo of each sign and, below in red, the letter it stands for")}](docs/img/cartilla.jpg)

*{t("Un ejemplo de cada signo, en orden alfabético, y los cuatro que llevan una marca alta: que, ll, ñ, rr. Fotos: Biblioteca Nacional de España, Mss/2364, ff. 68-69, CC BY 4.0; recortadas y ampliadas.","One example of each sign, in alphabetical order, and the four that carry a high mark: que, ll, ñ, rr. Photos: Biblioteca Nacional de España, Mss/2364, ff. 68-69, CC BY 4.0; cropped and enlarged.")}*

**{t("1. Las letras.","1. The letters.")}** {t(f"En la carta hay {miles} signos en cifra, de {len(N)} formas. «En los archivos» es el carácter con que los hemos transcrito.",f"The letter has {tot:,} signs in cipher, of {len(N)} shapes. “In the files” is the character we have used to transcribe them.")}

| {t("Letra","Letter")} | {t("Cómo es el signo","What the sign looks like")} | {t("En los archivos","In the files")} | {t("Veces","Times")} |
|:---:|:---|:---:|:---:|
{chr(10).join(fila(s) for s in orden)}

**{t("2. La marca alta.","2. The high mark.")}** {t("Una coma o un rasgo pequeño, arriba y detrás del signo, lo cambia:","A comma or small stroke, above and after the sign, changes it:")}

| {t("Signo con marca","Marked sign")} | {t("Vale","Stands for")} | {t("Veces","Times")} |
|:---:|:---:|:---:|
{chr(10).join(f"| `{a}` | {b} | {M[a]} |" for a,b in MAR)}

{t(f"En {sinx} sitios la marca no parece cambiar nada, en «republica» y en «busquen», y no sabemos por qué está.",f"In {sinx} places the mark does not seem to change anything, in “republica” and in “busquen”, and we do not know why it is there.")}

![{t("Una línea en cifra de la carta y, debajo de cada signo, su letra: el frances quanto pudiere","A line of cipher from the letter with its letter below each sign: el frances quanto pudiere")}](docs/img/linea.jpg)

*{t("Folio 69r: «el frances quanto pudiere». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/2364, CC BY 4.0; recortada y con los valores añadidos.","Folio 69r: “el frances quanto pudiere” (the Frenchman all he can). In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/2364, CC BY 4.0; cropped, with the values added.")}*

{t("**Cuánta seguridad hay.** La tabla se cerró con 28 líneas y funcionó en las otras 24. Después se añadieron `J`, que confirma el nombre «Juan» de otra carta; `z` y `x`, que salen una vez cada una y son inferidas («quiza», «embaxador»); y `r'`, también inferida.","**How certain it is.** The table was closed using 28 lines and worked on the other 24. Added afterwards were `J`, confirmed by the name “Juan” in another letter; `z` and `x`, which occur once each and are inferred (“quiza”, “embaxador”); and `r'`, also inferred.")}
'''
def sec(f,a):
    t=(R/f).read_text(encoding='utf8').split(a+'\n')[1].split('\n## ')[0]
    return [re.sub(r' \([a-h]\)','',' '.join(x.split())) for x in t.split('\n\n') if x.strip() and not x.strip().startswith('- ')]
def texto(lang):
    a=sec('lectura_carta_laxenburg_1632.md','## Texto'); b=iter(x for x in sec('lectura_carta_laxenburg_1632.en.md','## In English') if not re.fullmatch(r'\*[^*]+\*',x)); f=[]
    for x in a: f.append(f"| {x} | {({'**Sin cifra**':'**In clear**','**En cifra**':'**In cipher**'})[x] if x.startswith('**') else next(b)} |")
    assert next(b,None) is None
    return '| '+('Español | Inglés' if lang=='es' else 'Spanish | English')+' |\n|:---|:---|\n'+'\n'.join(f)
if __name__=='__main__':
    for lang,f in (('es','README.es.md'),('en','README.md')):
        p=R/f; t=p.read_text(encoding='utf8')
        for m,c in (('clave',bloque(lang)),('texto',texto(lang)+'\n')):
            a,b=f'<!-- {m} -->',f'<!-- /{m} -->'; assert t.count(a)==t.count(b)==1; t=t[:t.index(a)+len(a)]+'\n'+c+'\n'+t[t.index(b):]
        p.write_text(t,encoding='utf8'); print(f,'clave y texto escritos')
