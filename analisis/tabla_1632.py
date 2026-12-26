"""Tabla cerrada de la carta de Siruela de 1632, sacada solo de resultados/transcripcion_v1_trabajo.txt.
No se cambia: lo que se corrija después va en un archivo nuevo."""
FORMA = {'i':'i con punto','=':'dos rayas','7':'siete sin cruzar','f':'siete cruzado','a':'o con rasgo a la derecha','l':'ele con lazo',
 'q':'q','d':'d con lazo, vuelta','p':'q cruzada (fi)','y':'y de caído largo','e':'e con raya baja','o':'o cruzada por una raya',
 'b':'6 de asta recta','r':'3 con lazo arriba','g':'6 con rasgo ondulado','E':'sigma','c':'e con cola hacia abajo','+':'cruz','s':'ese larga'}
VALOR = {'i':'u','=':'n','7':'g','f':'f','a':'e','l':'t','q':'i','d':'l','p':'h','y':'o','e':'m','o':'p','b':'b','r':'r','g':'d','E':'c','c':'s','+':'a','s':'q'}
MARCA = {"s'":'que', "d'":'ll', "='":'ñ'}   # la marca alta
def leer(t):
    s='';i=0
    while i<len(t):
        c=t[i]
        if t[i:i+2] in MARCA: s+=MARCA[t[i:i+2]]; i+=2; continue
        if c=='{': j=t.index('}',i); s+=t[i:j+1]; i=j+1; continue
        s+=VALOR.get(c,c if c in " []%" else '?'); i+=1
    return s
if __name__=='__main__':
    import sys
    for l in open(sys.argv[1],encoding='utf8'):
        if l[0]!='#' and l.strip(): n,t=l.rstrip('\n').split(' ',1); print(n,leer(t))
