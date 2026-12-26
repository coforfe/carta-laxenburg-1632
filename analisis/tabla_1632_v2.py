"""Tabla ampliada tras la prueba 1: la cerrada más lo que aparece en la reserva y en las otras cartas."""
import tabla_1632 as T1
VALOR=dict(T1.VALOR); MARCA=dict(T1.MARCA)
VALOR.update({'z':'z','x':'x','J':'j'})   # J, comprobado (f. 72r, «Juan»); z y x, inferidos (una vez cada uno: «quiza», «embaxador»)
MARCA.update({"r'":'rr'})                  # inferido: «cor-reos» y «rei» (dos veces)
ACENTO=("q'","i'")                         # marca sin explicar: «republica», «busquen»; no cambia la letra
def leer(t):
    s='';i=0
    while i<len(t):
        c=t[i]
        if t[i:i+2] in MARCA: s+=MARCA[t[i:i+2]]; i+=2; continue
        if t[i:i+2] in ACENTO: s+=VALOR[c]; i+=2; continue
        if c=='{': j=t.index('}',i); s+=t[i+1:j]; i=j+1; continue
        s+=VALOR.get(c,c if c in " []%?" else '?'); i+=1
    return s
