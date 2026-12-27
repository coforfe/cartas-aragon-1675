# La cifra del cardenal de Aragón, hacia 1675: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1675).

> **Estado: la clave está reconstruida y comprobada, y los cuatro papeles se leen enteros; una quinta carta también, y una sexta en parte.** No eran textos perdidos: el mismo tomo guarda una copia en claro de cada uno, hecha en la época. Los leímos antes de verla, y coincide. Falta que lo revise una persona experta. [Aquí está la lectura](lectura_cartas_aragon_1675.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-los-papeles-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 27 de diciembre de 2026.*

La Biblioteca Nacional de España guarda un tomo de cartas de Pascual de Aragón, cardenal y arzobispo de Toledo, de 1675 a 1677 (Mss/2043). Muchas están en cifra. Este estudio reconstruye la clave y lee con ella cuatro papeles que se cruzaron el cardenal y el conde de Medellín.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVII.

![Arriba, una hoja escrita con números y signos; debajo, la misma carta en castellano corriente](docs/img/cifra_y_copia.jpg)

*Arriba, el primer papel en cifra (f. 28r). Debajo, su copia de la época (f. 29r). Los recuadros marcan el mismo principio: «He visto lo que V. E. me dice, y yo he…». Fotos: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; recortadas y con las marcas añadidas.*

### Lo que sabemos

- **De qué tratan.** De la corte del joven Carlos II. El cardenal prepara su llegada a Madrid; Medellín le cuenta que el Rey está firme, y que hay que contentar al maestro y al confesor. En los otros dos papeles ya triunfa Valenzuela, y a los obispos les piden dinero.
- **El sistema.** Un signo por cada letra o por cada sílaba, con las palabras seguidas.
- **La clave funciona en texto que no se usó para hacerla.** En una página apartada acertó el 98,9 % de las letras (prueba 1).
- **Los cuatro papeles coinciden con sus copias:** entre 0,97 y 0,99 sobre 1. Con la copia de otro papel, nunca más de 0,27.
- **Una quinta carta (ff. 72r-73v) coincide con su copia en el 93,7 % de las letras**, leída con la clave sin cambiarla (27 de diciembre).
- **La cifra corrige a la copia en algunos sitios.** Donde la copia dice «los demas no haura dos», la cifra dice «los demás nonbrados». [Lista completa](lectura_cartas_aragon_1675.md#lo-que-la-cifra-dice-y-la-copia-no).

### Lo que no sabemos

- **Qué es el «ferrión»** del que habla el tercer papel.
- **Las fechas exactas.** Los papeles no las llevan; los dos primeros parecen de finales de octubre de 1675 (inferido).
- **Qué parte del tomo sigue sin copia en claro.** No lo hemos recorrido entero.

### Trabajo anterior

Brice Dudout estudió antes esta cifra. En noviembre de 2026 publicó en Cyphersolver una clave parcial y la lectura en parte de otra página del tomo ([sus notas](https://github.com/dbourdeau/cyphersolver/tree/main/targets/aragon1676)). Antes de hacer nuestra clave habíamos visto en esas notas unos 45 valores sueltos. La nuestra se sacó de otra carta, signo a signo, y no abrimos la suya hasta tenerla cerrada; pero no es del todo independiente. No hemos encontrado ninguna lectura moderna publicada de estos cuatro papeles, sin agotar la búsqueda.

Es un proyecto hermano de las cartas de Londres de [1687](https://github.com/coforfe/carta-londres-1687) y [1624](https://github.com/coforfe/carta-londres-1624), de las de 1575 de [París](https://github.com/coforfe/carta-paris-1575) y del [duque de Gandía](https://github.com/coforfe/carta-gandia-1575), de la de [Roma de 1573](https://github.com/coforfe/carta-roma-1573), de las [cartas de Carlos V de 1530](https://github.com/coforfe/cartas-carlosv-1530) y de la de [Laxenburg de 1632](https://github.com/coforfe/carta-laxenburg-1632).

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** Carlos II cumplía catorce años el 6 de noviembre de 1675, y con eso acababa la regencia de su madre, Mariana de Austria. Muchos nobles querían apartar al favorito de la reina, Fernando de Valenzuela, y traer a don Juan José de Austria, hermanastro del rey. Don Juan llegó a palacio ese mismo día y tuvo que marcharse.

**Qué preocupaba.** La voluntad del rey: «de su constancia pende el todo». Había que ganarse a su maestro y a su confesor, y moverse sin que nadie se enterase. En los papeles posteriores ya triunfa Valenzuela, a los obispos les piden dinero y el cardenal confiesa que todo es «cosa vergonzosa».

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Pascual_de_Arag%C3%B3n_y_C%C3%B3rdoba.jpg"><img src="docs/img/retratos/1675_pascual_de_aragon.jpg" width="110" alt="Retrato de Pascual de Aragón"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Pascual_de_Arag%C3%B3n">Pascual de Aragón</a></b><br>escribe y recibe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Rey_Carlos_II.jpg"><img src="docs/img/retratos/1675_carlos_ii.jpg" width="110" alt="Retrato de Carlos II"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Carlos_II_de_Espa%C3%B1a">Carlos II</a></b><br>el rey de catorce años; aquí, mayor</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Juanjosedeaustria.jpg"><img src="docs/img/retratos/1675_juan_jose_de_austria.jpg" width="110" alt="Retrato de Juan José de Austria"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Juan_Jos%C3%A9_de_Austria">Juan José de Austria</a></b><br>hermanastro del rey</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Fernando_de_Valenzuela_Claudio_Coello.jpg"><img src="docs/img/retratos/1675_valenzuela.jpg" width="110" alt="Retrato de Fernando de Valenzuela"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Fernando_de_Valenzuela">Fernando de Valenzuela</a></b><br>favorito de la reina</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Francisco_Ramos_del_Manzano-Matriti_1680.jpg"><img src="docs/img/retratos/1675_ramos_del_manzano.jpg" width="110" alt="Retrato de Ramos del Manzano"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Francisco_Ramos_del_Manzano">Ramos del Manzano</a></b><br>maestro del rey</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Claudio_Coello_-_Juan_Francisco_de_la_Cerda,_VIII_Duke_of_Medinaceli_-_Google_Art_Project.jpg"><img src="docs/img/retratos/1675_medinaceli.jpg" width="110" alt="Retrato de El duque de Medinaceli"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Juan_Francisco_de_la_Cerda">El duque de Medinaceli</a></b><br>mencionado</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Arolsen_Klebeband_02_385_-_Gaspar_T%C3%A9llez-Gir%C3%B3n_y_Sandoval.jpg"><img src="docs/img/retratos/1675_osuna.jpg" width="110" alt="Retrato de El duque de Osuna"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Gaspar_T%C3%A9llez-Gir%C3%B3n_y_Sandoval">El duque de Osuna</a></b><br>mencionado</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:FranciscoFernandezdelaCueva.jpg"><img src="docs/img/retratos/1675_alburquerque.jpg" width="110" alt="Retrato de El duque de Alburquerque"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Francisco_Fern%C3%A1ndez_de_la_Cueva_y_Enr%C3%ADquez_de_Cabrera">El duque de Alburquerque</a></b><br>mencionado</sub></td>
</tr>
</table>

- *Escriben y reciben:* **[Pascual de Aragón](https://es.wikipedia.org/wiki/Pascual_de_Arag%C3%B3n)**, cardenal y arzobispo de Toledo, y el **[conde de Medellín](https://es.wikipedia.org/wiki/Pedro_Portocarrero_y_Arag%C3%B3n)**, que atiende al rey en palacio.
- *Se menciona a:* **[Carlos II](https://es.wikipedia.org/wiki/Carlos_II_de_Espa%C3%B1a)**; **[don Juan José de Austria](https://es.wikipedia.org/wiki/Juan_Jos%C3%A9_de_Austria)**, distinto del don Juan de Austria de Lepanto; **[Fernando de Valenzuela](https://es.wikipedia.org/wiki/Fernando_de_Valenzuela)**; el maestro del rey, **[Francisco Ramos del Manzano](https://es.wikipedia.org/wiki/Francisco_Ramos_del_Manzano)**; el confesor; «don **[Pedro Fernández](https://es.wikipedia.org/wiki/Pedro_Fern%C3%A1ndez_del_Campo_y_Angulo)**», quizá el secretario Fernández del Campo; y los duques de **[Medinaceli](https://es.wikipedia.org/wiki/Juan_Francisco_de_la_Cerda)**, **[Osuna](https://es.wikipedia.org/wiki/Gaspar_T%C3%A9llez-Gir%C3%B3n_y_Sandoval)** y **[Alburquerque](https://es.wikipedia.org/wiki/Francisco_Fern%C3%A1ndez_de_la_Cueva_y_Enr%C3%ADquez_de_Cabrera)**.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Pascual de Aragón:** anónimo, siglo XVIII. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pascual_de_Arag%C3%B3n_y_C%C3%B3rdoba.jpg)
- **Carlos II:** Juan Carreño de Miranda, siglo XVII. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rey_Carlos_II.jpg)
- **Juan José de Austria:** Juan Carreño de Miranda, hacia 1678. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Juanjosedeaustria.jpg)
- **Fernando de Valenzuela:** Claudio Coello, hacia 1660. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fernando_de_Valenzuela_Claudio_Coello.jpg)
- **Ramos del Manzano:** grabado anónimo, 1680; Biblioteca Nacional de España. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Francisco_Ramos_del_Manzano-Matriti_1680.jpg)
- **El duque de Medinaceli:** Claudio Coello, hacia 1670. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Claudio_Coello_-_Juan_Francisco_de_la_Cerda,_VIII_Duke_of_Medinaceli_-_Google_Art_Project.jpg)
- **El duque de Osuna:** grabado de Johann Jakob Schollenberger, 1674. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Arolsen_Klebeband_02_385_-_Gaspar_T%C3%A9llez-Gir%C3%B3n_y_Sandoval.jpg)
- **El duque de Alburquerque:** anónimo, hacia 1653-1660. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:FranciscoFernandezdelaCueva.jpg)

</details>

<!-- /contexto -->

## Qué dicen los papeles, en español y en inglés

La puntuación, las mayúsculas y la separación de palabras son nuestras. «[ ]» es lo que tapa el pliegue o falta en el papel, completado con la copia en claro. Lectura de un modelo de Claude, sin revisión experta.

<!-- texto -->
| Español | Inglés |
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

Con las dudas, las diferencias con la copia y quién es quién: [lectura en español](lectura_cartas_aragon_1675.md) · [en inglés](lectura_cartas_aragon_1675.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Un **silabario con letras**. Cada signo vale por una letra o por una sílaba de consonante y vocal. No hay lista de palabras: solo tienen signo propio «que» y los tratamientos «V. E.» y «V. Em.». Las palabras van seguidas, sin separar. Algunos números de tres cifras no valen nada.

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. La hemos **reconstruido** con una carta del mismo tomo que lleva la solución de la época al margen (ff. 135v-136r). No la hemos encontrado escrita.

![Cartilla con una foto de cada signo y, debajo en rojo, lo que vale](docs/img/cartilla.jpg)

*Un ejemplo de los signos más usados. Fotos: Biblioteca Nacional de España, Mss/2043, ff. 28r y 50r, CC BY 4.0; recortadas y ampliadas.*

**1. Las sílabas.** La tabla va por filas, con las vocales en orden. Los números siguen la cuenta; las sílabas escritas cambian de consonante: se escribe «ta» y se lee «da».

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

\* No sale en los textos leídos: la pone la regla de la fila (inferido).

**2. Las letras.** Entre las dos cartas, los seis papeles y la página 496 hemos copiado 5.012 signos.

| Letra | Cómo es el signo | Veces |
|:---:|:---|:---:|
| **a** | el número 16 | 452 |
| **b, v** | el número 13 | 25 |
| **c, ç** | el número 20 | 217 |
| **d** | el número 7 | 20 |
| **e** | el número 19 | 405 |
| **f** | el número 14 | 2 |
| **g** | el número 12 | 61 |
| **h; también bu** | cu | 81 |
| **i** | el número 10 | 144 |
| **j** | el número 11 | 29 |
| **l** | una a con lazo | 277 |
| **m** | el número 9 | 1 |
| **n** | una a | 325 |
| **o** | una o cruzada por una raya | 292 |
| **p** | el número 6 | 21 |
| **q** | el número 2 | 16 |
| **r** | un ocho tumbado, ∞ | 373 |
| **r** | una y con la cola gruesa | 19 |
| **s** | una cruz | 248 |
| **t** | una o pequeña | 25 |
| **u, v** | una u baja y tendida | 102 |
| **y** | el número 15 | 128 |
| **z** | el número 18 | 29 |

**3. Los demás.**

| Signo | Vale | Veces |
|:---:|:---|:---:|
| `45` | que | 126 |
| `281` | V. E. (vuestra excelencia) | 17 |
| `278` | V. Em. (vuestra eminencia) | 23 |
| `910` | fin de frase, como un punto | 31 |
| `310`, `316`, `328`, `355`, `391`, `610`, `691`, `810`, `861`, `881`, `890`, `891` | nada | 23 |

![Tres renglones en cifra y, debajo de cada signo, su valor](docs/img/linea.jpg)

*Folio 28r: «He visto lo que V. E. me dice, y yo he ovedecido a V. E. con haver dicho ayer como iva a Madrid». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; recortada y con los valores añadidos.*

**Cuánta seguridad hay.** La tabla se cerró con una página y acertó en la siguiente. Después se añadieron tres valores, ya con los papeles delante: `9` (m), que sale una sola vez, `278` y el «bu» de `cu`.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### Dos cartas más y la página 496 · 27 de diciembre de 2026

![Arriba, tres renglones de signos; debajo, la misma carta en castellano corriente](docs/img/f72_y_copia.jpg)

*Arriba, el principio de la carta en cifra del conde de Medellín (f. 72r). Debajo, su copia de la época (f. 75r): «Justamente se lastima V. Em. del estado de las cosas…». Fotos: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; recortadas y con los rótulos añadidos.*

**En una frase:** la misma clave, sin tocarla, lee otra carta entera y la mitad de una tercera, y mejora la lectura que había de la página 496.

- **Papel 5 (ff. 72r-73v), del conde de Medellín al cardenal.** Copiamos los signos antes de ver su copia en claro (f. 75r). **Coincide el 93,7 % de las letras**; con las copias de otros papeles, entre 0,21 y 0,30. Habla de la carta de don Juan a Zaragoza, de los papeles del duque de Medinaceli y de su «retiro de palacio».
- **La cifra dice algo que la copia calla:** el papel de don Juan iba «sin sobrescrito ni nema»; la copia solo dice «sin sobreescripto».
- **Papel 6 (f. 660r), del «duque de Sogor[be]» al cardenal: se lee en parte.** No tiene copia. Le piden que venga a Madrid «siquiera por tres o cuatro días». Lo que parecía cifra en los ff. 659r y 660v es tinta del 660r vista al trasluz.
- **La página 496 (ff. 492v-493r).** Frente a la lectura de la época que lleva al lado, la nuestra coincide en el f. 493r el 90 % y la que había en Cyphersolver, el 77 %. No fue una prueba ciega, porque la columna en claro se veía mientras copiábamos.

**Lo que no se puede afirmar.** Quién es el duque, ni el texto de los renglones 8 a 11 del f. 660r.

---

### Prueba 1 y lectura de los cuatro papeles · 26 de diciembre de 2026

![Tres renglones en cifra con su valor debajo](docs/img/linea.jpg)

*El principio del primer papel (f. 28r). Foto: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; recortada y con los valores añadidos.*

**En una frase:** la clave sale de una carta con solución al margen, funciona en otra página y lee cuatro papeles que resultaron tener también su copia.

- **La clave se sacó de una página** (ff. 135v-136r) y se cerró antes de copiar la siguiente.
- **Funciona en ella:** solo 3 signos sin valor de 248, y 0,989 de coincidencia con la solución del margen. De 1.000 tablas al azar, la mejor llega a 0,329.
- **Creíamos que los cuatro papeles no tenían solución.** Los copiamos y leímos; después, en el visor de la Biblioteca, aparecieron sus copias unas hojas más allá.
- **Eso sirve de segunda prueba:** la lectura y la copia dicen lo mismo, y donde no, se puede discutir cuál acierta.

**Lo que no se puede afirmar.** Que estos papeles fueran desconocidos, ni que seamos los primeros en leer esta cifra.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Lee la clave cerrada una página apartada (ff. 136v-137r)? | **Sí.** Con valor, 98,8 % de los signos (se pedía 95 %); coincidencia con la solución del margen, 0,989 (se pedía 0,90; la mejor de 1.000 tablas al azar, 0,329) |

La comparación de los cuatro papeles con sus copias no llevaba predicción sellada: es una comprobación hecha después.

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Recorrer el tomo y anotar qué cartas en cifra no tienen copia en claro: con esta clave se podrían leer.
3. Buscar estos papeles en los estudios sobre don Juan José de Austria y Valenzuela.
4. Buscar una copia en claro del f. 660r y mirar el f. 75v, donde sigue la copia del papel 5.

## Límites

- Una sola transcripción, sin segundo lector.
- Tres renglones del f. 50v se copiaron después de ver la copia en claro: faltaban por un recorte mal hecho. También se corrigieron después dos signos del segundo papel.
- Las copias de los ff. 32v, 48r y 49r se leyeron en el visor, sin descargar las fotos.
- La predicción se guardó en el historial antes que el resultado, pero ese historial se hizo en el ordenador del autor.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_cartas_aragon_1675.md`](lectura_cartas_aragon_1675.md) | **Lectura** seguida, con dudas y notas |
| [`lectura_cartas_aragon_1675.en.md`](lectura_cartas_aragon_1675.en.md) | La misma lectura, en inglés |
| [`informe_cartas_aragon_1675.md`](informe_cartas_aragon_1675.md) | Registro de trabajo: pruebas y decisiones |
| [`resultados/edicion_v2.txt`](resultados/edicion_v2.txt) | Lo que da la clave, línea a línea |
| `resultados/transcripcion_v1_papel1.txt` a `…papel4.txt` | Los signos de los cuatro papeles |
| `resultados/copia_en_claro_papel1.txt` a `…papel4.txt` | Las copias de la época |
| `resultados/transcripcion_v1_f72_74.txt`, `…_f660.txt`, `…_img496.txt` | Los signos de la segunda tanda (papeles 5 y 6, imagen 496) |
| `resultados/copia_en_claro_f75r.txt`, `resultados/margen_img496.txt` | Sus textos en claro de la época |
| `resultados/cotejo_f72_74.json`, `resultados/cotejo_img496.json` | Las comparaciones |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | La página de la que sale la clave, con su margen |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | Lo que se esperaba de la prueba 1, escrito antes |
| [`analisis/tabla_1675.py`](analisis/tabla_1675.py) | La clave cerrada con que se hizo la prueba |
| [`analisis/tabla_1675_v2.py`](analisis/tabla_1675_v2.py) | Lo añadido después |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11; para las figuras, también Pillow. Las fotos no se incluyen: se descargan siguiendo [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py .
python3 -I analisis/edicion.py .
python3 -I analisis/generar_textos.py .
python3 -I analisis/cotejar_f72_74.py .
python3 -I analisis/cotejar_img496.py .
```

La primera orden compara huellas; la segunda repite la prueba 1; la tercera lee los cuatro papeles y los compara con sus copias; la cuarta coteja la lectura con la clave, letra a letra. Las dos últimas comparan la segunda tanda con sus textos en claro; a la última se le puede dar como segundo argumento la lectura de Cyphersolver (las líneas de letras de su `targets/aragon1676/decryption.txt`). La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Correspondencia de Pascual de Aragón, Cardenal arzobispo de Toledo con su hermano don Pedro de Aragón*, Mss/2043 ([ficha](https://bnedigital.bne.es/bd/es/card?id=c2534ea7-8a02-47d4-bfb1-7e12fcc71fae)), CC BY 4.0.
- Primer trabajo moderno que conocemos sobre esta cifra: Brice Dudout, en [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/aragon1676), CC BY 4.0.

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
