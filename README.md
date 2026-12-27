# The Cardinal of Aragón's cipher, about 1675: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1675).

> **Status: the key has been reconstructed and tested, and the four papers can be read in full; so can a fifth letter, and a sixth in part.** They were not lost texts: the same volume keeps a clear copy of each, made at the time. We read them before seeing it, and it agrees. The work still needs review by an expert. [Here is the reading](lectura_cartas_aragon_1675.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What they say](#what-the-papers-say-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What next](#what-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 27 December 2026.*

The Biblioteca Nacional de España holds a volume of letters of Pascual de Aragón, cardinal and archbishop of Toledo, from 1675 to 1677 (Mss/2043). Many are in cipher. This study reconstructs the key and uses it to read four papers exchanged between the cardinal and the Count of Medellín.

This is a historical and linguistic study. “Cipher”, “key” and “decipher” refer only to these seventeenth-century texts.

![Above, a sheet written in numbers and signs; below, the same letter in ordinary Spanish](docs/img/cifra_y_copia.jpg)

*Above, the first paper in cipher (f. 28r). Below, its copy of the period (f. 29r). The boxes mark the same opening: “I have seen what Your Excellency tells me, and I have…”. Photos: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; cropped, with the marks added.*

### What we know

- **What they are about.** The court of the young Charles II. The cardinal prepares his arrival in Madrid; Medellín tells him that the King is firm, and that the tutor and the confessor must be kept happy. In the other two papers Valenzuela is already triumphing, and the bishops are being asked for money.
- **The system.** One sign for each letter or each syllable, with the words run together.
- **The key works on text that was not used to make it.** On a page set aside it got 98.9 % of the letters right (test 1).
- **The four papers agree with their copies:** between 0.97 and 0.99 out of 1. Against the copy of another paper, never more than 0.27.
- **A fifth letter (ff. 72r-73v) agrees with its copy in 93.7% of the letters**, read with the key unchanged (27 December).
- **In some places the cipher corrects the copy.** Where the copy says «los demas no haura dos» (there will not be two), the cipher says «los demás nonbrados» (the others named). [Full list](lectura_cartas_aragon_1675.en.md#what-the-cipher-says-and-the-copy-does-not).

### What we do not know

- **What the “ferrión” is** that the third paper mentions.
- **The exact dates.** The papers carry none; the first two seem to be from late October 1675 (inferred).
- **How much of the volume has no clear copy.** We have not gone through all of it.

### Earlier work

Brice Dudout studied this cipher before us. In November 2026 they published on Cyphersolver a partial key and a reading in part of another page of the volume ([their notes](https://github.com/dbourdeau/cyphersolver/tree/main/targets/aragon1676)). Before making our key we had seen some 45 loose values in those notes. Ours was drawn from a different letter, sign by sign, and we did not open theirs until ours was closed; but it is not fully independent. We have found no published modern reading of these four papers, though we have not exhausted the search.

It is a sister project of the London letters of [1687](https://github.com/coforfe/carta-londres-1687) and [1624](https://github.com/coforfe/carta-londres-1624), the 1575 letters from [Paris](https://github.com/coforfe/carta-paris-1575) and the [Duke of Gandía](https://github.com/coforfe/carta-gandia-1575), the one from [Rome of 1573](https://github.com/coforfe/carta-roma-1573), the [letters of Charles V of 1530](https://github.com/coforfe/cartas-carlosv-1530) and the one from [Laxenburg of 1632](https://github.com/coforfe/carta-laxenburg-1632).

<!-- contexto -->
## Historical context and people

**Why it was written.** Charles II turned fourteen on 6 November 1675, which ended the regency of his mother, Mariana of Austria. Many nobles wanted to remove the queen's favourite, Fernando de Valenzuela, and bring in Don Juan José of Austria, the king's half-brother. Don Juan came to the palace that very day and had to leave.

**What was worrying them.** The king's will: “everything hangs on his constancy”. They had to win over his tutor and his confessor, and to move without anyone finding out. In the later papers Valenzuela is triumphant, the bishops are being asked for money, and the cardinal confesses that it is all “a shameful thing”.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Pascual_de_Arag%C3%B3n_y_C%C3%B3rdoba.jpg"><img src="docs/img/retratos/1675_pascual_de_aragon.jpg" width="110" alt="Portrait of Pascual de Aragón"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Pascual_de_Arag%C3%B3n">Pascual de Aragón</a></b><br>writer and recipient</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Rey_Carlos_II.jpg"><img src="docs/img/retratos/1675_carlos_ii.jpg" width="110" alt="Portrait of Charles II"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Charles_II_of_Spain">Charles II</a></b><br>the fourteen-year-old king; here, older</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Juanjosedeaustria.jpg"><img src="docs/img/retratos/1675_juan_jose_de_austria.jpg" width="110" alt="Portrait of Juan José of Austria"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/John_Joseph_of_Austria">Juan José of Austria</a></b><br>the king's half-brother</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Fernando_de_Valenzuela_Claudio_Coello.jpg"><img src="docs/img/retratos/1675_valenzuela.jpg" width="110" alt="Portrait of Fernando de Valenzuela"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Fernando_de_Valenzuela,_1st_Marquis_of_Villasierra">Fernando de Valenzuela</a></b><br>the queen's favourite</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Francisco_Ramos_del_Manzano-Matriti_1680.jpg"><img src="docs/img/retratos/1675_ramos_del_manzano.jpg" width="110" alt="Portrait of Ramos del Manzano"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Francisco_Ramos_del_Manzano">Ramos del Manzano</a></b><br>the king's tutor</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Claudio_Coello_-_Juan_Francisco_de_la_Cerda,_VIII_Duke_of_Medinaceli_-_Google_Art_Project.jpg"><img src="docs/img/retratos/1675_medinaceli.jpg" width="110" alt="Portrait of The Duke of Medinaceli"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Juan_Francisco_de_la_Cerda,_8th_Duke_of_Medinaceli">The Duke of Medinaceli</a></b><br>mentioned</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Arolsen_Klebeband_02_385_-_Gaspar_T%C3%A9llez-Gir%C3%B3n_y_Sandoval.jpg"><img src="docs/img/retratos/1675_osuna.jpg" width="110" alt="Portrait of The Duke of Osuna"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Gaspar_T%C3%A9llez-Gir%C3%B3n,_5th_Duke_of_Osuna">The Duke of Osuna</a></b><br>mentioned</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:FranciscoFernandezdelaCueva.jpg"><img src="docs/img/retratos/1675_alburquerque.jpg" width="110" alt="Portrait of The Duke of Alburquerque"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Francisco_Fern%C3%A1ndez_de_la_Cueva,_8th_Duke_of_Alburquerque">The Duke of Alburquerque</a></b><br>mentioned</sub></td>
</tr>
</table>

- *Writers and recipients:* **[Pascual de Aragón](https://en.wikipedia.org/wiki/Pascual_de_Arag%C3%B3n)**, cardinal and Archbishop of Toledo, and the **[Count of Medellín](https://es.wikipedia.org/wiki/Pedro_Portocarrero_y_Arag%C3%B3n)** (in Spanish), who attends the king in the palace.
- *Mentioned:* **[Charles II](https://en.wikipedia.org/wiki/Charles_II_of_Spain)**; **[Don Juan José of Austria](https://en.wikipedia.org/wiki/John_Joseph_of_Austria)**, not the Don John of Austria of Lepanto; **[Fernando de Valenzuela](https://en.wikipedia.org/wiki/Fernando_de_Valenzuela,_1st_Marquis_of_Villasierra)**; the king's tutor, **[Francisco Ramos del Manzano](https://es.wikipedia.org/wiki/Francisco_Ramos_del_Manzano)** (in Spanish); the confessor; “don **[Pedro Fernández](https://es.wikipedia.org/wiki/Pedro_Fern%C3%A1ndez_del_Campo_y_Angulo)** (in Spanish)”, perhaps the secretary Fernández del Campo; and the dukes of **[Medinaceli](https://en.wikipedia.org/wiki/Juan_Francisco_de_la_Cerda,_8th_Duke_of_Medinaceli)**, **[Osuna](https://en.wikipedia.org/wiki/Gaspar_T%C3%A9llez-Gir%C3%B3n,_5th_Duke_of_Osuna)** and **[Alburquerque](https://en.wikipedia.org/wiki/Francisco_Fern%C3%A1ndez_de_la_Cueva,_8th_Duke_of_Alburquerque)**.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Pascual de Aragón:** anonymous, 18th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pascual_de_Arag%C3%B3n_y_C%C3%B3rdoba.jpg)
- **Charles II:** Juan Carreño de Miranda, 17th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rey_Carlos_II.jpg)
- **Juan José of Austria:** Juan Carreño de Miranda, about 1678. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Juanjosedeaustria.jpg)
- **Fernando de Valenzuela:** Claudio Coello, about 1660. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fernando_de_Valenzuela_Claudio_Coello.jpg)
- **Ramos del Manzano:** anonymous engraving, 1680; Biblioteca Nacional de España. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Francisco_Ramos_del_Manzano-Matriti_1680.jpg)
- **The Duke of Medinaceli:** Claudio Coello, about 1670. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Claudio_Coello_-_Juan_Francisco_de_la_Cerda,_VIII_Duke_of_Medinaceli_-_Google_Art_Project.jpg)
- **The Duke of Osuna:** engraving by Johann Jakob Schollenberger, 1674. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Arolsen_Klebeband_02_385_-_Gaspar_T%C3%A9llez-Gir%C3%B3n_y_Sandoval.jpg)
- **The Duke of Alburquerque:** anonymous, about 1653-1660. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:FranciscoFernandezdelaCueva.jpg)

</details>

<!-- /contexto -->

## What the papers say, in Spanish and English

Punctuation, capitals and word division are ours. “[ ]” is what the fold hides or the paper lacks, completed from the clear copy. Read by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
|:---|:---|
| **Papel 1. El cardenal al conde de Medellín (ff. 28r-28v)** | **Paper 1. The cardinal to the Count of Medellín (ff. 28r-28v)** |
| He visto lo que V. E. me dice, y yo he ovedecido a V. E. con hever [haver] dicho ayer como iva a Madrid. Estaré aý el día de Todos Santos, y el irme derecho a poner a los pies del Rey no será posible, como V. E. me insinúa, menos que conponiéndome primero en Madrid; y confieso a V. E. todo lo que deseáramos. | I have seen what Your Excellency tells me, and I have obeyed you by saying yesterday that I was going to Madrid. I shall be there on All Saints' Day. To go straight to the King's feet, as Your Excellency suggests, will not be possible unless I first make myself ready in Madrid; and I confess to Your Excellency all that we would wish. |
| Y el confesor será mui vien para después, pero no para que se salga luego con esto, porque escandalizara el mundo; y aora lo que importa es que se vea no se tira más que al servicio del Rey y causa pública. Y ya he dicho a V. E. todo consiste en que el Rey esté firme y esté V. E. [en] que todos han de espiarme qua[n]to haga. | The confessor will do very well for later, but not to come out with this at once, because it would scandalise the world; what matters now is that people see that we aim at nothing but the King's service and the public good. I have already told Your Excellency that everything depends on the King standing firm; and be aware that everyone will spy on whatever I do. |
| Y en lo que está pendi[e]nte no puedo decir a V. E. lo que e[n]tiendo, porque no es mater[i]a [pa]ra un papel. | And on the matter still pending I cannot tell Your Excellency what I think, because it is not a subject for a paper. |
| **Papel 2. El conde de Medellín al cardenal (ff. 30r-31v)** | **Paper 2. The Count of Medellín to the cardinal (ff. 30r-31v)** |
| No es dudable que sin estar en la presencia de las cosas no es fácil tomar punto fijo. El Rey, asta la hora presente, está firme, y con un recato que aun se pasa; pues haviendo ordenado a Talara y Medellín que le asistamos desde [las] seis, aunque no nos toque la guarda, se porta con notable despego. Y de su constancia pende el todo. Quiere governar y livertad, y save todas las maldades que se han dicho. | There is no doubt that without being on the spot it is not easy to settle on anything. The King, up to this moment, is firm, and with a reserve that even goes too far; for although he has ordered Talara and Medellín to attend him from six o'clock, even when we are not on duty, he behaves with marked coldness. And everything hangs on his constancy. He wants to govern, and he wants freedom, and he knows all the wicked things that have been said. |
| Estará V. Em. en los varios [barrios] y prevendrá lo conveniente. Por no dejar a don Pedro Fernández un hora, he propuesto al despacho [a] V. Em. y a mí, asta que juntos los do[s] de acuerdo se resolviere [qu]ien conviniere; y conocie[ndo] lo que conviene apartarle, di[ce]n que tres o quatro días no i[mpo]rta. Ya he dicho la guera [que] harán don Pedro y Medinace[li] al Rey. | Your Eminence will be in the quarters [of the town] and will arrange what is needed. So as not to leave don Pedro Fernández there one hour more, I have proposed Your Eminence and myself for the conduct of business, until the two of us together agree on the right person. They recognise that he ought to be removed, but say that three or four days do not matter. I have already told of the war that don Pedro and Medinaceli will wage on the King. |
| Que recivi la ca[rta] de V. Em., y ya la tienen para [da]rla mañana. Con licenc[ia] de V. Em., he de asistir a que el ma[es]tro del Rey tenga lla[ve de] entrada, y su hijo, que lo qu[ie]re así el maestro, que no se mu[eve] naide sin su interés; y al [c]onfesor del Rey, plaza de [in]quisición y unos tres mil ducados de pensión, porque no le han dado nada en lo que ha que confiesa. | I received Your Eminence's letter, and they already have it to hand over tomorrow. With Your Eminence's leave, I must see to it that the King's tutor is given a key of entry, and his son too, for so the tutor wants it, since nobody moves without his own interest; and for the King's confessor, a seat in the Inquisition and some three thousand ducats of pension, because they have given him nothing in all the time he has been confessor. |
| Y el maestro me avisi [avisa] se le querían quitar, o lo intentavan, y ponerle teatino; y a V. Em. digo no lo conseguirán si V. Em. irá antes de entrar en su casa a vesar la mano, o al otro día, que sería mi sentir. No se ha podido preguntar, por mostrarle la autoridad que tiene la dignidad. Avisarélo que se respondiere, y no dudo se concur[r]irá en casa de V. Em. con su nueva venida. | The tutor also warns me that they wanted, or were trying, to take him from the King and give him a Theatine; and I tell Your Eminence that they will not manage it if you go to kiss the King's hand before going to your own house, or the day after, which would be my advice. It has not been possible to ask, so as to show him the authority your rank carries. I shall report whatever is answered, and I do not doubt that people will gather at Your Eminence's house when you arrive. |
| No se puede más, que se travaja mucho y estará secreto; y tiran[do] Osuna, el Almirante y Albu[r]querque sus medidas, que han de a[som]brarse por donde vino e[l] rayo. | No more can be done: we are working hard and it will be kept secret; and Osuna, the Admiral and Alburquerque are laying their plans, and will be astounded at where the lightning came from. |
| **Papel 3. El conde de Medellín al cardenal (ff. 50r-51v)** | **Paper 3. The Count of Medellín to the cardinal (ff. 50r-51v)** |
| Señor: De la honrra que V. Em. me hace estoy cierto. Deseara mi salud: téngola, vendito sea Dios, para servir a V. Em. Y es cierto que el tienpo es travajoso, y que si Dios no hace grandes milagros no podrá esperarse mejoría en nada de lo que pasa. | Sir: I am sure of the honour Your Eminence does me. You will be wishing me good health: I have it, God be praised, to serve Your Eminence. It is certain that these are hard times, and that unless God works great miracles no improvement can be hoped for in anything that is happening. |
| Yo no dudo que con el natural del Rey que se ha visto no hay que obrar en lo humano. Dios sí que puede mudar, y yo no me fiara deste modo de obrar teniendo entendimiento. | I do not doubt that, with the King's nature as we have seen it, there is nothing to be done by human means. God can indeed change things, and, having any sense, I would not trust this way of acting. |
| Yo diría mal si dige a V. Em. no se [ac]ordavan de su persona, [por]que todos le quieren y [le] buscarán; que al punto [de] V. Em. interviniendo yo no po[día] faltarle la veneració[n] y colocación jus[ta, y] a este intento obró mi [apl]icación como devía [e]n todo y con todos. | I would be speaking wrongly if I told Your Eminence that they did not remember you, for everyone loves you and will seek you out; and in the matter [of] Your Eminence, with me taking part, neither respect nor a fitting place could be wanting, and to that end I applied myself as I ought, in everything and with everyone. |
| De don Juan y sus opera[ci]ones sé lo que V. Em., porque ni busco a don Diego de Velasco, [ni] él a mí, ni conviene; y V. Em. hará muy vien, sin luz clara, no moverse. | Of don Juan and his doings I know what Your Eminence knows, because I do not seek out don Diego de Velasco, nor does he seek me, nor is it advisable; and Your Eminence will do very well, without clear light, not to move. |
| Y en todo y el arzovispado ha puesto a V. Em. Nuestro Señor para que le sirva y agrade; y que triunfen y se lleven los puestos, sea muy enorahena [enhorabuena]. El Rey lo padece; que lo haga el público es lástima, y los pobres, que pagarán lo que triunfa Valenzuela. | In everything, and in the archbishopric, Our Lord has placed Your Eminence so that you may serve and please Him; and if others triumph and carry off the posts, much good may it do them. The King suffers for it; that the public should do so is a pity, and the poor, who will pay for Valenzuela's triumphs. |
| Los demás nonbrados que dicen havía (tres cédulas de la presidencia de Flandes paradas): el duque de Osuna, Condestable y Monterey, y el ferrión deste. Nue[s]tro Señor nos tenga de su [ma]no, y Valenzuela tr[i]unfando en la cavall[e]riza y enprendien[do] obras. | The others they say were named (three warrants for the presidency of Flanders held up): the Duke of Osuna, the Constable and Monterrey, and this one's “ferrión” [?]. May Our Lord hold us in His hand, with Valenzuela triumphing in the royal stables and undertaking building works. |
| **Papel 4. El cardenal al conde de Medellín (ff. 52r-52v)** | **Paper 4. The cardinal to the Count of Medellín (ff. 52r-52v)** |
| Señor: A mí me sucede lo que a V. E., que no sé nada del señor don Juan. Una carta en respuesta de la mía tuve aquí de don Diego de Velasco, en que me decía me mandava Su Alteza le encomendase a Dios. | Sir: The same happens to me as to Your Excellency: I know nothing of the lord don Juan. I had a letter here from don Diego de Velasco, in answer to mine, in which he told me that His Highness bade me commend him to God. |
| Confieso a V. E. me tiene fuera de mí lo que pasa, y me lastima arto. A los ovispos nos piden un donativo. Mire V. E. el tienpo que pasa y lo que se ve. Yo responderé el martes como devo a mi dignidad. | I confess to Your Excellency that what is happening has me beside myself, and hurts me greatly. They are asking us bishops for a donation. Consider, Your Excellency, the times we are in and what we see. I shall answer on Tuesday as I owe to my rank. |
| Cierto que Osuna deve arto a V. E., pero los tienpos no son para esperimentar, [si]no lo que V. E. acredita; y [el] Rey es lástima cómo e[stá]. Juzgo no deve de tener c[ora]zón, pues acia mí me [ha] hecho más novedad lo que [ha] pasado después que salí. | Osuna certainly owes Your Excellency a great deal, but these are not times for experiments, only for what Your Excellency vouches for; and it is a pity to see how the King is. I judge that he must have no heart, for what has struck me most is what has happened since I left. |
| [Es c]osa vergonzosa l[o que] pasa en todo, y que Osuna [deve] de quererse le pague [lo] que ha gastado. | What goes on in everything is a shameful thing, and Osuna must want to be paid back what he has spent. |

<!-- /texto -->

With the doubts, the differences from the copy and who is who: [reading in English](lectura_cartas_aragon_1675.en.md) · [in Spanish](lectura_cartas_aragon_1675.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **syllabary with letters**. Each sign stands for a letter or for a syllable of consonant and vowel. There is no list of words: only “que” and the forms of address “V. E.” (Your Excellency) and “V. Em.” (Your Eminence) have a sign of their own. The words run on, with no gaps. Some three-figure numbers mean nothing.

**What the key is.** It is a table of equivalences, not a secret word. We have **reconstructed** it from a letter in the same volume that carries its solution, of the period, in the margin (ff. 135v-136r). We have not found it written down.

![Chart with a photo of each sign and, below in red, what it stands for](docs/img/cartilla.jpg)

*One example of the most used signs. Photos: Biblioteca Nacional de España, Mss/2043, ff. 28r and 50r, CC BY 4.0; cropped and enlarged.*

**1. The syllables.** The table goes by rows, with the vowels in order. The numbers run on; the written syllables change their consonant: “ta” is written and “da” is read.

| | a | e | i | o | u |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **p** | `21` | `22` | `23` | `24` | `25` |
| **s** | `26` | `27` | `28` | `29` | `30` |
| **m** | `31` | `32` | `33` | `34` | `35` |
| **t** | `36` | `37` | `38` | `39` | `40` |
| **n** | `ga` | `ge` | `gi` | `go` | `gu` |
| **ñ** | `ga~` |  |  | `go~` |  |
| **l** | `ya` | `ye` | `yi` | `yo` | `yu` |
| **d** | `ta` | `te` | `ti` | `to` | `tu` |
| **v, b** | `ca` | `ce` | `ci` | `co` | `cu` |
| **f** | `da` | `de` | `di` | `do` | `du` |

\* Does not occur in the texts we have read: supplied by the rule of the row (inferred).

**2. The letters.** From the letters, the six papers and page 496 we have copied 5,012 signs.

| Letter | What the sign looks like | Times |
|:---:|:---|:---:|
| **a** | the number 16 | 452 |
| **b, v** | the number 13 | 25 |
| **c, ç** | the number 20 | 217 |
| **d** | the number 7 | 20 |
| **e** | the number 19 | 405 |
| **f** | the number 14 | 2 |
| **g** | the number 12 | 61 |
| **h; also bu** | cu | 81 |
| **i** | the number 10 | 144 |
| **j** | the number 11 | 29 |
| **l** | an a with a loop | 277 |
| **m** | the number 9 | 1 |
| **n** | an a | 325 |
| **o** | an o crossed by a line | 292 |
| **p** | the number 6 | 21 |
| **q** | the number 2 | 16 |
| **r** | a figure 8 on its side, ∞ | 373 |
| **r** | a y with a thick tail | 19 |
| **s** | a cross | 248 |
| **t** | a small o | 25 |
| **u, v** | a low, flat u | 102 |
| **y** | the number 15 | 128 |
| **z** | the number 18 | 29 |

**3. The rest.**

| Sign | Stands for | Times |
|:---:|:---|:---:|
| `45` | que | 126 |
| `281` | V. E. (Your Excellency) | 17 |
| `278` | V. Em. (Your Eminence) | 23 |
| `910` | end of a sentence, like a full stop | 31 |
| `310`, `316`, `328`, `355`, `391`, `610`, `691`, `810`, `861`, `881`, `890`, `891` | nothing | 23 |

![Three lines of cipher with the value below each sign](docs/img/linea.jpg)

*Folio 28r: “I have seen what Your Excellency tells me, and I have obeyed you by saying yesterday that I was going to Madrid”. In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; cropped, with the values added.*

**How certain it is.** The table was closed with one page and worked on the next. Three values were added later, with the papers in view: `9` (m), which occurs only once, `278`, and the “bu” of `cu`.

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as they were written.*

---

### Two more letters and page 496 · 27 December 2026

![Above, three lines of signs; below, the same letter in ordinary Spanish](docs/img/f72_y_copia.jpg)

*Above, the start of the Count of Medellín's cipher letter (f. 72r). Below, its copy of the time (f. 75r): «Justamente se lastima V. Em. del estado de las cosas…» (Your Eminence rightly laments the state of things…). Photos: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; cropped, with labels added.*

**In one sentence:** the same key, unchanged, reads another whole letter and half of a third, and improves the earlier reading of page 496.

- **Paper 5 (ff. 72r-73v), the Count of Medellín to the cardinal.** We copied the signs before seeing its clear copy (f. 75r). **93.7% of the letters agree**; against the copies of other papers, 0.21 to 0.30. It speaks of Don Juan's letter to Zaragoza, of the Duke of Medinaceli's papers and of the count's "retirement from the palace".
- **The cipher says something the copy leaves out:** Don Juan's paper went "with no address and no seal string"; the copy has only "with no address".
- **Paper 6 (f. 660r), from the "Duke of Sogor[be]" to the cardinal: read in part.** It has no copy. He is asked to come to Madrid "even if only for three or four days". What looked like cipher on ff. 659r and 660v is the ink of f. 660r seen through the leaf.
- **Page 496 (ff. 492v-493r).** Against the decipherment of the time written beside it, our reading agrees 90% on f. 493r, and the one Cyphersolver had, 77%. It was not a blind test, because the clear column showed while we copied.

**What cannot be claimed.** Who the duke is, or the text of lines 8 to 11 of f. 660r.

---

### Test 1 and reading of the four papers · 26 December 2026

![Three lines of cipher with their value below](docs/img/linea.jpg)

*The beginning of the first paper (f. 28r). Photo: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; cropped, with the values added.*

**In one sentence:** the key comes from a letter with its solution in the margin, works on another page, and reads four papers that turned out to have their copy too.

- **The key was drawn from one page** (ff. 135v-136r) and closed before the next one was copied.
- **It works there:** only 3 signs of 248 without a value, and 0.989 agreement with the solution in the margin. Of 1,000 random tables, the best reaches 0.329.
- **We believed the four papers had no solution.** We copied and read them; afterwards, in the library's viewer, their copies turned up a few leaves away.
- **That serves as a second check:** the reading and the copy say the same, and where they do not, one can argue about which is right.

**What cannot be claimed.** That these papers were unknown, or that we are the first to read this cipher.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the closed key read a page set aside (ff. 136v-137r)? | **Yes.** Signs with a value, 98.8 % (95 % was required); agreement with the solution in the margin, 0.989 (0.90 was required; the best of 1,000 random tables, 0.329) |

The comparison of the four papers with their copies had no sealed prediction: it is a check made afterwards.

## What next

1. Review of the reading by an expert in palaeography or in the period.
2. Go through the volume and note which cipher letters have no clear copy: this key could read them.
3. Look for these papers in studies of don Juan José de Austria and Valenzuela.
4. Look for a clear copy of f. 660r, and look at f. 75v, where the copy of paper 5 goes on.

## Limits

- A single transcription, with no second reader.
- Three lines of f. 50v were copied after seeing the clear copy: a badly made crop had left them out. Two signs of the second paper were also corrected afterwards.
- The copies on ff. 32v, 48r and 49r were read in the viewer, without downloading the photos.
- The prediction was saved in the history before the result, but that history was made on the author's computer.

## Where to read the results

| File | Content |
|:---|:---|
| [`lectura_cartas_aragon_1675.en.md`](lectura_cartas_aragon_1675.en.md) | **Reading** in English, with doubts and notes |
| [`lectura_cartas_aragon_1675.md`](lectura_cartas_aragon_1675.md) | The same reading, in Spanish |
| [`informe_cartas_aragon_1675.md`](informe_cartas_aragon_1675.md) | Work log: tests and decisions (in Spanish) |
| [`resultados/edicion_v2.txt`](resultados/edicion_v2.txt) | What the key gives, line by line |
| `resultados/transcripcion_v1_papel1.txt` to `…papel4.txt` | The signs of the four papers |
| `resultados/copia_en_claro_papel1.txt` to `…papel4.txt` | The copies of the period |
| `resultados/transcripcion_v1_f72_74.txt`, `…_f660.txt`, `…_img496.txt` | The signs of the second round (papers 5 and 6, image 496) |
| `resultados/copia_en_claro_f75r.txt`, `resultados/margen_img496.txt` | Their clear texts of the period |
| `resultados/cotejo_f72_74.json`, `resultados/cotejo_img496.json` | The comparisons |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | The page the key comes from, with its margin |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | What was expected of test 1, written beforehand |
| [`analisis/tabla_1675.py`](analisis/tabla_1675.py) | The closed key used in the test |
| [`analisis/tabla_1675_v2.py`](analisis/tabla_1675_v2.py) | What was added later |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce it

You need Python 3.11, and Pillow for the figures. The photos are not included: download them following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py .
python3 -I analisis/edicion.py .
python3 -I analisis/generar_textos.py .
python3 -I analisis/cotejar_f72_74.py .
python3 -I analisis/cotejar_img496.py .
```

The first command compares hashes; the second repeats test 1; the third reads the four papers and compares them with their copies; the fourth checks the reading against the key, letter by letter. The last two compare the second round with its clear texts; the last one takes, as an optional second argument, Cyphersolver's reading (the letter lines of its `targets/aragon1676/decryption.txt`). The transcription was made by a model looking at the images, so no script can repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, *Correspondencia de Pascual de Aragón, Cardenal arzobispo de Toledo con su hermano don Pedro de Aragón*, Mss/2043 ([record](https://bnedigital.bne.es/bd/es/card?id=c2534ea7-8a02-47d4-bfb1-7e12fcc71fae)), CC BY 4.0.
- First modern work we know of on this cipher: Brice Dudout, on [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/aragon1676), CC BY 4.0.

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
