# The Count of Siruela's letter from Laxenburg, 1632: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1632).

> **Status: the key has been found and the whole letter can be read.** The key was recovered from one part of the letter and tested on another that had been set aside. Some words hidden in the fold of the book remain. It still needs to be checked by an expert. [Here is the reading](lectura_carta_laxenburg_1632.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-the-letter-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [Next](#next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 26 December 2026.*

In June 1632 the Count of Siruela wrote from Laxenburg, near Vienna, to Cardinal Gaspar de Borja, the Spanish ambassador in Rome. The important part is in cipher. The letter is kept at the Biblioteca Nacional de España (Mss/2364, ff. 68-69). We have looked for earlier readings and found none, though the search is not exhaustive; no archives or printed editions have been checked.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to these texts of the 17th century.

![The first page of the letter: fourteen lines in Spanish and, below them, fifteen in signs; a red box marks one of them](docs/img/carta_siruela.jpg)

*Folio 68r. Above, ordinary Spanish; below, the cipher. The box marks the line "El otro dia llago [llegó] a este puer[to]" (The other day there arrived in this port). Photo: Biblioteca Nacional de España, Mss/2364, CC BY 4.0; cropped, with the mark added.*

### What we know

- **What it is about.** A Ragusan living in Ancona sends word to his brother in Vienna. A Frenchman, "mosiur Seches", has arrived from Constantinople and wants to set up a secret post: boats from Ancona to Ragusa every 15 days, and twelve couriers from there to Constantinople. He has also sent on many letters from the King of France to the Pope and to the French ambassador in Rome. Siruela proposes to seize one of those dispatches.
- **The system is simple:** one sign per letter, with the words kept apart.
- **The key works on text that was not used to make it.** In the 24 lines set aside, only 3 signs out of 538 were left without a value, and the Spanish that comes out is more natural than with 1,000 shuffled keys (test 1).
- **Two notes of the time confirm it.** Two other letters in the same volume have names in the same cipher. The key gives "Juan sturani" and "Torquato B[…], consul", and someone wrote alongside "[…]n esturani" and "[…]onarseli consul".

### What we do not know

- **The words hidden in the fold.** They are in square brackets, supplied from the sense.
- **Who "mosiur Seches" was.**
- **Whether the brother in Vienna was Matteo Sturani,** a Ragusan who served in the emperor's secret correspondence. It is probable, but inferred: no source we have seen says so.
- **The exact day.** It looks like 4 June; it could be 9 June.
- **How many mistakes the transcription has.** It was made by a single reader, a Claude model, who already knew the key when copying the part set aside.

**The place.** The Library's inventory and Cyphersolver say Luxembourg. The paper says "Laxemburg": it is Laxenburg, an imperial residence near Vienna (inferred). The letter speaks of being with the emperor, and the next one is from Vienna.

It is a sister project of the London letters of [1687](https://github.com/coforfe/carta-londres-1687) and [1624](https://github.com/coforfe/carta-londres-1624), those of 1575 from [Paris](https://github.com/coforfe/carta-paris-1575) and to the [Duke of Gandía](https://github.com/coforfe/carta-gandia-1575), the one from [Rome of 1573](https://github.com/coforfe/carta-roma-1573) and the [letters of Charles V of 1530](https://github.com/coforfe/cartas-carlosv-1530).

<!-- contexto -->
## Historical context and people

**Why it was written.** It was the Thirty Years' War. The King of Sweden, an ally of France, had reached southern Germany, and the Emperor, Philip IV's kinsman and ally, was in trouble. In March, Cardinal Borja had publicly reproached Pope Urban VIII for not helping the Catholic cause.

**What was worrying them.** That France, the Turkish sultan and perhaps the pope might be coming to terms behind the Habsburgs' back. The Frenchman talks of the Turkish fleet and has sent many letters from his king to Rome. With an informant on the inside, writes Siruela, “it will not be difficult, by sea or by land, to seize one”.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Cardenal_Gaspar_de_Borja_y_Velasco.JPG"><img src="docs/img/retratos/1632_cardenal_borja.jpg" width="110" alt="Portrait of Cardinal Borja"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Gaspar_de_Borja_y_Velasco">Cardinal Borja</a></b><br>recipient</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Kaiser_Ferdinand_II._1614.jpg"><img src="docs/img/retratos/1632_fernando_ii.jpg" width="110" alt="Portrait of Ferdinand II"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Ferdinand_II,_Holy_Roman_Emperor">Ferdinand II</a></b><br>Emperor</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Pietro_da_Cortona_-_Portrait_of_Urban_VIII_(ca._1624-1627)_-_Google_Art_Project_-_edited.jpg"><img src="docs/img/retratos/1632_urbano_viii.jpg" width="110" alt="Portrait of Urban VIII"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Pope_Urban_VIII">Urban VIII</a></b><br>the pope</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:LouisXIII.jpg"><img src="docs/img/retratos/1632_luis_xiii.jpg" width="110" alt="Portrait of Louis XIII"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Louis_XIII">Louis XIII</a></b><br>King of France</sub></td>
</tr>
</table>

- *Writer:* the **[Count of Siruela](https://es.wikipedia.org/wiki/Condado_de_Siruela)** (the title, in Spanish), probably Juan Velasco de la Cueva.
- *Recipient:* **[Cardinal Gaspar de Borja](https://en.wikipedia.org/wiki/Gaspar_de_Borja_y_Velasco)**, Spain's ambassador to the pope.
- *Mentioned:* “**Monsieur Seches**”, the Frenchman, unidentified; two brothers from Ragusa (today Dubrovnik), one in Ancona, whom another letter calls **Juan Sturani**, and one in Vienna; **[Emperor Ferdinand II](https://en.wikipedia.org/wiki/Ferdinand_II,_Holy_Roman_Emperor)**; the **[Count of Monterrey](https://en.wikipedia.org/wiki/Manuel_de_Acevedo_y_Z%C3%BA%C3%B1iga)**, Viceroy of Naples; the **[pope](https://en.wikipedia.org/wiki/Pope_Urban_VIII)** and the **[King of France](https://en.wikipedia.org/wiki/Louis_XIII)**, Louis XIII.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Cardinal Borja:** after Velázquez, about 1643. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cardenal_Gaspar_de_Borja_y_Velasco.JPG)
- **Ferdinand II:** anonymous, 1614. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kaiser_Ferdinand_II._1614.jpg)
- **Urban VIII:** Pietro da Cortona, about 1624-1627. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pietro_da_Cortona_-_Portrait_of_Urban_VIII_%28ca._1624-1627%29_-_Google_Art_Project_-_edited.jpg)
- **Louis XIII:** Philippe de Champaigne, between 1622 and 1639. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:LouisXIII.jpg)

</details>

<!-- /contexto -->

## What the letter says, in Spanish and English

The spelling of the paper is kept; punctuation, capitals and some word division are ours. "[ ]" are letters hidden in the fold or missing; "{ }", what is crossed out; "( )", expanded abbreviations. In italics, what is left in clear inside the part in cipher. Read by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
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

With the doubts, what happened next and who is who: [reading in English](lectura_carta_laxenburg_1632.en.md) · [in Spanish](lectura_carta_laxenburg_1632.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **simple substitution**: each letter is always replaced by the same sign. It is the plainest of those we have seen in these letters. There are no syllables and no list of words with their own sign, and the words are nearly always kept apart. Numbers and a few words are left in clear. Siruela calls it a “zifrilla”, a little cipher.

**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** from the letter itself, through the short words that keep coming back.

![Chart with a photo of each sign and, below in red, the letter it stands for](docs/img/cartilla.jpg)

*One example of each sign, in alphabetical order, and the four that carry a high mark: que, ll, ñ, rr. Photos: Biblioteca Nacional de España, Mss/2364, ff. 68-69, CC BY 4.0; cropped and enlarged.*

**1. The letters.** The letter has 1,165 signs in cipher, of 22 shapes. “In the files” is the character we have used to transcribe them.

| Letter | What the sign looks like | In the files | Times |
|:---:|:---|:---:|:---:|
| **a** | a cross | `+` | 176 |
| **b, v** | a 6 with a straight stem | `b` | 21 |
| **c, ç** | a sigma, Σ | `E` | 54 |
| **d** | a 6 with a wavy stem | `g` | 65 |
| **e** | an o with a stroke to the right | `a` | 147 |
| **f** | a crossed 7 | `f` | 7 |
| **g** | an uncrossed 7, with a hook below | `7` | 16 |
| **h** | an o crossed from top to bottom, φ | `p` | 18 |
| **i** | a q | `q` | 70 |
| **j** | a long j | `J` | 1 |
| **l** | a reversed d, with a loop | `d` | 51 |
| **m** | an o with a line below | `e` | 32 |
| **n** | two lines | `=` | 88 |
| **o** | a y with a long tail | `y` | 93 |
| **p** | an o crossed from side to side | `o` | 33 |
| **q** | a long s | `s` | 30 |
| **r** | a 3 with a large head | `r` | 82 |
| **s** | an e with its tail downwards | `c` | 75 |
| **t** | an l with a loop | `l` | 57 |
| **u, v** | an i | `i` | 47 |
| **x** | a rounded x | `x` | 1 |
| **z** | a z | `z` | 1 |

**2. The high mark.** A comma or small stroke, above and after the sign, changes it:

| Marked sign | Stands for | Times |
|:---:|:---:|:---:|
| `s'` | que | 17 |
| `d'` | ll | 6 |
| `='` | ñ | 4 |
| `r'` | rr | 2 |

In 2 places the mark does not seem to change anything, in “republica” and in “busquen”, and we do not know why it is there.

![A line of cipher from the letter with its letter below each sign: el frances quanto pudiere](docs/img/linea.jpg)

*Folio 69r: “el frances quanto pudiere” (the Frenchman all he can). In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/2364, CC BY 4.0; cropped, with the values added.*

**How certain it is.** The table was closed using 28 lines and worked on the other 24. Added afterwards were `J`, confirmed by the name “Juan” in another letter; `z` and `x`, which occur once each and are inferred (“quiza”, “embaxador”); and `r'`, also inferred.

<!-- /clave -->

## Recent changes and conclusions

*The latest comes first. Earlier sections are kept below, just as they were written.*

---

### Test 1 and first reading · 26 December 2026

![Two lines of the letter of July 1632: a quien suplico escriba a la tal persona que se llama, followed by some signs; in the margin, a note of the time, esturani](docs/img/sturani.jpg)

*Siruela to Borja, Vienna, 23 July 1632, f. 72r: "a quien supplico escriba a la tal persona que se llama" (whom I beg to write to the said person, who is called) and, in cipher, "Juan sturani". On the left, the note of the time: "[…]n esturani". Photo: Biblioteca Nacional de España, Mss/2364, CC BY 4.0; cropped and enlarged.*

**In one sentence:** the key comes from the letter itself, works on the part set aside and agrees with two notes of the time.

- **The key was recovered from 28 lines** and closed before touching the other 24.
- **It works on them:** 3 signs without a value out of 538, and better Spanish than 1,000 shuffled keys.
- **The name in the July letter** gives the surname of the confidant in Ancona: Sturani.
- **The edition has been checked letter by letter** against what the key gives: 52 lines, no differences.

**A prediction that failed.** We expected to recognise at least 75% of the words and it was 67% (55 of 82). Many of the missing ones are pieces of words cut at the end of a line, spellings of the time or names. The criterion has not been changed after seeing the result.

**What cannot be claimed.** That the reading is exact, or that we are the first to read it. The cardinal had the key and read it in his day.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the closed key read the 24 lines set aside? | **Yes**, with one of three predictions failed. Without a value, 0.6% of the signs (less than 2% was required); naturalness, −0.98 (the best of 1,000 shuffled keys, −1.64; *Don Quixote*, from −1.05 to −0.79); known words, 67% (75% was expected; the best of 200 shuffled keys, 11%) |

Naturalness measures how much the sequences of letters resemble those of the Spanish of *Don Quixote*: the closer to 0, the more Spanish. It cannot be compared with that of the other projects.

## Next

1. Have the reading checked by an expert in palaeography or in the period.
2. Look at the words in the fold on the original.
3. Search archives and printed editions for the correspondence of Borja and that of Matteo Sturani.
4. A second, independent transcription, by a person if possible.

## Limits

- A single transcription, with no second reader.
- **The check is not blind:** whoever copied the part set aside already knew the key.
- The notes of the time had been glimpsed before the key was recovered, without reading them properly. They were not used.
- In the August letter the cipher is crossed out: Torquato's surname remains doubtful.
- The prediction was saved in the history before the result, but that history was made on the author's computer.

## Where to read the results

| File | Contents |
|:---|:---|
| [`lectura_carta_laxenburg_1632.en.md`](lectura_carta_laxenburg_1632.en.md) | **Reading** in English, with doubts and notes |
| [`lectura_carta_laxenburg_1632.md`](lectura_carta_laxenburg_1632.md) | The same reading, in Spanish |
| [`informe_carta_laxenburg_1632.md`](informe_carta_laxenburg_1632.md) | Working record: tests and decisions (in Spanish) |
| [`resultados/edicion_v1.txt`](resultados/edicion_v1.txt) | The edition, line by line |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | The signs of the 28 working lines |
| [`resultados/transcripcion_v2_reserva.txt`](resultados/transcripcion_v2_reserva.txt) | The signs of the 24 set aside ([first version](resultados/transcripcion_v1_reserva.txt), the one used in the test) |
| [`resultados/transcripcion_v1_otras_cartas.txt`](resultados/transcripcion_v1_otras_cartas.txt) | The names in cipher in the July and August letters |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | What was expected of test 1, written beforehand (in Spanish) |
| [`analisis/tabla_1632.py`](analisis/tabla_1632.py) | The closed key used in the test |
| [`analisis/tabla_1632_v2.py`](analisis/tabla_1632_v2.py) | What was added afterwards |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce it

You need Python 3.11; for the figures, also Pillow and PyMuPDF. The photos and *Don Quixote* are not included: download them following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/tabla_1632.py resultados/transcripcion_v1_trabajo.txt
python3 -I analisis/prueba_reserva.py .
python3 -I analisis/cotejar.py .
python3 -I analisis/comprobar_lecturas.py .
```

The first command compares fingerprints; the second reads the working lines with the closed key; the third repeats test 1 and writes its result again (it needs *Don Quixote*); the fourth checks the edition against the key; the fifth, the two readings against the edition. The transcription was made by a model looking at the images, so it cannot be repeated with a script.

## Credits

- Photographs: Biblioteca Nacional de España, *Sucesos de los años 1632 y 1633*, Mss/2364, images 78, 79, 80, 83, 84 and 85 ([record](https://bnedigital.bne.es/bd/es/card?id=4997f916-b1c7-4ba6-b28b-c87d7215a884)), CC BY 4.0.
- The hint that the letter was undeciphered comes from Cyphersolver ([entry 11986](https://cyphersolver.com/solve/11986.html)).
- On Matteo Sturani: J. Szabados, ["'Secret Correspondence' in Habsburg–Ottoman Communication in the First Half of the Seventeenth Century"](https://hunghist.org/archive/83-articles/856-2023-2-szabados), *The Hungarian Historical Review*, 12/2, 2023, pp. 3-36.
- Comparison text for test 1: Cervantes, *Don Quijote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
