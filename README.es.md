# La cifra del cardenal de Aragón, hacia 1675: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1675).

> **Estado: la clave está reconstruida y comprobada, y se leen los cuatro papeles del principio, otra carta y trece más que no tienen copia en claro. Una carta en otra cifra tiene ya también su clave.** Los primeros no eran textos perdidos: el mismo tomo guarda una copia en claro de cada uno, hecha en la época. Los leímos antes de verla, y coincide. Falta que lo revise una persona experta. [Aquí está la lectura](lectura_cartas_aragon_1675.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-los-papeles-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 30 de diciembre de 2026.*

La Biblioteca Nacional de España guarda un tomo de cartas de Pascual de Aragón, cardenal y arzobispo de Toledo, de 1675 a 1677 (Mss/2043). Muchas están en cifra. Este estudio reconstruye la clave y lee con ella cuatro papeles que se cruzaron el cardenal y el conde de Medellín. Después hemos recorrido el tomo entero y leído las **trece cartas en cifra a las que no hemos encontrado copia en claro**.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVII.

![Arriba, una hoja escrita con números y signos; debajo, la misma carta en castellano corriente](docs/img/cifra_y_copia.jpg)

*Arriba, el primer papel en cifra (f. 28r). Debajo, su copia de la época (f. 29r). Los recuadros marcan el mismo principio: «He visto lo que V. E. me dice, y yo he…». Fotos: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; recortadas y con las marcas añadidas.*

### Lo que sabemos

- **De qué tratan.** De la corte del joven Carlos II. El cardenal prepara su llegada a Madrid; Medellín le cuenta que el Rey está firme, y que hay que contentar al maestro y al confesor. En los otros dos papeles ya triunfa Valenzuela, y a los obispos les piden dinero.
- **El sistema.** Un signo por cada letra o por cada sílaba, con las palabras seguidas.
- **La clave funciona en texto que no se usó para hacerla.** En una página apartada acertó el 98,9 % de las letras (prueba 1).
- **Los cuatro papeles coinciden con sus copias:** entre 0,97 y 0,99 sobre 1. Con la copia de otro papel, nunca más de 0,27.
- **Una quinta carta (ff. 72r-73v) coincide con su copia en el 93,7 % de las letras**, leída con la clave sin cambiarla (27 de diciembre).
- **Las trece cartas sin copia (diciembre de 1675 a marzo de 1677) también se leen con esa clave.** En ellas el cardenal teme que vuelva Valenzuela, comenta con quién casar al Rey y, ya con don Juan José de Austria en el poder, cuenta cómo tratan a la reina madre y se queja de que lo usan «como correo». [Lectura completa](lectura_trece_cartas_1675_1677.md), en borrador. Los signos están copiados dos veces.
- **Hay una segunda cifra, y también tiene clave.** Es la de una carta de enero de 1677 (f. 558r-v). La tabla se sacó de una cara y acertó 72 de 76 signos en la otra (prueba 2). Brice Dudout había enviado antes la suya, hecha por separado ([véase](#trabajo-anterior)).
- **La cifra corrige a la copia en algunos sitios.** Donde la copia dice «los demas no haura dos», la cifra dice «los demás nonbrados». [Lista completa](lectura_cartas_aragon_1675.md#lo-que-la-cifra-dice-y-la-copia-no).

### Lo que no sabemos

- **Qué es el «ferrión»** del que habla el tercer papel.
- **Las fechas exactas de los primeros papeles.** No las llevan; los dos primeros parecen de finales de octubre de 1675 (inferido).
- **Quién es el «duque de Segorbe»** de dos de las trece cartas. D. Pedro Antonio, el hermano del cardenal, reclamaba ese título; no hemos comprobado si es él (NO VERIFICADO).
- **Qué dicen los renglones que tapa el pliegue** en las trece cartas. Lo completado por el sentido va entre corchetes.
- **Qué dicen del todo las piezas en la cifra del conde de Medellín.** De los ff. 33r, 37r-38v, 40r y 41r ha enviado una clave Brice Dudout ([propuesta 5359](https://github.com/dbourdeau/cyphersolver/pull/5359)), sin revisar todavía. Los ff. 34r y 250r van en la misma cifra y llevan su texto en claro al pie (visto en el visor).

### Trabajo anterior

Brice Dudout estudió antes esta cifra. En noviembre de 2026 publicó en Cyphersolver una clave parcial y la lectura en parte de otra página del tomo ([sus notas](https://github.com/dbourdeau/cyphersolver/tree/main/targets/aragon1676)). Antes de hacer nuestra clave habíamos visto en esas notas unos 45 valores sueltos. La nuestra se sacó de otra carta, signo a signo, y no abrimos la suya hasta tenerla cerrada; pero no es del todo independiente. No hemos encontrado ninguna lectura moderna publicada de estos cuatro papeles, sin agotar la búsqueda.

De las trece cartas sin copia, una tenía ya una lectura casi completa: la del f. 660r, que Cyphersolver publicó el 27 de diciembre de 2026 con nuestra clave ([lectura 3](https://github.com/dbourdeau/cyphersolver/blob/main/targets/aragon1676/medellin_reading_3.md)). De las otras doce no hemos encontrado ninguna. No hemos podido consultar la biografía del cardenal escrita por Estenaga ni los libros de Maura sobre el reinado.

**La clave de la segunda cifra (f. 558) no es la primera.** Brice Dudout envió la suya a Cyphersolver el 30 de diciembre de 2026 a las 04:55 UTC ([propuesta 5356](https://github.com/dbourdeau/cyphersolver/pull/5356)); la nuestra se envió a las 09:34 ([aviso 5412](https://github.com/dbourdeau/cyphersolver/issues/5412)). Las dos se hicieron por separado: no habíamos visto la suya, y lo supimos después de publicar. Coinciden en casi todos los valores.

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

- *Escriben y reciben:* **[Pascual de Aragón](https://es.wikipedia.org/wiki/Pascual_de_Arag%C3%B3n)**, cardenal y arzobispo de Toledo; el **[conde de Medellín](https://es.wikipedia.org/wiki/Pedro_Portocarrero_y_Arag%C3%B3n)**, que atiende al rey en palacio; **[D. Pedro Antonio de Aragón](https://es.wikipedia.org/wiki/Pedro_Antonio_de_Arag%C3%B3n)**, hermano del cardenal; y el «duque de Segorbe», que no hemos identificado: D. Pedro reclamaba ese título, pero no hemos comprobado si es él.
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

### Las trece cartas sin copia en claro

Es un borrador, con los signos copiados dos veces. «[ ]» es lo que tapa el pliegue, completado aquí por el sentido, porque no hay copia. «(?)» marca lo inseguro. En cursiva, lo que en la carta va en claro, a veces resumido. La ortografía es moderna.

<!-- trece -->
| N.º | Folios | Lugar y fecha | De quién a quién | De qué habla |
|:---:|:---:|:---:|:---|:---|
| 1 | 79r-81r | Toledo, 28 de diciembre de 1675 | El cardenal a D. Pedro | Valenzuela, Monterrey y «la esclavitud» del Rey |
| 2 | 169r-170v | Ventosilla, 1 de febrero de 1676 | El cardenal a D. Pedro | El temor a que vuelva Valenzuela; el Consejo de Guerra |
| 3 | 171r-172r | Ventosilla, 5 (?) de febrero de 1676 | El cardenal a D. Pedro | Con quién casar al Rey |
| 4 | 179r-180r | Toledo, 10 de febrero de 1676 | El cardenal a D. Pedro | El obispo de Gerona; Osuna quiere ser mayordomo mayor |
| 5 | 182r-183r | Toledo, 16 de febrero de 1676 | El cardenal a D. Pedro | Medinaceli, Valenzuela y un papel de D. Juan |
| 6 | 185r-186r | La Puente, 22 de marzo de 1676 | El cardenal a D. Pedro | La artillería, Italia y Alburquerque |
| 7 | 587r-587v | Aranjuez, marzo de 1677 | El cardenal a D. Pedro | La Reina madre no quiere ver cómo está |
| 8 | 588r-589r | Aranjuez, 5 (?) de marzo de 1677 | El cardenal a D. Pedro | La Reina madre no quiere salir de Aranjuez |
| 9 | 614r-615r | Aranjuez, 22 (?) de marzo de 1677 | El cardenal a D. Pedro | D. Juan y la jornada de Aragón |
| 10 | 656r-657r | Villasequilla, 25 de marzo de 1677 | El cardenal a D. Pedro | El trato a la Reina madre y al propio cardenal |
| 11 | 675r-675v | Toledo, 27 (?) de marzo de 1677 | El cardenal a D. Pedro | «Traerme como correo»: el cardenal no quiere ir a Aragón |
| 12 | 658r | Sin fecha; marzo de 1677 | El cardenal al duque de Segorbe | Todo el mundo habla ya del viaje |
| 13 | 660r | Sin fecha; marzo de 1677 | El duque de Segorbe al cardenal | El duque cuenta lo que sabe del viaje a Aragón |

<details>
<summary><b>Las trece cartas enteras, en español y en inglés</b></summary>

| Español | Inglés |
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

Con lo que da la clave renglón a renglón: [lectura en español](lectura_trece_cartas_1675_1677.md) · [en inglés](lectura_trece_cartas_1675_1677.en.md).

<!-- clave -->
### La carta en otra cifra (f. 558r-v), enero de 1677

Es de un hermano del cardenal, quizá D. Pedro Antonio (inferido), y habla del prior de El Escorial, que se queja al nuncio por la inmunidad de la Iglesia. Debe de ser el conflicto por Valenzuela, que se había refugiado en el monasterio (inferido). En **negrita**, lo que va en cifra; entre corchetes, lo que falta o tapa el pliegue.

| Español | Inglés |
|:---|:---|
| [Mi Señor y mi Hermano:] **El Rey** respondió que daría **providencia** a lo que representavan. **El Prior del Escurial**, que estava aguardando a**l Señor don Juan** para tomar resolución en todo, acudieron al **Nuncio**; y [h]a estado con**migo**, porque le decían que avían muchas cosas contra la **inmunidad eclesiástica**. | [My Lord and my Brother:] **The King** answered that he would **see to** what they put to him. **The Prior of the Escorial**, who was waiting for **the lord don Juan** before deciding anything, and the others, went to the **Nuncio**; and he has been with **me**, because they were telling him that many things had been done against the **immunity of the Church**. |
| Y me dio el **memorial** que le [presenta]**ron**. Díxele era **miedo de los frayles**, que no avía tal. Llevé el **memorial al Duque de Medina** para que le **leyese al Rey**, y que yo escrivía a **Medina Sidonia** (como lo e echo, y el **Duque de Alva a su hijo**) esté con cuydado, | And he gave me the **petition** they had handed him. I told him it was **the friars' fear**, that there was no such thing. I took the **petition to the Duke of Medina** so that he would **read it to the King**, and said that I was writing to **Medina Sidonia** (as I have done, and the **Duke of Alba to his son**) to take care, |
| y que en ningún caso **su ecelencia ni el** [Señor] **don Antonio de To**[le]**do** diesen ocasión al **Nuncio** tocante a **la inmunidad**. **El Nuncio** [me dijo] terná quieto su ánimo estando V. [Em.] aquí; que le asegure podrá tenerle [quieto]. | and that in no case should **His Excellency or** [the lord] **don Antonio de Toledo** give the **Nuncio** any occasion as to **the immunity**. **The Nuncio** [told me] he will keep his mind at rest if Your [Eminence] is here; that I may assure you he can keep it [at rest]. |
| Dí[xe] a **Medina** juzgava se devía **mantener el Rey** para con **la Reyna** en lo que avrá respon[di]do, diciéndole que ya savrá lo **inquieto** que estava todo esto, y **la uni**[ón] que tenían con el **Señor don Juan**, [y] que era fuerza **aguardar a que viniese**, para que con su [cons…] **se quieta**[se]… | I told **Medina** that I thought **the King should hold firm** with **the Queen** in what he will have answered, telling her that she must know by now how **unquiet** all this was, and **the union** they had with **the lord don Juan**, [and] that they had to **wait until he came**, so that with his [couns…] things **would grow quiet**… |

El resto de la carta solo está en claro (ff. 556v-557v). Dice que el Rey anda «dando bueltas» por las galerías del Retiro y que hace falta que llegue don Juan. No lleva fecha. Don Juan entró en Madrid el 23 de enero de 1677 ([Wikipedia](https://es.wikipedia.org/wiki/Fernando_de_Valenzuela); [Baret](https://fr.wikisource.org/wiki/Le_Favori_d%E2%80%99une_reine_-_Don_Ferdinand_de_Valenzuela) dice el 25), así que se escribió antes (inferido). Baret nombra a Medina Sidonia y a Antonio de Toledo, hijo del duque de Alba, en el asalto, y cuenta que el prior excomulgó a los asaltantes.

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
| **ñ** | `ga~` | `ge~`\* |  | `go~` |  |
| **l** | `ya` | `ye` | `yi` | `yo` | `yu` |
| **d** | `ta` | `te` | `ti` | `to` | `tu` |
| **v, b** | `ca` | `ce` | `ci` | `co` | `cu` |
| **f** | `da` | `de` | `di` | `do` | `du` |

\* No sale en los textos leídos: la pone la regla de la fila (inferido).

**2. Las letras.** Entre las dos cartas primeras, los cinco papeles, la página 496 y las trece cartas hemos copiado 9.002 signos.

| Letra | Cómo es el signo | Veces |
|:---:|:---|:---:|
| **a** | el número 16 | 813 |
| **b, v** | el número 13 | 47 |
| **c, ç** | el número 20 | 427 |
| **d** | el número 7 | 30 |
| **e** | el número 19 | 773 |
| **f** | el número 14 | 4 |
| **g** | el número 12 | 111 |
| **h; también bu** | cu | 152 |
| **i** | el número 10 | 231 |
| **j** | el número 11 | 61 |
| **l** | una a con lazo | 396 |
| **m** | el número 9 | 1 |
| **n** | una a | 599 |
| **o** | una o cruzada por una raya | 482 |
| **p** | el número 6 | 37 |
| **q** | el número 2 | 47 |
| **r** | un ocho tumbado, ∞ | 702 |
| **r** | una y con la cola gruesa | 27 |
| **s** | una cruz | 411 |
| **t** | una o pequeña | 37 |
| **u, v** | una u baja y tendida | 186 |
| **y** | el número 15 | 233 |
| **z** | el número 18 | 52 |

**3. Los demás.**

| Signo | Vale | Veces |
|:---:|:---|:---:|
| `45`, `44` | que | 236 |
| `281` | V. E. (vuestra excelencia) | 57 |
| `278` | V. Em. (vuestra eminencia) | 23 |
| `910` | fin de frase, como un punto | 34 |
| `xe` | anula el signo anterior; al final de una frase parece un punto (inferido) | 23 |
| `291`, `296`, `299`, `310`, `316`, `328`, `355`, `361`, `391`, `396`, `441`, `610`, `616`, `621`, `691`, `810`, `861`, `881`, `890`, `891`, `916`, `96` | nada | 42 |

![Tres renglones en cifra y, debajo de cada signo, su valor](docs/img/linea.jpg)

*Folio 28r: «He visto lo que V. E. me dice, y yo he ovedecido a V. E. con haver dicho ayer como iva a Madrid». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; recortada y con los valores añadidos.*

**Cuánta seguridad hay.** La tabla se cerró con una página y acertó en la siguiente. Después se añadieron tres valores, ya con los papeles delante: `9` (m), que sale solo 1 vez, `278` y el «bu» de `cu`. Con las trece cartas se añadieron `44`, un segundo signo para «que», y 10 números que no valen nada (inferido). Ningún valor anterior ha cambiado.

<!-- /clave -->

### La clave de la otra cifra (f. 558r-v)

**Qué sistema es.** También un silabario con letras, pero con otra tabla, y mezclado con palabras en claro. Tres palabras tienen signo propio: Rey, Señor y Nuncio.

**Cuál es la clave.** La hemos reconstruido con el f. 558r y su texto en claro. Va por filas: la sílaba escrita cambia la consonante y conserva la vocal. Se escribe `tac`, `tec`, `tic` y se lee «da», «de», «di»; se escribe `ax`, `ex`, `ix` y se lee «na», «ne», «ni».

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

\* No sale en esta carta: la pone la regla de la fila (inferido).

| Vale | Signo |
|:---:|:---|
| **a** | una L con rasgo; un 24 con dos trazos |
| **c** | `n` |
| **d** | `o` |
| **e** | `p`; `18` |
| **f** | `2` |
| **g** | `3` |
| **h** | un palo cruzado |
| **i** | `13`; una B grande |
| **j** | una s con barra |
| **l** | `q` |
| **n** | `r`; `21` |
| **o** | un 8 abierto; `22` |
| **p** | una c vuelta |
| **r** | `9` |
| **s** | una d con lazo |
| **u** | `10` (parece «lo») |
| **v** | `m` |
| **que, qui** | dos palos cruzados |
| **Rey** | `mor` |
| **Señor** | `20` y una c vuelta |
| **Nuncio** | `163` |

**Un ejemplo.** `13 21 32 ix tac o` = i-n-mu-ni-da-d, «inmunidad».

**Cuánta seguridad hay.** La tabla se cerró con el recto y se probó en el vuelto antes de abrir su texto en claro: 72 de 76 signos bien ([prueba 2](#todas-las-pruebas-en-orden)). Quedan dos signos sin leer. El número `28` vale «ma», pero en «Medina» está puesto por «me»; el `2` vale «f» en «frayles» y parece una «e» en «el Rey». No hemos visto esta cifra en ninguna otra hoja del tomo.

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### Una segunda clave: la carta del f. 558 · 30 de diciembre de 2026

**En una frase:** el tomo guarda una carta en otra cifra, y ya tenemos su clave, comprobada en una página apartada.

- **De qué trata.** Del conflicto de El Escorial, en enero de 1677 (la fecha es inferida). El prior y los frailes acuden al nuncio por la «inmunidad eclesiástica», y el hermano del cardenal le quita importancia: «era miedo de los frayles».
- **Cómo se ha hecho.** La carta está en cifra en el f. 558 y en claro, de la misma mano, en los ff. 556r-556v. La tabla sale solo del recto.
- **La prueba.** Se leyó el vuelto con esa tabla, se guardó la lectura y después se abrió su texto en claro: coinciden 72 de 76 signos (95 %). Con los valores barajados, nunca más del 15 %.
- **La regla de las filas también acierta.** De los 11 signos que no salían en el recto y se dedujeron por la fila, 10 están bien.

**Lo que no se puede afirmar.** Que hayamos descubierto un texto perdido: la carta está en claro en el mismo tomo. Tampoco que nuestra clave sea la primera: Brice Dudout había enviado la suya unas horas antes ([más arriba](#trabajo-anterior)). La copia de los signos es de un solo lector, que ya tenía la tabla en la cabeza al copiar el vuelto. Y no hay foto en este apartado porque las hojas se miraron en el visor, sin descargarlas.

---

### Las trece cartas, copiadas dos veces · 30 de diciembre de 2026

**En una frase:** hemos vuelto a copiar los signos de las trece cartas, sin mirar la primera copia, y con eso se han corregido varias frases que no se entendían o decían lo contrario.

- **Las dos copias casi coinciden.** Dan el mismo signo en 4.035 de 4.228 sitios (95,4 %). Las diferencias se resolvieron volviendo a la foto con más aumento.
- **Faltaba un renglón entero.** En el f. 656r lo tapaba la marca de agua del visor. Ahora se lee que la reina madre «en lo interior no sé qué se tendrá, pero en lo exterior no hay pobre más rendida».
- **La reina va a Toledo.** El cardenal quiere que entre «con alguna decencia **en Toledo**»; antes leíamos «en todo».
- **Un «no» que faltaba.** Decía «Aseguro a V. E. que **no** entiendo estas cosas»; habíamos puesto «que yo entiendo».
- **Otras que cambian:** «las **palabritas** del señor D. Juan», «podrá hallar **salida** a tanto como se le dice», «y **cierto** no sé qué lo pueda haber ocasionado».
- **Un signo nuevo:** `44`, que vale «que», igual que `45`. Sale cuatro veces.
- **La cuenta:** 1.379 de 1.554 palabras (88,7 %) salen enteras de los signos. Antes eran 1.351 de 1.547 (87,3 %). Sube poco porque a la mayoría de las que faltan las corta el pliegue.
- **«No» y «lo» se distinguen por la forma.** La segunda copia, sin saber qué dice la carta, elige la misma letra que la primera 270 de 294 veces.

**Lo que no se puede afirmar.** Que sea la segunda opinión de una persona: las copias nuevas las hicieron lectores automáticos (otras sesiones de Claude), que no vieron la clave de esta cifra ni la lectura. Y cuando las dos copias no coincidían, decidió quien ya conocía la clave.

---

### Las trece cartas que no tenían copia · 29 de diciembre de 2026

![Cuatro renglones de signos y, debajo de cada signo, lo que vale](docs/img/f660.jpg)

*El principio de la carta del duque de Segorbe al cardenal (f. 660r): «Lo que puedo responder a V. Em. en lo que toca a la jornada de Aragón es que, luego que oí hablar en ella, di cuenta a V. Em. en la…». Foto: Biblioteca Nacional de España, Mss/2043, CC BY 4.0; recortada y con los valores añadidos.*

**En una frase:** hemos mirado el tomo entero, y la misma clave lee las trece cartas en cifra a las que no hemos encontrado copia en claro.

- **Qué hay en el tomo.** Contamos 135 piezas con cifra. De ellas, 33 llevan la solución de la época al margen y 83 tienen copia en claro en otra hoja. Seis van en otras cifras. Quedan trece sin copia.
- **De quién son.** Once son del cardenal a su hermano D. Pedro. Las otras dos se las cruzan el cardenal y el duque de Segorbe.
- **1675 y 1676.** El cardenal teme «cuánto puede temerse vuelva Valenzuela». Le parece bien «casar al Rey con la de Baviera» y no «con quien aborrezca».
- **Marzo de 1677.** De la reina madre dice que «es lástima no se desengañe del estado en que se halla». De don Juan de Austria, que quiere «traerme como correo». Y avisa a su hermano: «no hay de quien fiar».
- **¿Es castellano de verdad?** La clave estaba cerrada antes. En una medida de parecido con el *Quijote*, estas cartas sacan −2,16; el propio *Quijote*, −2,08; y la mejor de 1.000 claves barajadas, −3,44.
- **El f. 660r ya se lee entero.** Cyphersolver lo había leído casi todo dos días antes, con nuestra clave. Su lectura y la nuestra coinciden.

**Lo que no se puede afirmar.** Que cada palabra sea segura: copió los signos un solo lector que ya conocía la clave, el pliegue tapa finales de renglón y no hay copia de la época con que comparar. Tampoco que nadie las hubiera leído antes: no hemos encontrado ninguna lectura anterior de doce de ellas, pero faltan libros por mirar.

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
| 2 | ¿Lee la tabla del f. 558r, en la otra cifra, la cara de atrás? | **Sí.** 72 de 76 signos, 0,947 (se pedía 0,80); con los valores barajados, 0,024 de media y 0,145 la mejor de 1.000 |

La comparación de los cuatro papeles con sus copias no llevaba predicción sellada: es una comprobación hecha después.

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Que una persona copie los signos de las trece cartas sin ver esta lectura. La segunda copia que hay es de lectores automáticos.
3. Buscar estos papeles en los estudios sobre don Juan José de Austria y Valenzuela.
4. Repasar el papel 5 con la segunda copia de los signos que hizo Cyphersolver.
5. Leer las cinco piezas que van en la cifra de Medellín. Varias llevan glosas de la época.

## Límites

- Los cuatro papeles y las dos cartas del 27 de diciembre tienen una sola transcripción, sin segundo lector.
- Tres renglones del f. 50v se copiaron después de ver la copia en claro: faltaban por un recorte mal hecho. También se corrigieron después dos signos del segundo papel.
- Las copias de los ff. 32v, 48r y 49r se leyeron en el visor, sin descargar las fotos.
- **Las trece cartas:** se copiaron en el visor, sin descargar las fotos, y conociendo ya la clave. La segunda copia es ciega, pero la hicieron lectores automáticos, y las diferencias las resolvió quien conocía la clave. Lo que va en claro solo está copiado en parte. Palabra por palabra, 1.379 de 1.554 (88,7 %) salen enteras de los signos.
- **La carta del f. 558:** un solo lector, en el visor, y sin segunda copia. El pliegue corta algunos finales de renglón del vuelto.
- La predicción se guardó en el historial antes que el resultado, pero ese historial se hizo en el ordenador del autor.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_cartas_aragon_1675.md`](lectura_cartas_aragon_1675.md) | **Lectura** seguida, con dudas y notas |
| [`lectura_cartas_aragon_1675.en.md`](lectura_cartas_aragon_1675.en.md) | La misma lectura, en inglés |
| [`lectura_trece_cartas_1675_1677.md`](lectura_trece_cartas_1675_1677.md) · [en inglés](lectura_trece_cartas_1675_1677.en.md) | **Lectura de las trece cartas sin copia**, con lo que da la clave renglón a renglón |
| [`analisis/lectura_estricta_trece.md`](analisis/lectura_estricta_trece.md) | **Lectura estricta** de las mismas cartas: la ortografía de la cifra, con { } en cada palabra que los signos no dan entera |
| [`informe_cartas_aragon_1675.md`](informe_cartas_aragon_1675.md) | Registro de trabajo: pruebas y decisiones |
| [`resultados/edicion_v2.txt`](resultados/edicion_v2.txt) | Lo que da la clave, línea a línea |
| `resultados/transcripcion_v1_papel1.txt` a `…papel4.txt` | Los signos de los cuatro papeles |
| `resultados/copia_en_claro_papel1.txt` a `…papel4.txt` | Las copias de la época |
| `resultados/transcripcion_v1_f72_74.txt`, `…_f660.txt`, `…_img496.txt` | Los signos de la segunda tanda (papeles 5 y 6, imagen 496) |
| `resultados/copia_en_claro_f75r.txt`, `resultados/margen_img496.txt` | Sus textos en claro de la época |
| `resultados/cotejo_f72_74.json`, `resultados/cotejo_img496.json` | Las comparaciones |
| `resultados/trece_cartas_transcripcion_v1.txt`, `…_decisiones.tsv`, `…_transcripcion_v2.txt` | Los signos de las trece cartas, los cambios con su motivo y el resultado |
| `resultados/cartas_1_4_copia2_lector3.txt`, `…carta11_copia2_lector2.txt`, `…carta12_copia2_lector2.txt`, `…cartas_7_13_copia2_lector4.txt` | La segunda copia de los signos, a ciegas |
| [`resultados/copias_trece_acuerdo.txt`](resultados/copias_trece_acuerdo.txt) | En cuánto coinciden las copias, con todas las diferencias |
| `resultados/trece_cartas_literal.txt`, `…_control.txt` | Lo que da la clave en ellas y la comparación con claves barajadas |
| `resultados/lectura_estricta_recuento.txt`, `…_huecos.tsv` | Cuántas palabras salen enteras de los signos y qué se ve de las demás |
| [`resultados/f558_transcripcion_v1.txt`](resultados/f558_transcripcion_v1.txt), `f558_claro_v1.txt`, `f558_lectura_v1.txt`, `f558_decisiones_v1.tsv` | La carta del f. 558: los signos, el texto en claro, lo que da la tabla y las dudas |
| [`resultados/f558_prediccion_v1.md`](resultados/f558_prediccion_v1.md), `f558_reserva_v1.md`, `f558_comprobacion_v1.txt` | La prueba 2: lo que se esperaba, qué se apartó y la cuenta |
| [`analisis/tabla_f558_v1.py`](analisis/tabla_f558_v1.py) | La clave cerrada de la otra cifra |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | La página de la que sale la clave, con su margen |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | Lo que se esperaba de la prueba 1, escrito antes |
| [`analisis/tabla_1675.py`](analisis/tabla_1675.py) | La clave cerrada con que se hizo la prueba |
| [`analisis/tabla_1675_v2.py`](analisis/tabla_1675_v2.py), [`…_v3.py`](analisis/tabla_1675_v3.py), [`…_v4.py`](analisis/tabla_1675_v4.py) | Lo añadido después |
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
python3 -I analisis/trece_cartas.py .
python3 -I analisis/control_trece_cartas.py . quijote.txt
python3 -I analisis/contar_lectura_estricta.py .
python3 -I analisis/leer_f558.py .
python3 -I analisis/comprobar_f558.py .
```

La primera orden compara huellas; la segunda repite la prueba 1; la tercera lee los cuatro papeles y los compara con sus copias; la cuarta coteja la lectura con la clave, letra a letra. Las dos siguientes comparan la segunda tanda con sus textos en claro; a la segunda de ellas se le puede dar como segundo argumento la lectura de Cyphersolver (las líneas de letras de su `targets/aragon1676/decryption.txt`). `leer_f558.py` lee la carta del f. 558 y `comprobar_f558.py` repite la prueba 2. Las tres anteriores componen la lectura de las trece cartas, repiten su control y cuentan las palabras; `quijote.txt` es el [*Quijote* de Project Gutenberg](https://www.gutenberg.org/ebooks/2000) en texto. La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Correspondencia de Pascual de Aragón, Cardenal arzobispo de Toledo con su hermano don Pedro de Aragón*, Mss/2043 ([ficha](https://bnedigital.bne.es/bd/es/card?id=c2534ea7-8a02-47d4-bfb1-7e12fcc71fae)), CC BY 4.0.
- Primer trabajo moderno que conocemos sobre esta cifra: Brice Dudout, en [Cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/aragon1676), CC BY 4.0. También es suya la primera clave que conocemos de la segunda cifra ([f. 558](https://github.com/dbourdeau/cyphersolver/pull/5356)) y la de la cifra de Medellín ([ff. 33-41](https://github.com/dbourdeau/cyphersolver/pull/5359)).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
