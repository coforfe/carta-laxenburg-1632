# La carta del conde de Siruela al cardenal Borja, Laxenburg, junio de 1632

**En pocas líneas.** La carta está **leída** entera. Es un alfabeto sencillo: un signo por letra, con espacios entre palabras. Un confidente de Ancona cuenta que un francés llegado de Constantinopla monta
un correo secreto por Ragusa para las cartas de Francia, y Siruela propone apoderarse de alguno de esos despachos.

Estudio histórico y lingüístico. «Cifra» y «clave» se refieren a la escritura de esta carta de hace casi cuatro siglos.

## El documento

- BNE, Mss/2364, ff. 68r-69r. 52 líneas con cifra (15 + 31 + 6), 1.165 signos, 22 formas distintas; hay además tres números en claro.
- **Lugar:** el papel dice «Laxemburg» (comprobado). Es Laxenburg, residencia imperial junto a Viena (inferido): la carta habla de estar esos días con el emperador, y la de julio, de la misma firma, es de Viena.
  El inventario de la BNE y Cyphersolver dicen Luxemburgo.
- **Fecha:** junio de 1632. El día parece un 4; también podría ser un 9.
- **Autor:** la firma parece «de Seruela» y una anotación de la época, en el dorso del f. 73, dice «El C. de Siruela» (inferido: el conde de Siruela).

## El sistema

- Cada signo vale una letra. No hay sílabas, ni signos que valgan palabras, salvo «que».
- Una marca alta detrás del signo lo cambia: `s'` que, `d'` ll, `='` ñ, `r'` rr (esta última, inferida). En dos palabras hay una marca sin explicar («república», «busquen»).
- `b` vale b y v. La u vale también v.
- `z`, `x` salen una vez cada una («quizá», «embajador»): inferidas. `J` sale dos veces y la confirma el nombre «Juan».

| Letra | a | b, v | c, ç | d | e | f | g | h | i | j | l |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Signo** | + | b | E | g | a | f | 7 | p | q | J | d |

| Letra | m | n | o | p | q | r | s | t | u | x | z |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Signo** | e | = | y | o | s | r | c | l | i | x | z |

Los signos se nombran por su forma; la descripción de cada uno está en `analisis/tabla_1632.py`.

## Pruebas

### Prueba 1 · La tabla cerrada, en lo que no se había usado (2026-12-26)

- **Scripts:** `analisis/tabla_1632.py`, `analisis/prueba_reserva.py`. **Semilla:** 20320001. **Orden:** `python3 -I analisis/prueba_reserva.py .`
- **Resultados:** `resultados/prueba1_reserva.json`. **Predicción sellada:** `resultados/prediccion_1.md`, commit 7a4df65.

**Antes de mirar.** Tabla sacada de 28 líneas. Reserva: las otras 24, f. 68v, líneas 8 a 31.

| Qué se mide | Esperaba | Resultado | ¿Se cumple? |
|:---|:---:|:---:|:---:|
| Signos sin valor | menos del 2 % | 3 de 538 (0,6 %) | sí |
| Naturalidad del castellano | mejor que 1.000 tablas barajadas | −0,98; la mejor barajada, −1,64 | sí |
| Palabras conocidas | 75 % o más | 55 de 82 (67 %) | **no** |

- El Quijote, tratado igual, da entre −1,05 y −0,79. Con tablas barajadas, las palabras conocidas no pasan del 11 %.
- **La tercera previsión falló.** Muchas de las que no se reconocen son trozos de palabra cortada al empezar renglón («pachos», «biado»), formas de la época («llebe», «quales») o nombres («raguca»). El
  criterio estaba mal pensado, pero no se cambia después de verlo.

**Límite.** Quien transcribió la reserva ya conocía la tabla. No es una prueba a ciegas. Un solo lector.

### Segunda comprobación · Las notas de la época en las otras dos cartas

| Folio | Lo que da la tabla | Nota al margen, de la época |
|:---:|:---|:---|
| 72r | Juan sturani (la J, por el sentido) | «…n esturani» |
| 67r | Torquato [Bonar?eli, cónsul de aquella] ciudad | «…onarseli cónsul … lla ciud.» |

**Límite.** Antes de sacar la clave había visto las notas de pasada en el visor, sin leerlas bien. No se usaron. En el f. 67r la cifra está tachada y se lee con dificultad; el apellido queda dudoso.

## Lo que dice la parte en cifra

Puntuación, tildes y palabras separadas, nuestras. Entre corchetes, lo que tapa el pliegue o falta.

> *Un gentilhombre* (tachado) Raguces, habitante en Ancona, a quien he tratado y tengo por hombre de bien y afecto a España, como por la mayor parte son los de aquella nación, escribe a un hermano suyo que está
> en Viena, mi confidente, de quien el emperador hace caudal y se ha servido en Levante, para que me descifre y lea la carta, estas palabras traducidas de italiano:
>
> «El otro día llegó a este puerto un francés llamado Mosiur Seches, con una tartana en que ha venido desde Constantinopla en 36 días. Está haciendo la cuarentena en el lazareto, desde donde me envió a llama[r] a
> mí y a otro gentilhombre ragucés, para decirnos que quiere en[viar] luego una barca a Raguza con d[es]pachos para la república; y que demás de esto desea mantener aquí otras dos, pagándolas un tan[to] al
> año, las cuales sirvan de l[le]var cartas a Raguza cada 15 d[ías]; y que en Raguza la busquen 12 correos que desde allí lleve[n] las dichas cartas a Constantinopla. De es[to] y de otras particularidades que
> n[os] ha dicho se saca que no deben de f[al]tar máquinas, porque añade no s[é] qué de la armada turquesca, y ha [en]viado desde aquí muchas cartas de su rey para el papa y su emb[a]jador en Roma.»
>
> Cosas son que por junto nadie [las] ignora, pero quizá convendr[á] hacer alguna diligencia para saber más en particular lo que [pa]sa; y teniendo como podré m[an]tener por medio de esta person[a] noticia de
> cómo y cuándo pa[r]ten estos despachos, no ser[á] dificultoso, en mar o en tier[ra], coger alguno. *Vuestra Eminencia mire lo que quiere que* yo le diga, porque entretanto sólo le escribo que no suelte de la
> mano la plática, y que procure desentrañarle y sacarle [al] francés cuanto pudiere.

- **Dónde acaba la cita del italiano** no está marcado en el papel: es interpretación nuestra.
- **El confidente** de Ancona puede ser el Juan Sturani de la carta de julio, y el «hermano» de Viena, el que allí le advierte de un peligro (inferido).
- **«Aquí otras dos»:** tras «aqu» el pliegue tapa el final.

- **Matteo Sturani**, ragusano, sirvió desde 1624 en la correspondencia secreta del emperador con Constantinopla (Szabados, 2023). Puede ser el hermano de Viena (inferido, probable). No hay fuente que lo diga.
- La lectura comentada, en [español](lectura_carta_laxenburg_1632.md) y en [inglés](lectura_carta_laxenburg_1632.en.md).

## Lecturas anteriores

No hemos encontrado ninguna: cinco búsquedas en internet y la ficha 11986 de Cyphersolver, abierta. **NO VERIFICADO:** ediciones impresas y los papeles de Borja en otros archivos. La carta de julio dice que al
cardenal le había llegado la cifra, así que en su día la leyó; no hemos visto esa copia.
