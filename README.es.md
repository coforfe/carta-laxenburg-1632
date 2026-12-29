# La carta del conde de Siruela desde Laxenburg, 1632: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1524-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1632).

> **Estado: la clave está encontrada y la carta se lee entera.** La clave se sacó de una parte de la carta y se comprobó en otra guardada aparte. Quedan algunas palabras tapadas por el pliegue del libro. Falta que la revise una persona experta. [Aquí está la lectura](lectura_carta_laxenburg_1632.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dice](#qué-dice-la-carta-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 26 de diciembre de 2026.*

En junio de 1632 el conde de Siruela escribió desde Laxenburg, cerca de Viena, al cardenal Gaspar de Borja, embajador de España en Roma. La parte importante va en cifra. La carta se conserva en la Biblioteca Nacional de España (Mss/2364, ff. 68-69). Hemos buscado lecturas anteriores y no hemos encontrado ninguna, sin agotar la búsqueda; no se han mirado archivos ni ediciones impresas.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVII.

![La primera página de la carta: catorce renglones en castellano y, debajo, quince en signos; un recuadro rojo marca uno](docs/img/carta_siruela.jpg)

*Folio 68r. Arriba, castellano corriente; debajo, la cifra. El recuadro marca el renglón «El otro dia llago [llegó] a este puer[to]». Foto: Biblioteca Nacional de España, Mss/2364, CC BY 4.0; recortada y con la marca añadida.*

### Lo que sabemos

- **De qué trata.** Un ragusano que vive en Ancona avisa a su hermano, que está en Viena. Ha llegado de Constantinopla un francés, «mosiur Seches», que quiere montar un correo secreto: barcas de Ancona a Ragusa cada 15 días y doce correos de allí a Constantinopla. También ha enviado muchas cartas del rey de Francia para el papa y para su embajador en Roma. Siruela propone apoderarse de alguno de esos despachos.
- **El sistema es sencillo:** un signo por letra, con las palabras separadas.
- **La clave funciona en texto que no se usó para hacerla.** En las 24 líneas reservadas solo quedaron sin valor 3 signos de 538, y el castellano que sale es más natural que con 1.000 claves barajadas (prueba 1).
- **Dos notas de la época la confirman.** En otras dos cartas del mismo tomo hay nombres con la misma cifra. La clave da «Juan sturani» y «Torquato B[…], consul», y alguien anotó al lado «[…]n esturani» y «[…]onarseli consul».

### Lo que no sabemos

- **Las palabras que tapa el pliegue.** Van entre corchetes, puestas por el sentido.
- **Quién era «mosiur Seches».**
- **Si el hermano de Viena era Matteo Sturani,** un ragusano que servía en la correspondencia secreta del emperador. Es probable, pero inferido: ninguna fuente que hayamos visto lo dice.
- **El día exacto.** Parece 4 de junio; podría ser 9.
- **Cuánto falla la transcripción.** La hizo un solo lector, un modelo de Claude, que ya conocía la clave al copiar la parte reservada.

**El lugar.** El inventario de la Biblioteca y Cyphersolver dicen Luxemburgo. El papel dice «Laxemburg»: es Laxenburg, residencia imperial junto a Viena (inferido). La carta habla de estar con el emperador, y la siguiente es de Viena.

Es un proyecto hermano de las cartas de Londres de [1687](https://github.com/coforfe/carta-londres-1687) y [1624](https://github.com/coforfe/carta-londres-1624), de las de 1575 de [París](https://github.com/coforfe/carta-paris-1575) y del [duque de Gandía](https://github.com/coforfe/carta-gandia-1575), de la de [Roma de 1573](https://github.com/coforfe/carta-roma-1573) y de las [cartas de Carlos V de 1530](https://github.com/coforfe/cartas-carlosv-1530).

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** Era la guerra de los Treinta Años. El rey de Suecia, aliado de Francia, había llegado al sur de Alemania, y el Emperador, pariente y aliado de Felipe IV, estaba en apuros. En marzo, el cardenal Borja había reprochado en público al papa Urbano VIII que no ayudara a la causa católica.

**Qué preocupaba.** Que Francia, el sultán turco y quizá el papa se entendieran a espaldas de los Austrias. El francés habla de la armada turca y ha enviado muchas cartas de su rey para Roma. Con un informador dentro, escribe Siruela, «no será dificultoso, en mar u en tierra, coger alguno».

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Cardenal_Gaspar_de_Borja_y_Velasco.JPG"><img src="docs/img/retratos/1632_cardenal_borja.jpg" width="110" alt="Retrato de El cardenal Borja"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Gaspar_de_Borja_y_Velasco">El cardenal Borja</a></b><br>recibe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Kaiser_Ferdinand_II._1614.jpg"><img src="docs/img/retratos/1632_fernando_ii.jpg" width="110" alt="Retrato de Fernando II"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Fernando_II_del_Sacro_Imperio_Romano_Germ%C3%A1nico">Fernando II</a></b><br>emperador</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Pietro_da_Cortona_-_Portrait_of_Urban_VIII_(ca._1624-1627)_-_Google_Art_Project_-_edited.jpg"><img src="docs/img/retratos/1632_urbano_viii.jpg" width="110" alt="Retrato de Urbano VIII"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Urbano_VIII">Urbano VIII</a></b><br>el papa</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:LouisXIII.jpg"><img src="docs/img/retratos/1632_luis_xiii.jpg" width="110" alt="Retrato de Luis XIII"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Luis_XIII_de_Francia">Luis XIII</a></b><br>rey de Francia</sub></td>
</tr>
</table>

- *Escribe:* el **[conde de Siruela](https://es.wikipedia.org/wiki/Condado_de_Siruela)** (el título), probablemente Juan Velasco de la Cueva.
- *Recibe:* el **[cardenal Gaspar de Borja](https://es.wikipedia.org/wiki/Gaspar_de_Borja_y_Velasco)**, embajador de España ante el papa.
- *Se menciona a:* «**mosiur Seches**», el francés, sin identificar; dos hermanos de Ragusa (hoy Dubrovnik), uno en Ancona, que otra carta llama **Juan Sturani**, y otro en Viena; el **[emperador Fernando II](https://es.wikipedia.org/wiki/Fernando_II_del_Sacro_Imperio_Romano_Germ%C3%A1nico)**; el **[conde de Monterrey](https://es.wikipedia.org/wiki/Manuel_de_Acevedo_y_Z%C3%BA%C3%B1iga)**, virrey de Nápoles; el **[papa](https://es.wikipedia.org/wiki/Urbano_VIII)** y el **[rey de Francia](https://es.wikipedia.org/wiki/Luis_XIII_de_Francia)**, Luis XIII.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **El cardenal Borja:** según Velázquez, hacia 1643. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cardenal_Gaspar_de_Borja_y_Velasco.JPG)
- **Fernando II:** anónimo, 1614. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kaiser_Ferdinand_II._1614.jpg)
- **Urbano VIII:** Pietro da Cortona, hacia 1624-1627. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pietro_da_Cortona_-_Portrait_of_Urban_VIII_%28ca._1624-1627%29_-_Google_Art_Project_-_edited.jpg)
- **Luis XIII:** Philippe de Champaigne, entre 1622 y 1639. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:LouisXIII.jpg)

</details>

<!-- /contexto -->

## Qué dice la carta, en español y en inglés

Se conserva la ortografía del papel; la puntuación, las mayúsculas y la separación de algunas palabras son nuestras. «[ ]» son letras que tapa el pliegue o que faltan; «{ }», lo tachado; «( )», abreviaturas desarrolladas. En cursiva, lo que va en claro dentro de la parte en cifra. Lectura de un modelo de Claude, sin revisión experta.

<!-- texto -->
| Español | Inglés |
|:---|:---|
| **Sin cifra** | **In clear** |
| E(minentísi)mo y R(everendísi)mo S(eñ)or. Una de V. Em.ª recivi los dias pasados, a que no he respondido por ser en respuesta de una mia, no haviendoseme ofrecido hasta agora cosa particular con que ocupar a V. Em.ª. | Most Eminent and Most Reverend Lord: Some days ago I received a letter from Your Eminence. I have not answered it, because it was itself an answer to one of mine and until now I have had nothing particular with which to trouble Your Eminence. |
| Hame llegado un aviso que podria quiza importar al servicio de su Mag(esta)d en tiempo que, por estar estos dias con el emperador en campaña, acaso no se halla aqui ministro suyo con quien poderlo comunicar. Y ansi, por la obligacion que tengo a quien soy, aunque sin otra ninguna, he querido, antes que aventurar con la dilacion lo que comviniere hacer, no perder la ocasion desta estafeta para dar quenta dello a V. Em.ª (aunque nunca importe), como a tan S(eñ)or mio, ministro a quien toca, y en cuyas manos estara ya, quando esta llegue, essa zifrilla que yo tenia con un mi correspondiente en essa corte. | I have received a piece of news that might perhaps matter to His Majesty's service, at a time when, as they are away in the field with the emperor these days, there may be no minister of his here to whom I could tell it. And so, because of what I owe to who I am, though I have no other obligation, I have preferred not to risk by delay whatever ought to be done, and not to miss this post, but to report it to Your Eminence (even if it should never matter), as to one who is so much my lord, the minister whom it concerns, and in whose hands, when this arrives, there will already be that little cipher that I had with a correspondent of mine at that court. |
| **En cifra** | **In cipher** |
| {un gentilhombre} raguces, habitante en Ancona, a quien he tratado i tengo por hombre de bien i afecto a España, como por la maior parte son los de aquella nacion, escribe a un hermano suio que esta en Viena, mi comfidente, de quen el emperador hace caudal i se ha servido en Lebante, para que me descifre i lea la carta, estas palabras traducidas de italiano: | A Ragusan who lives in Ancona, whom I have dealt with and hold to be an honest man and well disposed to Spain, as most of his nation are, writes to a brother of his who is in Vienna. The brother is my confidant; the emperor thinks highly of him and has made use of him in the Levant. So that he may decipher the letter and read it to me, he writes these words, translated from Italian: |
| «El otro dia llago a este puerto un frances, llamado mosiur Seches, con una tartana en que ha venido desde Constantinop[la] en *36* dias. Esta haciendo la quarentena en el laçareto, desde donde me embio a llama[r] a mi i a otro gentilhombre ra[gu]ces, para decirnos que quere em[biar] luego una barca a Raguça con d[es]pachos para la republica; i que, demas desto, desea mantener aq[ui] otras dos, pagandolas un tan[to] al año, las quales sirban de l[le]bar cartas a Raguça cada *15* d[ias]; i que en Raguça la busquen *12* c[o]rreos que desde alli llebe[n] las *dhas* cartas a Constantinopla. Des[to] i de otras particularidedes que n[os] ha dicho se saca que no deben de f[al]tar maquinas, porque añade no s[e] que de la armada tu[r]quesca, i ha [em]biado desde aqui muchas carta[s] de su rrei para el papa i su emb[a]xador en Roma.» | "The other day there arrived in this port a Frenchman called Monsieur Seches, with a tartane in which he has come from Constantinople in 36 days. He is in quarantine in the lazaretto. From there he sent for me and another Ragusan gentleman, to tell us that he wants to send a boat to Ragusa soon with dispatches for the republic. Besides this, he wishes to keep two more here, paying them so much a year, to carry letters to Ragusa every 15 days; and to have 12 couriers found for him in Ragusa, to take those letters on to Constantinople. From this, and from other details he has told us, one gathers that there must be no lack of schemes, because he adds something or other about the Turkish fleet, and he has sent from here many letters from his king to the Pope and to his ambassador in Rome." |
| Cosas son que por junto nadie [las] ignora, pero quiza combendr[a] hacer alguna diligencia para saber mas en particular lo que [pa]sa; i teniendo como podre m[an]tener por medio desta person[a] noticia de como i quando pa[r]ten estos despachos, no ser[a] dificultoso, en mar u en tier[ra], coger alguno. | These are things that, taken as a whole, everyone knows. But perhaps it would be well to take some steps to learn in more detail what is going on. And if through this person I can keep informed of how and when these dispatches leave, it will not be difficult, by sea or by land, to seize one. |
| *V. Em.ª mire lo que quiere que* io le diga, porque entretanto solo le escribo que no suelte de la mano la platica i que procure desentrañarle i sacarle el frances quanto pudiere. | *Your Eminence should consider what you wish me* to tell him. Meanwhile I am only writing to him not to let the conversation drop, and to try to draw out of the Frenchman all he can. |
| **Sin cifra** | **In clear** |
| Si a V. Em.ª le pareciere cosa digna de avisar al S(eñ)or conde de Monterrey, le dira que por ir tanto mas seguro por mano de V. Em.ª no se lo aviso inmediatamente. Y a V. Em.ª suplico perdone el embarazo, pues ve que solamente buen zelo puede ser causa de cansarle con lo que por ventura alla ya se sabra; pero por lo menos el medio de la persona p(ar)a lo que se quisiere hacer se que es seguro, y que no habra alla del noticia. Aca no ay novedad considerable. N(uest)ro S(eñ)or g(uar)de la eminentissima y R(everendisi)ma persona de V. Em.ª como deseo. De Laxemburg y junio 4 de 1632. | If Your Eminence thinks this worth reporting to the Count of Monterrey, please tell him that I do not write to him directly because it goes so much more safely through Your Eminence's hands. And I beg Your Eminence to forgive the trouble, since you see that only good zeal can be the cause of my tiring you with what perhaps is already known there. But at least I know that the person is a safe means for whatever one may wish to do, and that nobody there will have heard of him. There is no news of importance here. May Our Lord keep the most eminent and most reverend person of Your Eminence, as I desire. Laxenburg, 4 June 1632. |
| E(minentísi)mo y R(everendísi)mo S(eñ)or, b(esa) l(a) m(ano) de V. Em.ª su mayor servidor de V. Em.ª, [firma] | Most Eminent and Most Reverend Lord, Your Eminence's hand is kissed by Your Eminence's greatest servant, [signature] |

<!-- /texto -->

Con las dudas, la versión en castellano de hoy, lo que pasó después y quién es quién: [lectura en español](lectura_carta_laxenburg_1632.md) · [en inglés](lectura_carta_laxenburg_1632.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una **sustitución simple**: cada letra se cambia siempre por el mismo signo. Es el más sencillo de los que hemos visto en estas cartas. No hay sílabas ni una lista de palabras con signo propio, y las palabras van casi siempre separadas. Los números y algunas palabras se dejan en claro. Siruela lo llama «zifrilla».

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** a partir de la propia carta, por las palabras cortas que se repiten.

![Cartilla con una foto de cada signo y, debajo en rojo, la letra que vale](docs/img/cartilla.jpg)

*Un ejemplo de cada signo, en orden alfabético, y los cuatro que llevan una marca alta: que, ll, ñ, rr. Fotos: Biblioteca Nacional de España, Mss/2364, ff. 68-69, CC BY 4.0; recortadas y ampliadas.*

**1. Las letras.** En la carta hay 1.165 signos en cifra, de 22 formas. «En los archivos» es el carácter con que los hemos transcrito.

| Letra | Cómo es el signo | En los archivos | Veces |
|:---:|:---|:---:|:---:|
| **a** | una cruz | `+` | 176 |
| **b, v** | un 6 de asta recta | `b` | 21 |
| **c, ç** | una sigma, Σ | `E` | 54 |
| **d** | un 6 con el asta ondulada | `g` | 65 |
| **e** | una o con un rasgo a la derecha | `a` | 147 |
| **f** | un 7 cruzado | `f` | 7 |
| **g** | un 7 sin cruzar, con un gancho abajo | `7` | 16 |
| **h** | una o cruzada de arriba abajo, φ | `p` | 18 |
| **i** | una q | `q` | 70 |
| **j** | una j larga | `J` | 1 |
| **l** | una d vuelta, con lazo | `d` | 51 |
| **m** | una o con una raya debajo | `e` | 32 |
| **n** | dos rayas | `=` | 88 |
| **o** | una y de caído largo | `y` | 93 |
| **p** | una o cruzada de lado a lado | `o` | 33 |
| **q** | una s larga | `s` | 30 |
| **r** | un 3 de cabeza grande | `r` | 82 |
| **s** | una e con la cola hacia abajo | `c` | 75 |
| **t** | una l con lazo | `l` | 57 |
| **u, v** | una i | `i` | 47 |
| **x** | una equis redonda | `x` | 1 |
| **z** | una z | `z` | 1 |

**2. La marca alta.** Una coma o un rasgo pequeño, arriba y detrás del signo, lo cambia:

| Signo con marca | Vale | Veces |
|:---:|:---:|:---:|
| `s'` | que | 17 |
| `d'` | ll | 6 |
| `='` | ñ | 4 |
| `r'` | rr | 2 |

En 2 sitios la marca no parece cambiar nada, en «republica» y en «busquen», y no sabemos por qué está.

![Una línea en cifra de la carta y, debajo de cada signo, su letra: el frances quanto pudiere](docs/img/linea.jpg)

*Folio 69r: «el frances quanto pudiere». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/2364, CC BY 4.0; recortada y con los valores añadidos.*

**Cuánta seguridad hay.** La tabla se cerró con 28 líneas y funcionó en las otras 24. Después se añadieron `J`, que confirma el nombre «Juan» de otra carta; `z` y `x`, que salen una vez cada una y son inferidas («quiza», «embaxador»); y `r'`, también inferida.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### Prueba 1 y primera lectura · 26 de diciembre de 2026

![Dos renglones de la carta de julio de 1632: a quien suplico escriba a la tal persona que se llama, seguido de unos signos; al margen, una nota de la época, esturani](docs/img/sturani.jpg)

*Carta de Siruela a Borja, Viena, 23 de julio de 1632, f. 72r: «a quien supplico escriba a la tal persona que se llama» y, en cifra, «Juan sturani». A la izquierda, la nota de la época: «[…]n esturani». Foto: Biblioteca Nacional de España, Mss/2364, CC BY 4.0; recortada y ampliada.*

**En una frase:** la clave sale de la propia carta, funciona en la parte reservada y coincide con dos notas de la época.

- **La clave se sacó de 28 líneas** y se cerró antes de tocar las otras 24.
- **Funciona en ellas:** 3 signos sin valor de 538 y castellano mejor que el de 1.000 claves barajadas.
- **El nombre de la carta de julio** da el apellido del confidente de Ancona: Sturani.
- **La edición se ha cotejado letra a letra** con lo que da la clave: 52 líneas, sin diferencias.

**Predicción que falló.** Esperábamos reconocer al menos el 75 % de las palabras y fue el 67 % (55 de 82). Muchas de las que faltan son trozos de palabras cortadas al cambiar de renglón, formas de la época o nombres. El criterio no se ha cambiado después de verlo.

**Lo que no se puede afirmar.** Que la lectura sea exacta, ni que seamos los primeros en leerla. El cardenal tuvo la clave y la leyó en su día.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Lee la clave cerrada las 24 líneas reservadas? | **Sí**, con una previsión fallada de tres. Sin valor, 0,6 % de los signos (se pedía menos del 2 %); naturalidad, −0,98 (la mejor de 1.000 barajadas, −1,64; el *Quijote*, de −1,05 a −0,79); palabras conocidas, 67 % (se esperaba 75 %; la mejor de 200 barajadas, 11 %) |

La naturalidad mide cuánto se parecen las secuencias de letras a las del castellano del *Quijote*: cuanto más cerca de 0, más castellano. No se puede comparar con la de los otros proyectos.

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Mirar las palabras del pliegue en el original.
3. Buscar en archivos y ediciones impresas la correspondencia de Borja y la de Matteo Sturani.
4. Una segunda transcripción independiente, a ser posible humana.

## Límites

- Una sola transcripción, sin segundo lector.
- **La comprobación no es a ciegas:** quien copió la parte reservada ya conocía la clave.
- Las notas de la época se habían visto de pasada antes de sacar la clave, sin leerlas bien. No se usaron.
- En la carta de agosto la cifra está tachada: el apellido de Torquato queda dudoso.
- La predicción se guardó en el historial antes que el resultado, pero ese historial se hizo en el ordenador del autor.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_carta_laxenburg_1632.md`](lectura_carta_laxenburg_1632.md) | **Lectura** seguida, en castellano de hoy, con dudas y notas |
| [`lectura_carta_laxenburg_1632.en.md`](lectura_carta_laxenburg_1632.en.md) | La misma lectura, en inglés |
| [`informe_carta_laxenburg_1632.md`](informe_carta_laxenburg_1632.md) | Registro de trabajo: pruebas y decisiones |
| [`resultados/edicion_v1.txt`](resultados/edicion_v1.txt) | La edición, línea a línea |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | Los signos de las 28 líneas de trabajo |
| [`resultados/transcripcion_v2_reserva.txt`](resultados/transcripcion_v2_reserva.txt) | Los signos de las 24 reservadas ([primera versión](resultados/transcripcion_v1_reserva.txt), la de la prueba) |
| [`resultados/transcripcion_v1_otras_cartas.txt`](resultados/transcripcion_v1_otras_cartas.txt) | Los nombres en cifra de las cartas de julio y agosto |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | Lo que se esperaba de la prueba 1, escrito antes |
| [`analisis/tabla_1632.py`](analisis/tabla_1632.py) | La clave cerrada con que se hizo la prueba |
| [`analisis/tabla_1632_v2.py`](analisis/tabla_1632_v2.py) | Lo añadido después |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11; para las figuras, también Pillow y PyMuPDF. Las fotos y el *Quijote* no se incluyen: se descargan siguiendo [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/tabla_1632.py resultados/transcripcion_v1_trabajo.txt
python3 -I analisis/prueba_reserva.py .
python3 -I analisis/cotejar.py .
python3 -I analisis/comprobar_lecturas.py .
```

La primera orden compara huellas; la segunda lee las líneas de trabajo con la clave cerrada; la tercera repite la prueba 1 y vuelve a escribir su resultado (necesita el *Quijote*); la cuarta coteja la edición con la clave; la quinta, las dos lecturas con la edición. La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Sucesos de los años 1632 y 1633*, Mss/2364, imágenes 78, 79, 80, 83, 84 y 85 ([ficha](https://bnedigital.bne.es/bd/es/card?id=4997f916-b1c7-4ba6-b28b-c87d7215a884)), CC BY 4.0.
- La pista de que la carta estaba sin descifrar viene de Cyphersolver ([entrada 11986](https://cyphersolver.com/solve/11986.html)).
- Sobre Matteo Sturani: J. Szabados, [«“Secret Correspondence” in Habsburg–Ottoman Communication in the First Half of the Seventeenth Century»](https://hunghist.org/archive/83-articles/856-2023-2-szabados), *The Hungarian Historical Review*, 12/2, 2023, pp. 3-36.
- Texto de comparación de la prueba 1: Cervantes, *Don Quijote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
