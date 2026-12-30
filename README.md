# The Cardinal of Aragón's cipher, about 1675: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1675).

> **Status: the key has been reconstructed and tested, and it reads the first four papers, another letter and thirteen more that have no clear copy. A letter in another cipher now has its key too.** The first papers were not lost texts: the same volume keeps a clear copy of each, made at the time. We read them before seeing it, and it agrees. The work still needs review by an expert. [Here is the reading](lectura_cartas_aragon_1675.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What they say](#what-the-papers-say-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What next](#what-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 30 December 2026.*

The Biblioteca Nacional de España holds a volume of letters of Pascual de Aragón, cardinal and archbishop of Toledo, from 1675 to 1677 (Mss/2043). Many are in cipher. This study reconstructs the key and uses it to read four papers exchanged between the cardinal and the Count of Medellín. We have since gone through the whole volume and read the **thirteen cipher letters for which we found no clear copy**.

This is a historical and linguistic study. “Cipher”, “key” and “decipher” refer only to these seventeenth-century texts.

![Above, a sheet written in numbers and signs; below, the same letter in ordinary Spanish](docs/img/cifra_y_copia.jpg)

*Above, the first paper in cipher (f. 28r). Below, its copy of the period (f. 29r). The boxes mark the same opening: “I have seen what Your Excellency tells me, and I have…”. Photos: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; cropped, with the marks added.*

### What we know

- **What they are about.** The court of the young Charles II. The cardinal prepares his arrival in Madrid; Medellín tells him that the King is firm, and that the tutor and the confessor must be kept happy. In the other two papers Valenzuela is already triumphing, and the bishops are being asked for money.
- **The system.** One sign for each letter or each syllable, with the words run together.
- **The key works on text that was not used to make it.** On a page set aside it got 98.9 % of the letters right (test 1).
- **The four papers agree with their copies:** between 0.97 and 0.99 out of 1. Against the copy of another paper, never more than 0.27.
- **A fifth letter (ff. 72r-73v) agrees with its copy in 93.7% of the letters**, read with the key unchanged (27 December).
- **The thirteen letters with no copy (December 1675 to March 1677) can be read with that key too.** In them the cardinal fears that Valenzuela may return, discusses whom the King should marry and, once Don Juan José de Austria is in power, tells how the Queen Mother is treated and complains that he is used “as a courier”. [Full reading](lectura_trece_cartas_1675_1677.en.md), a draft. The signs have been copied twice.
- **There is a second cipher, and it has a key too.** It is that of a letter of January 1677 (f. 558r-v). The table was drawn from one side of the leaf and got 72 of 76 signs right on the other (test 2). Brice Dudout had sent in theirs earlier, made separately ([see below](#earlier-work)).
- **In some places the cipher corrects the copy.** Where the copy says «los demas no haura dos» (there will not be two), the cipher says «los demás nonbrados» (the others named). [Full list](lectura_cartas_aragon_1675.en.md#what-the-cipher-says-and-the-copy-does-not).

### What we do not know

- **What the “ferrión” is** that the third paper mentions.
- **The exact dates of the first papers.** They carry none; the first two seem to be from late October 1675 (inferred).
- **Who the “Duke of Segorbe” is** in two of the thirteen letters. Don Pedro Antonio, the cardinal's brother, claimed that title; we have not checked whether it is he (NOT VERIFIED).
- **What the line ends hidden by the fold say** in the thirteen letters. What we completed from the sense is in square brackets.
- **Everything the pieces in the Count of Medellín's cipher say.** For ff. 33r, 37r-38v, 40r and 41r Brice Dudout has sent in a key ([pull request 5359](https://github.com/dbourdeau/cyphersolver/pull/5359)), not yet reviewed. Ff. 34r and 250r are in the same cipher and have their text in clear at the foot (seen in the viewer).

### Earlier work

Brice Dudout studied this cipher before us. In November 2026 they published on Cyphersolver a partial key and a reading in part of another page of the volume ([their notes](https://github.com/dbourdeau/cyphersolver/tree/main/targets/aragon1676)). Before making our key we had seen some 45 loose values in those notes. Ours was drawn from a different letter, sign by sign, and we did not open theirs until ours was closed; but it is not fully independent. We have found no published modern reading of these four papers, though we have not exhausted the search.

Of the thirteen letters with no copy, one already had an almost complete reading: f. 660r, which Cyphersolver published on 27 December 2026 with our key ([reading 3](https://github.com/dbourdeau/cyphersolver/blob/main/targets/aragon1676/medellin_reading_3.md)). Of the other twelve we have found none. We have not been able to consult Estenaga's biography of the cardinal or Maura's books on the reign.

**Our key to the second cipher (f. 558) is not the first.** Brice Dudout sent theirs to Cyphersolver on 30 December 2026 at 04:55 UTC ([pull request 5356](https://github.com/dbourdeau/cyphersolver/pull/5356)); ours was sent at 09:34 ([issue 5412](https://github.com/dbourdeau/cyphersolver/issues/5412)). The two were made separately: we had not seen theirs, and learned of it after publishing. They agree on almost every value.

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

- *Writers and recipients:* **[Pascual de Aragón](https://en.wikipedia.org/wiki/Pascual_de_Arag%C3%B3n)**, cardinal and Archbishop of Toledo; the **[Count of Medellín](https://es.wikipedia.org/wiki/Pedro_Portocarrero_y_Arag%C3%B3n)** (in Spanish), who attends the king in the palace; **[Don Pedro Antonio de Aragón](https://en.wikipedia.org/wiki/Pedro_Antonio_de_Arag%C3%B3n)**, the cardinal's brother; and the “Duke of Segorbe”, whom we have not identified: Don Pedro claimed that title, but we have not checked whether it is he.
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

### The thirteen letters with no clear copy

This is a draft, with the signs copied twice. “[ ]” is what the fold hides, completed here from the sense, because there is no copy. “(?)” marks what is uncertain. In italics, what the letter has in clear, sometimes summarised. The spelling is modern.

<!-- trece -->
| No. | Folios | Place and date | From whom to whom | What it is about |
|:---:|:---:|:---:|:---|:---|
| 1 | 79r-81r | Toledo, 28 December 1675 | The cardinal to Don Pedro | Valenzuela, Monterrey and the King's "slavery" |
| 2 | 169r-170v | Ventosilla, 1 February 1676 | The cardinal to Don Pedro | Fear that Valenzuela may return; the Council of War |
| 3 | 171r-172r | Ventosilla, 5 (?) February 1676 | The cardinal to Don Pedro | Whom the King should marry |
| 4 | 179r-180r | Toledo, 10 February 1676 | The cardinal to Don Pedro | The Bishop of Girona; Osuna wants to be lord high steward |
| 5 | 182r-183r | Toledo, 16 February 1676 | The cardinal to Don Pedro | Medinaceli, Valenzuela and a paper from Don Juan |
| 6 | 185r-186r | La Puente, 22 March 1676 | The cardinal to Don Pedro | The artillery, Italy and Alburquerque |
| 7 | 587r-587v | Aranjuez, March 1677 | The cardinal to Don Pedro | The Queen Mother will not see how she stands |
| 8 | 588r-589r | Aranjuez, 5 (?) March 1677 | The cardinal to Don Pedro | The Queen Mother does not want to leave Aranjuez |
| 9 | 614r-615r | Aranjuez, 22 (?) March 1677 | The cardinal to Don Pedro | Don Juan and the journey to Aragon |
| 10 | 656r-657r | Villasequilla, 25 March 1677 | The cardinal to Don Pedro | How the Queen Mother and the cardinal himself are treated |
| 11 | 675r-675v | Toledo, 27 (?) March 1677 | The cardinal to Don Pedro | "Using me as a courier": the cardinal does not want to go to Aragon |
| 12 | 658r | No date; March 1677 | The cardinal to the Duke of Segorbe | Everyone is already talking about the journey |
| 13 | 660r | No date; March 1677 | The Duke of Segorbe to the cardinal | The duke tells what he knows of the journey to Aragon |

<details>
<summary><b>The thirteen letters in full, in Spanish and English</b></summary>

| Spanish | English |
|:---|:---|
| **1. El cardenal a D. Pedro · Toledo, 28 de diciembre de 1675 (79r-81r)** | **1. The cardinal to Don Pedro · Toledo, 28 December 1675 (79r-81r)** |
| *[En claro: la carta del Prior y los curatos; es fuerza apele el Prior]* al vicecanciller, que fue quien tiene obligación de favorecerle. *[En claro: le consuela lo que dice D. Esteban Carrillo.]* | *[In clear: the Prior's letter and the parishes; the Prior must appeal]* to the vice-chancellor, who was the one with a duty to favour him. *[In clear: he is comforted by what Don Esteban Carrillo says.]* |
| […] Qué razón tiene V.E. en lo que [di]ce de Monterrey: muy mal aco[n]sejado es, si no es que juzg[a qu]e ha de tener miedo [a] Valenz[u]ela y le ha de satisface[r …] que todo está tan sin conc[ie]rto que no hay que discurri[r]. Enviaré a V.E. la copia de [l]o que respondiere al r[ey (?)] en la pedidura, que aunque no [lo] leerá, cumplo con mi [o]bligación. En rar[a] esclavitud tienen [a]l Rey, y el que ha de parar, Medinaceli. Y cierto, con gracia dice V.E. lo de Astorga. La verdad es que parece no deja de tener justicia, siendo con lo que se granjea el obrar mal, *y lo que me admira,* la serenidad con que están los que obran así; pues D. Diego de Velasco despachó correo, algo pasaría en el Consejo, y falta haría V.E. *Pero él se reirá, porque V.E., según lo que veo en todos (?),* si él se inquietara, no sé dónde habíamos de dar. Valenzuela se quedará. Y a mi ver *[en claro: elogia los papeles que junta D. Pedro],* que no me ha parecido gran [c]osa. A mí me meten en danz[a] en uno de los versos en que [l]lame (?) al señor D. Juan *[sigue en claro].* | […] How right Your Excellency is in what you [s]ay of Monterrey: he is very badly advised, unless he thinks he must be afraid [of] Valenzuela and has to satis[fy] him […] for everything is so out of order that there is no use in reasoning. I shall send Your Excellency the copy of what I answer the K[ing (?)] on the request; although he will not read [it], I do my duty. They hold the King in strange slavery, and the one who will end up so, Medinaceli. And indeed Your Excellency is witty about Astorga. The truth is that he does seem to have justice on his side, since acting badly is how one gets on; *and what astonishes me,* the calm of those who act like this; for Don Diego de Velasco sent off a courier, something must have happened in the Council, and Your Excellency must have been missed there. *But he will laugh, because Your Excellency, from what I see in everyone (?),* if he were to worry, I do not know where we should end up. Valenzuela will stay. And in my view *[in clear: he praises the papers Don Pedro collects],* which did not seem to me any great thing. They bring me into the dance in one of the verses, in which it calls (?) lord Don Juan *[goes on in clear].* |
| *Posdata de su mano: remito a V.E. lo que me escribe* Medellín *[y lo que (?)] le respondí; mucho siento lo que V.E. me dice* […] | *Postscript in his own hand: I send Your Excellency what* Medellín *writes to me [and what (?)] I answered him; I am very sorry for what Your Excellency tells me* […] |
| **2. El cardenal a D. Pedro · Ventosilla, 1 de febrero de 1676 (169r-170v)** | **2. The cardinal to Don Pedro · Ventosilla, 1 February 1676 (169r-170v)** |
| *Confieso a V.E.* he tenido pesadumbre de que V.E. pudiese entender de que yo juzgaba al de Medinaceli movía a V.E. a nada que no fuese saliendo de él; pues quien conoce a V.E., ¿cómo podía (?) en los tiempos presentes [per]suadirse a otra cosa? Que […] conozco a mí, y lo que V.E. tie[ne que] disimularme por la honra [que me] hace; y así, hallo cuá[n] poco a propósito soy [par]a nada. Y V.E. tocará cuán [po]co se ha mudado todo en lo [sus]tancial, y en el estado [de e]se manejo hallará V.E. cu[án]to puede temerse vuelva Va[len]zuela, y las máximas del s[…] raras. La artiller[ía, bi]en reconocido tengo que [e]stará a su celo de V.E., y se[…] lo que se malbarata de arma[s (?) …]. En los ejércitos y en todas partes hallará V.E. gran lástima; pero en mano de V.E. serán harto menos. Y es muy de V.E. pasar por el trabajo de ir al Consejo de Guerra, pues quitará V.E. con eso los cuentos que suele haber. | *I confess to Your Excellency* that it has grieved me that you could think I judged that the Duke of Medinaceli was moving you to anything that did not come from himself; for whoever knows Your Excellency, how could they (?) in the present times [per]suade themselves of anything else? For […] I know myself, and what Your Excellency h[as] to overlook in me for the honour [you] do [me]; and so I find how unfit I am for anything. And Your Excellency will see for yourself how little everything has changed in [sub]stance, and in the state [of t]hat business you will find how much it is to be feared that Valenzuela may return, and the strange maxims of the […]. The artillery, I am well aware, will be in the care of Your Excellency's zeal, and […] what is squandered in arm[s (?) …]. In the armies and everywhere Your Excellency will find great pity; but in your hands there will be far less of it. And it is very like Your Excellency to take the trouble of going to the Council of War, for that will put an end to the usual tales. |
| *Posdata de su mano, copiada en parte: … lo que no cree V.E. de mí.* [Mede]llín *no me dice nada, sino que está* [re]tirado. | *Postscript in his own hand, copied in part: … what Your Excellency does not believe of me.* [Mede]llín *tells me nothing, except that he is* [with]drawn. |
| **3. El cardenal a D. Pedro · Ventosilla, 5 (?) de febrero de 1676 (171r-172r)** | **3. The cardinal to Don Pedro · Ventosilla, 5 (?) February 1676 (171r-172r)** |
| *¡Cuán de la comprensión y prudencia de V.E. ha sido* lo que V.E. dijo a Medinaceli! Él debe de estar con gran miedo. Y mire V.E., con tanto como Dios le dio, y cuando V.E. no consiga más que el casar al Rey con la de Baviera, siendo de tales prendas, hace un gran servi[ci]o a Dios. En mi entender […] apartar el desatino, así de la [ar]chiduquesa como de la her[ma]na de la Reina, y pasen lo que h[a] descubierto el Rey, que se […] atender por todas razone[s a] casarle con quien es[té] bien hallado, y no con qu[ie]n aborrezca. Y V.E. se a[seg]ure es menester gran [re]medio en los asientos, po[rque] no es creíble lo que le [cue]stan al Rey. Y me pong[o a] los pies de V.E. por lo que [me fa]voreció a mí con lo qu[e] dijo. Él es notable, y se conoce de todo cuán sin pies ni cabeza anda eso. Y buen ensanche de conciencia es el de Alburquerque y Almirante en querer volver a Valenzuela. | *How worthy of Your Excellency's understanding and prudence was* what you said to Medinaceli! He must be in great fear. And look, Your Excellency, with as much as God gave you, even if you achieve no more than marrying the King to the Bavarian lady, whose qualities are such, you do God a great service. In my opinion […] put aside the folly both of the archduchess and of the Queen's sister, and let them suffer what the King [has] found out, that […] attend for every reason [to] marrying him to someone he will be happy with, and not to someone he may loathe. And be assured, Your Excellency, that a great remedy is needed in the crown loans, because what they cost the King is beyond belief. And I put myself at Your Excellency's feet for the favour [you did] me in what you said. He is remarkable, and one can tell from everything how that business goes with neither feet nor head. And a fine widening of the conscience it is in Alburquerque and the Admiral to want to bring Valenzuela back. |
| **4. El cardenal a D. Pedro · Toledo, 10 de febrero de 1676 (179r-180r)** | **4. The cardinal to Don Pedro · Toledo, 10 February 1676 (179r-180r)** |
| *Puedo asegurar a V.E. me ha lastimado mucho la carta que remite a V.E. el Obispo de Gerona,* y bien rara cosa es, en tal calamidad, Medinaceli apriete a aquellos pobres hombres; *[en claro: Dios pagará a D. Pedro el consuelo de lo que escribió al Obispo]. Cuando veo* a Osuna preten[di]ente de la mayordomía ma[yo]r y me acuerdo de lo que nos [di]jo Medellín, paso la con[side]ración al buen ánimo [co]n que la solicitará. Cie[rto] es cosa perdida lo que pasa. [Q]uirós bravamente se a[yu]da; y que cierto es como […]aría V.E. estas cosas [cu]ando se divertía V.E. en [el j]ardín. | *I can assure Your Excellency that the letter the Bishop of Girona sends you has grieved me much,* and it is a very strange thing that in such a calamity Medinaceli should press those poor men; *[in clear: God will repay Don Pedro for the comfort of what he wrote to the Bishop]. When I see* Osuna a claimant to the post of lord high steward, and remember what Medellín told us, I turn to thinking of the good spirit [with] which he will ask for it. Certainly what is happening is past saving. Quirós helps himself mightily; and it is certain, as Your Excellency would […] these things when you were amusing yourself in [the] garden. |
| **5. El cardenal a D. Pedro · Toledo, 16 de febrero de 1676 (182r-183r)** | **5. The cardinal to Don Pedro · Toledo, 16 February 1676 (182r-183r)** |
| La de Lerma se fue, con lo que pone en desengaño cada día; y V.E. repare cómo son los consejos y lo que se pagaba de ellos, como ha permitido Dios lo que V.E. me dice [de] Medinaceli. Con tanto como recae en él, no le basta para traer una vida con menos zozobra de la que con él pasa. Lo de [Va]lenzuela es cosa r[idí]cula, escandalizando [al] mundo, y harto bien impr[opi]o es; y no sé qué fruto puede [se]r el que su mujer gobierne (?) [los] bosques. Hame hecho n[ove]dad lo que V.E. me dice de la boda [de la] hija de D. Luis Ponc[e]. *[En claro: Muchos papeles con que V.E. me ha favorecido … y no tuviera por menos milagro el que llegasen]* las cartas de Monterón (?) a[l R]ey y le hiciesen fue[rz]a, y el papel del señor D. [Ju]an, con sobrescrito […], han venido esta estafe[ta]; y no juzgara yo el tiempo era para esto, cuando el mundo sabe lo que ha pasado, que no podía nada mejorar de la expectación con que quedó el señor D. Juan. | The Lerma lady has gone, which undeceives one more each day; and let Your Excellency note what the councils are like and how much store was set by them, since God has allowed what you tell me [of] Medinaceli. With all that falls on him, it is not enough for him to lead a life with less anxiety than the one he goes through with him. The business of Valenzuela is a r[idic]ulous thing, scandalising [the] world, and quite impr[ope]r it is; and I do not know what fruit can come of his wife governing (?) [the] royal woods. What Your Excellency tells me of the wedding [of the] daughter of Don Luis Ponc[e] was n[ew]s to me. *[In clear: Many papers with which Your Excellency has favoured me … and I should hold it no less a miracle that]* the letters of Monterón (?) should reach [the K]ing and sway him, and the paper of lord Don Juan, with a cover address […], have come by this post; and I should not have thought this was the time for it, when the world knows what has happened, for nothing could improve on the expectation in which lord Don Juan was left. |
| **6. El cardenal a D. Pedro · La Puente, 22 de marzo de 1676 (185r-186r)** | **6. The cardinal to Don Pedro · La Puente, 22 March 1676 (185r-186r)** |
| Bien creo el celo de V.E. […] trabajará en la artill[e]ría. Ojalá ayuden a […] para que logre el dar fo[rm]a a lo que siempre he con[side]rado no la tenía. Y las nuevas [de] Italia, poco consuelo […]; si no nos ayudamos, cu[án]tos habrá que a Albur[quer]que le deseen no viva es[per]ando el logro de su ambición, y no el desengaño; y en [es]te tiempo, señor, que no se mide […] razón, siempre se pue[de] temer de no caer en peor. | I do believe Your Excellency's zeal […] will work on the artillery. I hope they help […] so that you manage to give a shape to what I have always thought had none. And the news [from] Italy, little comfort […]; if we do not help ourselves, how many there will be who wish that Albur[quer]que may not live waiting for his ambition to be fulfilled, rather than for disillusion; and in [th]ese times, sir, when […] reason is not the measure, one may always fear falling into something worse. |
| **7. El cardenal a D. Pedro · Aranjuez, marzo de 1677 (el día queda en el pliegue) (587r-587v)** | **7. The cardinal to Don Pedro · Aranjuez, March 1677 (the day is lost in the fold) (587r-587v)** |
| *[En claro: ha topado a la Reina con jaqueca, no la ha visto, y ha querido salga el parte,]* que no parece se desengaña que su hijo no querrá tan frecuente correspondencia y tener que escribir una carta cada día; y es lástima no se desengañe del estado en que se halla. Y aseguro a V.E. es gran penalidad andar con estas señoras. | *[In clear: he found the Queen with a migraine, has not seen her, and wanted the dispatch to go,]* for she does not seem to realise that her son will not want such frequent correspondence, and to have to write a letter every day; and it is a pity that she does not see the state she is in. And I assure Your Excellency that it is a great hardship to deal with these ladies. |
| **8. El cardenal a D. Pedro · Aranjuez, 5 (?) de marzo de 1677 (588r-589r)** | **8. The cardinal to Don Pedro · Aranjuez, 5 (?) March 1677 (588r-589r)** |
| [Aseguro a V.E.] que lo que aquí se pasa lo sabe Dios, y ahora ando a pleito para que se señale día para salir; *y las cosas caseras de la casa de la Reina, costándome harto embarazo.* Y la camarera le parece ha de resucitar desde aquí; *y habiendo enviado a D. Pedro de Porras y al Dr. Fariñas al Alcázar a ver las posadas de las damas, uno dice una cosa y otro otra, según he oído.* Y la Reina tiene mala gana de salir de aquí, *y no sé qué h[…]* quiere aguar[dar] la respuesta de su corre[o]. El gasto que hacen aqu[í e]s considerable, y yo pi[en]so que la Reina no se desenga[ña] del estado en que se halla, [y] muchos de los que la acom[pa]ñan. *Mucho me he admirado de lo que V.E. me di[ce de]* D. Agustín Espínola, [y c]ierto no sé qué lo pueda ha[ber] ocasionado, cuando sabe qué medido es él y que se ha resguardado; pero con[fie]so a V.E. en los chismes [que de]ben de andar estarán metidos todos. *Bien creo yo deseará* despachar a Montesarcho; pues ve V.E. en qué manejo vino con Su Alteza y cuán antiguo es lo que Montesarcho hizo. *Bien contento estará Humanes y D. Diego de Portugal, que* nunca creí echara por este lado. | [I assure Your Excellency] that God knows what goes on here, and now I am fighting to have a day set for leaving; *and the household matters of the Queen's house, which give me trouble enough.* And the lady-in-waiting thinks she is going to rise again from here; *and having sent Don Pedro de Porras and Dr Fariñas to the Alcázar to see the ladies' lodgings, one says one thing and the other another, from what I have heard.* And the Queen has little wish to leave here, *and I do not know what […]* she wants to wait for the answer brought by her courier. What they spend here is considerable, and I think the Queen does not see the state she is in, [nor do] many of those who are with her. *I was much astonished by what Your Excellency tells me [of]* Don Agustín Espínola, and truly I do not know what can have caused it, when it is known how measured he is and that he has kept himself safe; but I confess to Your Excellency that in the gossip [that m]ust be going round they will all be mixed up. *I do believe he will want* to send Montesarcho off; for Your Excellency sees in what dealings he came with His Highness, and how old is the thing that Montesarcho did. *Humanes will be well pleased, and Don Diego de Portugal, who* I never thought would go off this way. |
| **9. El cardenal a D. Pedro · Aranjuez, 22 (?) de marzo de 1677 (614r-615r)** | **9. The cardinal to Don Pedro · Aranjuez, 22 (?) March 1677 (614r-615r)** |
| *Doy a V.E. infinitas gracias por el* aviso que me da de haberse quedado el señor D. Juan con mi carta, que siempre me pude prometer lo mismo, porque nunca creí el de Medina hubiera hablado palabra si no es con or[den] del de Su Alteza, porque le he conocido muy estrecho de no exc[e]der de aquella voluntad. No sé cómo el señor D. [J]uan podrá hallar sa[li]da a tanto como se le di[ce], y siendo de justici[a]. *Aseguro a V.E. que* no entien[do] estas cosas, y que Su Alteza no sé con quién c[o]nfiere. Y en la jorna[da] de Aragón, por lo que apunta Medinaceli, debe de quere[r]me solo para que yo pase a […]; de todas maneras se pade[ce]. Y acuérdome lo que V.E. me di[jo] me había de suceder en Madrid, y siempre, por eso, me ha debido poco la Corte. | *I give Your Excellency endless thanks for the* news that lord Don Juan kept my letter, which I could always have promised myself, because I never believed that the Duke of Medina would have said a word except by order of His Highness's man, for I have known him to be very strict in never going beyond that will. I do not know how lord Don Juan will find a way out of all that he is told, and that with justice. *I assure Your Excellency that* I do not understand these things, and that I do not know with whom His Highness takes counsel. And in the journey to Aragon, from what Medinaceli hints, he must want me only so that I go on to […]; in any case one suffers. And I remember what Your Excellency told me would happen to me in Madrid; and for that reason I have always cared little for the Court. |
| **10. El cardenal a D. Pedro · Villasequilla, 25 de marzo de 1677 (656r-657r)** | **10. The cardinal to Don Pedro · Villasequilla, 25 March 1677 (656r-657r)** |
| Cosa rara es cómo se trata a la Reina, y cuán sin atender a su decencia; y a mí a ultrajarme, que las palabritas del señor D. Juan son para reducirme a la pasiva. Y cierto que le hiciera dolor a V.E. la Reina, que en lo interior no sé qué se tendrá, pero en lo exterior no hay pobre más rendi[da], y como me decía hoy, me podí[a]n haber llamado tantos dí[as] como he estado en Aranjuez, y ahora quiere[n] la haga falta, cuando necesita de mi asistenci[a] para componer sus cosas y entrar con alguna de[c]encia en Toledo. Remito a V.E. copia de lo que me escri[be] Eguía, y le respondo; y [ta]mbién el señor D. Juan, lo mismo de Medinaceli, y V.E. [se] persuada que todo se lo ha comunicado a Su Alteza. Si es[tas] respuestas agradasen a V.E. como esotras, me fuera de gran consuelo. Y bueno es lo de Medina Sidonia: todo es emplastar; y créame V.E., no hay de quien fiar. | It is a strange thing how the Queen is treated, and with how little regard for her dignity; and as for me, to insult me, for the fine little words of lord Don Juan are meant to reduce me to doing nothing. And truly the Queen would move Your Excellency to pity, for what she has within I do not know, but outwardly there is no poor woman more worn out, and as she was telling me today, they could have called me on any of the many days I have been in Aranjuez, and now they want me to fail her, when she needs my help to put her affairs in order and to enter Toledo with some dignity. I send Your Excellency a copy of what Eguía writes to me, and my answer; and lord Don Juan too, the same about Medinaceli, and let Your Excellency be persuaded that he has passed it all on to His Highness. If these answers pleased Your Excellency as those others did, it would be a great comfort to me. And that is a fine business of Medina Sidonia's: it is all patching up; and believe me, Your Excellency, there is no one to trust. |
| **11. El cardenal a D. Pedro · Toledo, 27 (?) de marzo de 1677 (675r-675v)** | **11. The cardinal to Don Pedro · Toledo, 27 (?) March 1677 (675r-675v)** |
| *Por lo que V.E. verá por las dos cartas cuyas copias remito a V.E., lo que se ofrece;* y si a V.E. parecieren bien, serán mi mayor consuelo. El señor D. Juan me trata como V.E. considerará, y ha de ser imposible mantenerme con él. Y mire V.E. si me metí con las cosas de la Reina, o me metió; y cómo ni me quiere hacer obrar y traerme como correo. Y qué graciosa cosa es pensar que pase a [A]ragón, y más conociendo lo que se tiene en el señor D. Juan. *V.E. deseare esté convalecido…* | *From the two letters whose copies I send, Your Excellency will see what there is to say;* and if they seem right to you, they will be my greatest comfort. Lord Don Juan treats me as Your Excellency may imagine, and it will be impossible for me to hold on with him. And look, Your Excellency, whether I meddled in the Queen's affairs or he put me in them; and how he does not even want to let me act, and uses me as a courier. And what a funny thing it is to think that I should go on to Aragon, all the more knowing what one has in lord Don Juan. *I should wish Your Excellency to be recovered…* |
| **12. El cardenal al duque de Segorbe · Sin fecha; marzo de 1677 (inferido por el sitio en el tomo) (658r)** | **12. The cardinal to the Duke of Segorbe · No date; March 1677 (inferred from its place in the volume) (658r)** |
| Veo lo que V.E. me dice en cuanto a la jornada, y no sé que nada pueda ser más público, porque no hay del menor al mayor nadie que no lo sepa. Lo que me sucede escribo a Eguía, y porque V.E. lo sabrá, no lo repito. No sé el empleo que se me quiera dar, y cuando lo oiga lo pensaré, porque deseo caer en la cuenta de cómo se me trata y no qué se quiere de mí. | I see what Your Excellency tells me about the journey, and I do not know that anything could be more public, because from the least to the greatest there is no one who does not know it. What is happening to me I write to Eguía, and since Your Excellency will hear of it, I do not repeat it. I do not know what employment they may want to give me, and when I hear it I shall think about it, because what I wish to understand is how I am treated, and not what is wanted of me. |
| **13. El duque de Segorbe al cardenal · Sin fecha; marzo de 1677 (inferido por el sitio en el tomo) (660r)** | **13. The Duke of Segorbe to the cardinal · No date; March 1677 (inferred from its place in the volume) (660r)** |
| Lo que puedo responder a V.Em. en lo que toca a la jornada de Aragón es que, luego que oí hablar en ella, di cuenta a V.Em. en la forma que me permitía el silencio de entonces, añadiendo había entendido el que V.Em. sería uno de los que fuesen a ella. Hoy no está pública, aunque hay orden de ir previniendo lo que toca a criados. Persuádome que hasta que V.Em. esté acá no se publicará, para lo cual se insta en que venga V.Em. siquiera por tres o cuatro días. | What I can answer Your Eminence about the journey to Aragon is that, as soon as I heard it spoken of, I told Your Eminence of it in the way that the silence of that time allowed me, adding that I had understood that Your Eminence would be one of those to go on it. Today it is not public, although there is an order to start getting ready what concerns the servants. I am persuaded that it will not be made public until Your Eminence is here, and for that reason they press Your Eminence to come, even if only for three or four days. |

</details>

<!-- /trece -->

With what the key gives line by line: [reading in English](lectura_trece_cartas_1675_1677.en.md) · [in Spanish](lectura_trece_cartas_1675_1677.md).

<!-- clave -->
### The letter in another cipher (f. 558r-v), January 1677

It is from a brother of the cardinal, perhaps Don Pedro Antonio (inferred), and speaks of the prior of the Escorial, who is complaining to the nuncio over the immunity of the Church. It must be the conflict over Valenzuela, who had taken refuge in the monastery (inferred). In **bold**, what is in cipher; in square brackets, what is missing or hidden by the fold.

| Spanish | English |
|:---|:---|
| [Mi Señor y mi Hermano:] **El Rey** respondió que daría **providencia** a lo que representavan. **El Prior del Escurial**, que estava aguardando a**l Señor don Juan** para tomar resolución en todo, acudieron al **Nuncio**; y [h]a estado con**migo**, porque le decían que avían muchas cosas contra la **inmunidad eclesiástica**. | [My Lord and my Brother:] **The King** answered that he would **see to** what they put to him. **The Prior of the Escorial**, who was waiting for **the lord don Juan** before deciding anything, and the others, went to the **Nuncio**; and he has been with **me**, because they were telling him that many things had been done against the **immunity of the Church**. |
| Y me dio el **memorial** que le [presenta]**ron**. Díxele era **miedo de los frayles**, que no avía tal. Llevé el **memorial al Duque de Medina** para que le **leyese al Rey**, y que yo escrivía a **Medina Sidonia** (como lo e echo, y el **Duque de Alva a su hijo**) esté con cuydado, | And he gave me the **petition** they had handed him. I told him it was **the friars' fear**, that there was no such thing. I took the **petition to the Duke of Medina** so that he would **read it to the King**, and said that I was writing to **Medina Sidonia** (as I have done, and the **Duke of Alba to his son**) to take care, |
| y que en ningún caso **su ecelencia ni el** [Señor] **don Antonio de To**[le]**do** diesen ocasión al **Nuncio** tocante a **la inmunidad**. **El Nuncio** [me dijo] terná quieto su ánimo estando V. [Em.] aquí; que le asegure podrá tenerle [quieto]. | and that in no case should **His Excellency or** [the lord] **don Antonio de Toledo** give the **Nuncio** any occasion as to **the immunity**. **The Nuncio** [told me] he will keep his mind at rest if Your [Eminence] is here; that I may assure you he can keep it [at rest]. |
| Dí[xe] a **Medina** juzgava se devía **mantener el Rey** para con **la Reyna** en lo que avrá respon[di]do, diciéndole que ya savrá lo **inquieto** que estava todo esto, y **la uni**[ón] que tenían con el **Señor don Juan**, [y] que era fuerza **aguardar a que viniese**, para que con su [cons…] **se quieta**[se]… | I told **Medina** that I thought **the King should hold firm** with **the Queen** in what he will have answered, telling her that she must know by now how **unquiet** all this was, and **the union** they had with **the lord don Juan**, [and] that they had to **wait until he came**, so that with his [couns…] things **would grow quiet**… |

The rest of the letter is only in clear (ff. 556v-557v). It says that the King goes “dando bueltas” (round and round) the galleries of the Retiro and that Don Juan is badly needed. It has no date. Don Juan entered Madrid on 23 January 1677 ([Wikipedia, in Spanish](https://es.wikipedia.org/wiki/Fernando_de_Valenzuela); [Baret, in French](https://fr.wikisource.org/wiki/Le_Favori_d%E2%80%99une_reine_-_Don_Ferdinand_de_Valenzuela), says the 25th), so it was written before that (inferred). Baret names Medina Sidonia and Antonio de Toledo, son of the Duke of Alba, in the assault, and tells that the prior excommunicated the attackers.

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
| **ñ** | `ga~` | `ge~`\* |  | `go~` |  |
| **l** | `ya` | `ye` | `yi` | `yo` | `yu` |
| **d** | `ta` | `te` | `ti` | `to` | `tu` |
| **v, b** | `ca` | `ce` | `ci` | `co` | `cu` |
| **f** | `da` | `de` | `di` | `do` | `du` |

\* Does not occur in the texts we have read: supplied by the rule of the row (inferred).

**2. The letters.** From the first two letters, the five papers, page 496 and the thirteen letters we have copied 9,002 signs.

| Letter | What the sign looks like | Times |
|:---:|:---|:---:|
| **a** | the number 16 | 813 |
| **b, v** | the number 13 | 47 |
| **c, ç** | the number 20 | 427 |
| **d** | the number 7 | 30 |
| **e** | the number 19 | 773 |
| **f** | the number 14 | 4 |
| **g** | the number 12 | 111 |
| **h; also bu** | cu | 152 |
| **i** | the number 10 | 231 |
| **j** | the number 11 | 61 |
| **l** | an a with a loop | 396 |
| **m** | the number 9 | 1 |
| **n** | an a | 599 |
| **o** | an o crossed by a line | 482 |
| **p** | the number 6 | 37 |
| **q** | the number 2 | 47 |
| **r** | a figure 8 on its side, ∞ | 702 |
| **r** | a y with a thick tail | 27 |
| **s** | a cross | 411 |
| **t** | a small o | 37 |
| **u, v** | a low, flat u | 186 |
| **y** | the number 15 | 233 |
| **z** | the number 18 | 52 |

**3. The rest.**

| Sign | Stands for | Times |
|:---:|:---|:---:|
| `45`, `44` | que | 236 |
| `281` | V. E. (Your Excellency) | 57 |
| `278` | V. Em. (Your Eminence) | 23 |
| `910` | end of a sentence, like a full stop | 34 |
| `xe` | cancels the sign before it; at the end of a sentence it seems to be a full stop (inferred) | 23 |
| `291`, `296`, `299`, `310`, `316`, `328`, `355`, `361`, `391`, `396`, `441`, `610`, `616`, `621`, `691`, `810`, `861`, `881`, `890`, `891`, `916`, `96` | nothing | 42 |

![Three lines of cipher with the value below each sign](docs/img/linea.jpg)

*Folio 28r: “I have seen what Your Excellency tells me, and I have obeyed you by saying yesterday that I was going to Madrid”. In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; cropped, with the values added.*

**How certain it is.** The table was closed with one page and worked on the next. Three values were added later, with the papers in view: `9` (m), which occurs only 1 time, `278`, and the “bu” of `cu`. The thirteen letters added `44`, a second sign for “que”, and 10 numbers that mean nothing (inferred). No earlier value has changed.

<!-- /clave -->

### The key to the other cipher (f. 558r-v)

**What system it is.** Also a syllabary with letters, but with a different table, and mixed with words in clear. Three words have a sign of their own: Rey (King), Señor (lord) and Nuncio.

**What the key is.** We reconstructed it from f. 558r and its clear text. It goes by rows: the written syllable changes its consonant and keeps its vowel. One writes `tac`, `tec`, `tic` and reads “da”, “de”, “di”; one writes `ax`, `ex`, `ix` and reads “na”, “ne”, “ni”.

| | a | e | i | o | u |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **d** | `tac` | `tec` | `tic` | `toc` | `tuc` |
| **r** | `ga` | `ge`\* | `gi` | `go` | `gu`\* |
| **l** | `fa` | `fe` | `fi`\* | `fo` | `fu`\* |
| **t** | `cha` | `che` | `chi` | `cho` | `chu`\* |
| **s** | `ap`\* | `ep` | `ip` | `op`\* | `up` |
| **n** | `ax` | `ex` | `ix` | `ox`\* | `ux`\* |
| **m** | `28` | `29`, `39` | `30` | `31` | `32` |
| **v** | `xa` | `xe`\* | `xi` | `xo`\* | `xu`\* |

\* Not found in this letter: it is supplied by the rule of the row (inferred).

| Value | Sign |
|:---:|:---|
| **a** | an L with a stroke; a 24 with two strokes |
| **c** | `n` |
| **d** | `o` |
| **e** | `p`; `18` |
| **f** | `2` |
| **g** | `3` |
| **h** | a crossed stem |
| **i** | `13`; a large B |
| **j** | an s with a bar |
| **l** | `q` |
| **n** | `r`; `21` |
| **o** | an open 8; `22` |
| **p** | a reversed c |
| **r** | `9` |
| **s** | a d with a loop |
| **u** | `10` (looks like “lo”) |
| **v** | `m` |
| **que, qui** | two crossed stems |
| **Rey** | `mor` |
| **Señor** | `20` and a reversed c |
| **Nuncio** | `163` |

**An example.** `13 21 32 ix tac o` = i-n-mu-ni-da-d, “inmunidad” (immunity).

**How certain it is.** The table was closed with the recto and tested on the verso before opening its clear text: 72 of 76 signs right ([test 2](#all-the-tests-in-order)). Two signs remain unread. The number `28` stands for “ma”, but in “Medina” it is used for “me”; `2` stands for “f” in “frayles” and looks like an “e” in “el Rey”. We have not seen this cipher on any other leaf of the volume.

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as they were written.*

---

### A second key: the letter on f. 558 · 30 December 2026

**In one sentence:** the volume holds a letter in another cipher, and we now have its key, tested on a page set aside.

- **What it is about.** The conflict at the Escorial, in January 1677 (the date is inferred). The prior and the friars go to the nuncio over the “immunity of the Church”, and the cardinal's brother brushes it aside: “era miedo de los frayles” (it was the friars' fear).
- **How it was done.** The letter is in cipher on f. 558 and in clear, in the same hand, on ff. 556r-556v. The table comes from the recto alone.
- **The test.** The verso was read with that table, the reading was saved, and only then was its clear text opened: 72 of 76 signs agree (95%). With shuffled values, never more than 15%.
- **The rule of the rows works too.** Of the 11 signs that did not occur on the recto and were deduced from their row, 10 are right.

**What cannot be claimed.** That we have found a lost text: the letter is in clear in the same volume. Nor that our key is the first: Brice Dudout had sent in theirs a few hours earlier ([see above](#earlier-work)). The signs were copied by a single reader, who already had the table in mind when copying the verso. And there is no photo in this section because the leaves were looked at in the viewer, without downloading them.

---

### The thirteen letters, copied twice · 30 December 2026

**In one sentence:** we copied the signs of the thirteen letters again, without looking at the first copy, and that corrected several phrases that made no sense or said the opposite.

- **The two copies almost agree.** They give the same sign in 4,035 of 4,228 places (95.4%). The differences were settled by going back to the photo at higher magnification.
- **A whole line was missing.** On f. 656r the viewer's watermark lies over it. It now reads, of the Queen Mother: “en lo interior no sé qué se tendrá, pero en lo exterior no hay pobre más rendida” (what she has within I do not know, but outwardly there is no poor woman more worn out).
- **The Queen is going to Toledo.** The cardinal wants her to enter “con alguna decencia **en Toledo**” (Toledo, with some dignity); we used to read “en todo” (in everything).
- **A missing “no”.** The letter says “Aseguro a V. E. que **no** entiendo estas cosas” (I do not understand these things); we had put “que yo entiendo” (that I understand).
- **Others that change:** “las **palabritas** del señor D. Juan” (his fine little words), “podrá hallar **salida** a tanto como se le dice” (find a way out of all that he is told), “y **cierto** no sé qué lo pueda haber ocasionado” (truly I do not know what can have caused it).
- **A new sign:** `44`, which stands for “que”, like `45`. It occurs four times.
- **The count:** 1,379 of 1,554 words (88.7%) come whole from the signs. Before, it was 1,351 of 1,547 (87.3%). It rises little because most of the missing ones are cut by the fold.
- **“No” and “lo” can be told apart by shape.** The second copy, without knowing what the letter says, chooses the same letter as the first 270 times out of 294.

**What cannot be claimed.** That this is a person's second opinion: the new copies were made by automatic readers (separate Claude sessions), which did not see the key to this cipher or the reading. And where the two copies differed, the decision was taken by someone who already knew the key.

---

### The thirteen letters that had no copy · 29 December 2026

![Four lines of signs and, below each sign, what it stands for](docs/img/f660.jpg)

*The beginning of the letter from the Duke of Segorbe to the cardinal (f. 660r): «Lo que puedo responder a V. Em. en lo que toca a la jornada de Aragón es que, luego que oí hablar en ella, di cuenta a V. Em. en la…» (What I can answer Your Eminence about the journey to Aragon is that, as soon as I heard it spoken of, I told Your Eminence of it in the…). Photo: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; cropped, with the values added.*

**In one sentence:** we have looked at the whole volume, and the same key reads the thirteen cipher letters for which we found no clear copy.

- **What the volume holds.** We counted 135 pieces with cipher. Of these, 33 carry a solution of the period in the margin and 83 have a clear copy on another leaf. Six are in other ciphers. Thirteen are left with no copy.
- **Whose they are.** Eleven are from the cardinal to his brother Don Pedro. The other two passed between the cardinal and the Duke of Segorbe.
- **1675 and 1676.** The cardinal writes “how much it is to be feared that Valenzuela may return”. He is in favour of “marrying the King to the Bavarian lady”, and not to “someone he may loathe”.
- **March 1677.** Of the Queen Mother he says “it is a pity that she does not see the state she is in”. Of Don Juan de Austria, that he “uses me as a courier”. And he warns his brother: “there is no one to trust”.
- **Is it real Spanish?** The key was already closed. On a measure of likeness to *Don Quixote*, these letters score −2.16; *Don Quixote* itself, −2.08; and the best of 1,000 shuffled keys, −3.44.
- **F. 660r can now be read in full.** Cyphersolver had read almost all of it two days earlier, with our key. Their reading and ours agree.

**What cannot be claimed.** That every word is certain: the signs were copied by a single reader who already knew the key, the fold hides the ends of lines, and there is no copy of the period to compare with. Nor that nobody had read them before: we have found no earlier reading of twelve of them, but there are books still to check.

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
| 2 | Does the table from f. 558r, in the other cipher, read the back of the leaf? | **Yes.** 72 of 76 signs, 0.947 (0.80 was required); with shuffled values, 0.024 on average and 0.145 the best of 1,000 |

The comparison of the four papers with their copies had no sealed prediction: it is a check made afterwards.

## What next

1. Review of the reading by an expert in palaeography or in the period.
2. A person should copy the signs of the thirteen letters without seeing this reading. The second copy we have was made by automatic readers.
3. Look for these papers in studies of don Juan José de Austria and Valenzuela.
4. Go over paper 5 with the second copy of the signs made by Cyphersolver.
5. Read the five pieces in Medellín's cipher. Several carry glosses of the period.

## Limits

- The four papers and the two letters of 27 December have a single transcription, with no second reader.
- Three lines of f. 50v were copied after seeing the clear copy: a badly made crop had left them out. Two signs of the second paper were also corrected afterwards.
- The copies on ff. 32v, 48r and 49r were read in the viewer, without downloading the photos.
- **The thirteen letters:** they were copied in the viewer, without downloading the photos, and with the key already known. The second copy is blind, but it was made by automatic readers, and the differences were settled by someone who knew the key. The parts in clear are copied only in part. Word by word, 1,379 of 1,554 (88.7%) come whole from the signs.
- **The letter on f. 558:** a single reader, in the viewer, with no second copy. The fold cuts some line ends on the verso.
- The prediction was saved in the history before the result, but that history was made on the author's computer.

## Where to read the results

| File | Content |
|:---|:---|
| [`lectura_cartas_aragon_1675.en.md`](lectura_cartas_aragon_1675.en.md) | **Reading** in English, with doubts and notes |
| [`lectura_cartas_aragon_1675.md`](lectura_cartas_aragon_1675.md) | The same reading, in Spanish |
| [`lectura_trece_cartas_1675_1677.en.md`](lectura_trece_cartas_1675_1677.en.md) · [in Spanish](lectura_trece_cartas_1675_1677.md) | **Reading of the thirteen letters with no copy**, with what the key gives line by line |
| [`analisis/lectura_estricta_trece.md`](analisis/lectura_estricta_trece.md) | **Strict reading** of the same letters: the spelling of the cipher, with { } round every word that the signs do not give whole |
| [`informe_cartas_aragon_1675.md`](informe_cartas_aragon_1675.md) | Work log: tests and decisions (in Spanish) |
| [`resultados/edicion_v2.txt`](resultados/edicion_v2.txt) | What the key gives, line by line |
| `resultados/transcripcion_v1_papel1.txt` to `…papel4.txt` | The signs of the four papers |
| `resultados/copia_en_claro_papel1.txt` to `…papel4.txt` | The copies of the period |
| `resultados/transcripcion_v1_f72_74.txt`, `…_f660.txt`, `…_img496.txt` | The signs of the second round (papers 5 and 6, image 496) |
| `resultados/copia_en_claro_f75r.txt`, `resultados/margen_img496.txt` | Their clear texts of the period |
| `resultados/cotejo_f72_74.json`, `resultados/cotejo_img496.json` | The comparisons |
| `resultados/trece_cartas_transcripcion_v1.txt`, `…_decisiones.tsv`, `…_transcripcion_v2.txt` | The signs of the thirteen letters, the changes with their reasons (in Spanish), and the result |
| `resultados/cartas_1_4_copia2_lector3.txt`, `…carta11_copia2_lector2.txt`, `…carta12_copia2_lector2.txt`, `…cartas_7_13_copia2_lector4.txt` | The second copy of the signs, made blind |
| [`resultados/copias_trece_acuerdo.txt`](resultados/copias_trece_acuerdo.txt) | How far the copies agree, with every difference |
| `resultados/trece_cartas_literal.txt`, `…_control.txt` | What the key gives in them, and the comparison with shuffled keys |
| `resultados/lectura_estricta_recuento.txt`, `…_huecos.tsv` | How many words come whole from the signs, and what can be seen of the others |
| [`resultados/f558_transcripcion_v1.txt`](resultados/f558_transcripcion_v1.txt), `f558_claro_v1.txt`, `f558_lectura_v1.txt`, `f558_decisiones_v1.tsv` | The letter on f. 558: the signs, the clear text, what the table gives and the doubts |
| [`resultados/f558_prediccion_v1.md`](resultados/f558_prediccion_v1.md), `f558_reserva_v1.md`, `f558_comprobacion_v1.txt` | Test 2: what was expected, what was set aside and the count |
| [`analisis/tabla_f558_v1.py`](analisis/tabla_f558_v1.py) | The closed key to the other cipher |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | The page the key comes from, with its margin |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | What was expected of test 1, written beforehand |
| [`analisis/tabla_1675.py`](analisis/tabla_1675.py) | The closed key used in the test |
| [`analisis/tabla_1675_v2.py`](analisis/tabla_1675_v2.py), [`…_v3.py`](analisis/tabla_1675_v3.py), [`…_v4.py`](analisis/tabla_1675_v4.py) | What was added later |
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
python3 -I analisis/trece_cartas.py .
python3 -I analisis/control_trece_cartas.py . quijote.txt
python3 -I analisis/contar_lectura_estricta.py .
python3 -I analisis/leer_f558.py .
python3 -I analisis/comprobar_f558.py .
```

The first command compares hashes; the second repeats test 1; the third reads the four papers and compares them with their copies; the fourth checks the reading against the key, letter by letter. The next two compare the second round with its clear texts; the second of them takes, as an optional second argument, Cyphersolver's reading (the letter lines of its `targets/aragon1676/decryption.txt`). `leer_f558.py` reads the letter on f. 558 and `comprobar_f558.py` repeats test 2. The three before them put together the reading of the thirteen letters, repeat its control and count the words; `quijote.txt` is [*Don Quixote* from Project Gutenberg](https://www.gutenberg.org/ebooks/2000), as text. The transcription was made by a model looking at the images, so no script can repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, *Correspondencia de Pascual de Aragón, Cardenal arzobispo de Toledo con su hermano don Pedro de Aragón*, Mss/2043 ([record](https://bnedigital.bne.es/bd/es/card?id=c2534ea7-8a02-47d4-bfb1-7e12fcc71fae)), CC BY 4.0.
- First modern work we know of on this cipher: Brice Dudout, on [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/aragon1676), CC BY 4.0. Theirs, too, are the first key we know of to the second cipher ([f. 558](https://github.com/dbourdeau/cyphersolver/pull/5356)) and the key to Medellín's cipher ([ff. 33-41](https://github.com/dbourdeau/cyphersolver/pull/5359)).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
