# Trece cartas en cifra del cardenal de Aragón, 1675-1677: lectura

Biblioteca Nacional de España, Mss/2043. Lectura del 2026-12-29, mirando el visor de la Biblioteca, y corregida el 30 con una segunda copia de los signos. **Es un borrador: falta que lo revise una persona experta.** [In English](lectura_trece_cartas_1675_1677.en.md) · [Los cuatro papeles y las otras dos cartas](lectura_cartas_aragon_1675.md) · [Portada](README.es.md)

## En pocas palabras

Hemos recorrido el tomo entero. Casi todas sus cartas en cifra llevan la solución de la época al margen o tienen una copia en claro en otra hoja. Estas trece no: no les hemos encontrado copia. Once son del cardenal Pascual de Aragón a su hermano D. Pedro; las otras dos se las cruzan el cardenal y el duque de Segorbe.

- **Diciembre de 1675 a marzo de 1676.** El miedo a que vuelva Valenzuela, el favorito de la reina madre. Qué hará Medinaceli. Con quién casar al Rey.
- **Marzo de 1677.** Don Juan José de Austria ya gobierna. La reina madre está en Aranjuez, va a entrar en Toledo y no quiere ver en qué situación ha quedado. El cardenal se queja de que lo usan «como correo» y no quiere ir con el Rey a Aragón.

## Qué está comprobado y qué no

- **Comprobado.** La clave se cerró antes, con otras hojas del tomo, y aquí no se ha cambiado ningún valor (sí se ha añadido un segundo signo para «que», `44`). Lo que da se parece al castellano: en una medida hecha con el *Quijote*, estas cartas sacan −2,16 y el propio *Quijote* −2,08. La mejor de 1.000 claves barajadas se queda en −3,44 (`analisis/control_trece_cartas.py`).
- **Comprobado, palabra por palabra.** De 1.554 palabras, 1.379 (88,7 %) salen enteras de los signos, sin suplir ni corregir nada. A la mayoría de las demás las corta el pliegue; 39 llevan algún signo dudoso. Se ven en la [lectura estricta](analisis/lectura_estricta_trece.md), con la ortografía de la cifra.
- **Inferido.** Lo que va entre corchetes [ ] lo tapa el pliegue del tomo y se completa por el sentido. «(?)» marca una lectura insegura; «[…]», lo que no hemos podido completar.
- **Comprobado con una segunda copia.** Los signos se han copiado otra vez, sin ver la primera copia, la clave ni la lectura. Las dos copias dan el mismo signo en 4.035 de 4.228 sitios (95,4 %). Donde no, hemos vuelto a mirar la foto con más aumento.
- **Inferido.** Los números 96, 291, 296, 299, 361, 396, 441, 616, 621 y quizá 916 (de forma dudosa) no valen nada, como otros de tres cifras ya conocidos.
- **Con límite.** `ga` y `ya` (na, la), `ge` y `ye` (ne, le) y `go` y `yo` (no, lo) se parecen mucho en esta mano. La segunda copia, hecha solo por la forma, elige la misma letra 270 de 294 veces.
- **NO VERIFICADO.** Las segundas copias las hicieron lectores automáticos (otras sesiones de Claude), no una persona. Cuando las dos copias no coincidían, decidió quien ya conocía la clave. No hay copia de la época con que comparar.
- **Sin hacer.** Lo que va en claro solo se ha copiado en parte: aparece en cursiva y a veces resumido. Las posdatas están casi todas sin copiar.

**Lecturas anteriores.** Del **f. 660r** ya había una casi completa: la publicó Cyphersolver el 27 de diciembre de 2026, con nuestra clave ([lectura 3](https://github.com/dbourdeau/cyphersolver/blob/main/targets/aragon1676/medellin_reading_3.md), para Brice Dudout). La nuestra coincide con ella y añade lo que allí quedaba abierto. De las otras doce no hemos encontrado ninguna lectura anterior. No hemos podido consultar la biografía del cardenal escrita por Estenaga ni los libros de Maura, que podrían citar alguna.

La ortografía, la puntuación y los acentos son modernos. Debajo de cada carta, plegado, está lo que da la clave renglón a renglón.

## 1. El cardenal a D. Pedro · Toledo, 28 de diciembre de 1675 (ff. 79r-81r)

**Valenzuela, Monterrey y «la esclavitud» del Rey.**

*[En claro: la carta del Prior y los curatos; es fuerza apele el Prior]* al vicecanciller, que fue quien tiene obligación de favorecerle. *[En claro: le consuela lo que dice D. Esteban Carrillo.]*

[…] Qué razón tiene V.E. en lo que [di]ce de Monterrey: muy mal aco[n]sejado es, si no es que juzg[a qu]e ha de tener miedo [a] Valenz[u]ela y le ha de satisface[r …] que todo está tan sin conc[ie]rto que no hay que discurri[r]. Enviaré a V.E. la copia de [l]o que respondiere al r[ey (?)] en la pedidura, que aunque no [lo] leerá, cumplo con mi [o]bligación. En rar[a] esclavitud tienen [a]l Rey, y el que ha de parar, Medinaceli. Y cierto, con gracia dice V.E. lo de Astorga. La verdad es que parece no deja de tener justicia, siendo con lo que se granjea el obrar mal, *y lo que me admira,* la serenidad con que están los que obran así; pues D. Diego de Velasco despachó correo, algo pasaría en el Consejo, y falta haría V.E. *Pero él se reirá, porque V.E., según lo que veo en todos (?),* si él se inquietara, no sé dónde habíamos de dar. Valenzuela se quedará. Y a mi ver *[en claro: elogia los papeles que junta D. Pedro],* que no me ha parecido gran [c]osa. A mí me meten en danz[a] en uno de los versos en que [l]lame (?) al señor D. Juan *[sigue en claro].*

*Posdata de su mano: remito a V.E. lo que me escribe* Medellín *[y lo que (?)] le respondí; mucho siento lo que V.E. me dice* […]

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
79r,1    «que fuera a quele el Prior» aluicecancille
79r,2    rquefuequientieneobliga
79r,3    ciondefavorecerle
79v,1    querazontieneVEenloque[…]
79v,2    cedemontereymuymalaco[…]
79v,3    sejadoessinoesquejuzg[…]
79v,4    ehadetenermiedoualenz[…]
79v,5    elaylehadesatisface[…]
79v,6    quetodoestatansis[xe]nconc[…]
79v,7    rtoquenohayquediscurri[…]
79v,8    enviareaVElacopia[…]
79v,9    oquerespondierealr[…]
79v,10   enlapediduraqueaunqueno[…]
79v,11   leeracunploconmi[…]
79v,12   bligacionenrar[…]
79v,13   esclavitudtienen[…]
80r,1    alreyyelquehadeparar?
80r,2    medinaceli . ycierto
80r,3    congraciadiceVElo
80r,4    deastorga . lauerdad
80r,5    esqueparecenodejadete
80r,6    nerjusticiasiendocon
80r,7    loquesegrangeaelob
80r,8    rarmal «y lo que me admira» lase
80r,9    renidadconqueestanlosque
80r,10   obranasipuesdondiego
80r,11   deuelascodespachoco
80r,12   reon[xe]algopasariaenel
80r,13   consejoyfaltahariaVE
80r,14   «pero el se reira porque V.E. segun lo que veo en todos» sielseinquietara
80v,1    nose?dondehaviamosdedar
80v,2    ualenzuelasequedara
80v,3    yamiuer «y cierto es buena curiosidad la de V.E. en juntar tan curiosos papeles. [Por] descuydo se quedo aca la carta del confesor»
80v,4    quenomehaparecidogran
80v,5    osa . amimemetenendanz[…]
80v,6    enunodelosuersosenque[…]
80v,7    lamealseñordonjuan
80v,8    medellin «le respondi mucho siento lo que V.E. me dice»
```

</details>

## 2. El cardenal a D. Pedro · Ventosilla, 1 de febrero de 1676 (ff. 169r-170v)

**El temor a que vuelva Valenzuela; el Consejo de Guerra.**

*Confieso a V.E.* he tenido pesadumbre de que V.E. pudiese entender de que yo juzgaba al de Medinaceli movía a V.E. a nada que no fuese saliendo de él; pues quien conoce a V.E., ¿cómo podía (?) en los tiempos presentes [per]suadirse a otra cosa? Que […] conozco a mí, y lo que V.E. tie[ne que] disimularme por la honra [que me] hace; y así, hallo cuá[n] poco a propósito soy [par]a nada. Y V.E. tocará cuán [po]co se ha mudado todo en lo [sus]tancial, y en el estado [de e]se manejo hallará V.E. cu[án]to puede temerse vuelva Va[len]zuela, y las máximas del s[…] raras. La artiller[ía, bi]en reconocido tengo que [e]stará a su celo de V.E., y se[…] lo que se malbarata de arma[s (?) …]. En los ejércitos y en todas partes hallará V.E. gran lástima; pero en mano de V.E. serán harto menos. Y es muy de V.E. pasar por el trabajo de ir al Consejo de Guerra, pues quitará V.E. con eso los cuentos que suele haber.

*Posdata de su mano, copiada en parte: … lo que no cree V.E. de mí.* [Mede]llín *no me dice nada, sino que está* [re]tirado.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
169r,1   «Confieso a V.E.» hetenidopesadunb
169r,2   redequeVEpudieseentender
169r,3   dequeyojuygavaaldemedina
169r,4   celimoviaaVEanadaquenofu
169r,5   esesaliendodelpuesquie
169r,6   nconoceaVEcomopodi?aen
169v,1   lostienpospresentes[…]
169v,2   suadirseaotracosaque[…]
169v,3   conozcoamiyloqueVEtie[…]
169v,4   disimularmeporlahonra[…]
169v,5   haceyasihalloqua[…]
169v,6   pocoaproposito?soy[…]
169v,7   anadayVEtocaraquan[…]
169v,8   cosehamudadotodoenlo[…]
169v,9   tancialyenelestado[…]
169v,10  semanejohallaraVEqu[…]
169v,11  topuedetemersehelvava[…]
169v,12  zuelaylasmasimasdelso?[…]
169v,13  raraslaartilleri[…]
169v,14  enreconocidotengoque?[…]
169v,15  staraasucelodeVEyse[…]
169v,16  loquesemalvaratadearma?[…]
170r,1   enlosegercitosyen
170r,2   todasparteshallaraVEg
170r,3   ranlastimaperoenmanodeVE
170r,4   seranartomenosyesmuy
170r,5   deVEpasar?poreltravajo
170r,6   deiralconsejodegue
170r,7   rrapuesquitaraVEcon
170r,8   esolosquentosquesuele
170r,9   haver
170v,1   lli?n «no me dice nada sino que esta»
170v,2   tirado
```

</details>

## 3. El cardenal a D. Pedro · Ventosilla, 5 (?) de febrero de 1676 (ff. 171r-172r)

**Con quién casar al Rey.**

*¡Cuán de la comprensión y prudencia de V.E. ha sido* lo que V.E. dijo a Medinaceli! Él debe de estar con gran miedo. Y mire V.E., con tanto como Dios le dio, y cuando V.E. no consiga más que el casar al Rey con la de Baviera, siendo de tales prendas, hace un gran servi[ci]o a Dios. En mi entender […] apartar el desatino, así de la [ar]chiduquesa como de la her[ma]na de la Reina, y pasen lo que h[a] descubierto el Rey, que se […] atender por todas razone[s a] casarle con quien es[té] bien hallado, y no con qu[ie]n aborrezca. Y V.E. se a[seg]ure es menester gran [re]medio en los asientos, po[rque] no es creíble lo que le [cue]stan al Rey. Y me pong[o a] los pies de V.E. por lo que [me fa]voreció a mí con lo qu[e] dijo. Él es notable, y se conoce de todo cuán sin pies ni cabeza anda eso. Y buen ensanche de conciencia es el de Alburquerque y Almirante en querer volver a Valenzuela.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
171r,1   «ha sido» loqueVEdijoamedinaceli
171r,2   eldevedeestarcongranmiedo
171r,3   ymireVEcontantocomodios
171r,4   ledioyquandoVEnoconsigamas
171r,5   queelcasaralreyconlade
171r,6   vavierasiendodetalesprendas
171v,1   haceungranservi[…]
171v,2   oadiosenmientender[…]
171v,3   partareldesatinoasidela[…]
171v,4   chiduquesacomodelaher[…]
171v,5   nadelareynaypasenloqueh?[…]
171v,6   descuviertoelreyquese[…]
171v,7   atenderportodasrazone[…]
171v,8   casarleconquienes[…]
171v,9   vienhalladoynoconqu[…]
171v,10  navorezcayVEsea[…]
171v,11  ureesmenestergran[…]
171v,12  medioenlosasientospo[…]
171v,13  noescreibleloquele[…]
171v,14  stanalreyymepong[…]
171v,15  lospiesdeVEporloque[…]
171v,16  vorecioamiconloque?[…]
172r,1   dijoelesnotableysecono
172r,2   cedetodoquansinpiesni
172r,3   cavezaandaesoyhenen
172r,4   sanchedeconciencia
172r,5   eseldealhrquerqueyalmir
172r,6   anteenquerervolveravale
172r,7   nzuela
```

</details>

## 4. El cardenal a D. Pedro · Toledo, 10 de febrero de 1676 (ff. 179r-180r)

**El obispo de Gerona; Osuna quiere ser mayordomo mayor.**

*Puedo asegurar a V.E. me ha lastimado mucho la carta que remite a V.E. el Obispo de Gerona,* y bien rara cosa es, en tal calamidad, Medinaceli apriete a aquellos pobres hombres; *[en claro: Dios pagará a D. Pedro el consuelo de lo que escribió al Obispo]. Cuando veo* a Osuna preten[di]ente de la mayordomía ma[yo]r y me acuerdo de lo que nos [di]jo Medellín, paso la con[side]ración al buen ánimo [co]n que la solicitará. Cie[rto] es cosa perdida lo que pasa. [Q]uirós bravamente se a[yu]da; y que cierto es como […]aría V.E. estas cosas [cu]ando se divertía V.E. en [el j]ardín.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
179r,0   «…la carta q. remite a V.E. el Obispo de Gerona» y
179r,1   vienraracosaesentalca
179r,2   lamidadmedinaceliapriete
179r,3   aaquellospobresonbres
179v,1   «Quando veo» aosunapreten[…]
179v,2   entedelamayordomiama[…]
179v,3   rymeacuerdodeloquenos[…]
179v,4   jomedellinpasolacon[…]
179v,5   racionalhenanimo[…]
179v,6   nquelasolicitaracie[…]
179v,7   escosaperdidaloquepasa[…]
179v,8   uirosbravamentesea[…]
179v,9   dayqueciertoescomo[…]
179v,10  ariaVEestascosas[…]
179v,11  andosedivertiaVEen[…]
179v,12  ardin .
```

</details>

## 5. El cardenal a D. Pedro · Toledo, 16 de febrero de 1676 (ff. 182r-183r)

**Medinaceli, Valenzuela y un papel de D. Juan.**

La de Lerma se fue, con lo que pone en desengaño cada día; y V.E. repare cómo son los consejos y lo que se pagaba de ellos, como ha permitido Dios lo que V.E. me dice [de] Medinaceli. Con tanto como recae en él, no le basta para traer una vida con menos zozobra de la que con él pasa. Lo de [Va]lenzuela es cosa r[idí]cula, escandalizando [al] mundo, y harto bien impr[opi]o es; y no sé qué fruto puede [se]r el que su mujer gobierne (?) [los] bosques. Hame hecho n[ove]dad lo que V.E. me dice de la boda [de la] hija de D. Luis Ponc[e]. *[En claro: Muchos papeles con que V.E. me ha favorecido … y no tuviera por menos milagro el que llegasen]* las cartas de Monterón (?) a[l R]ey y le hiciesen fue[rz]a, y el papel del señor D. [Ju]an, con sobrescrito […], han venido esta estafe[ta]; y no juzgara yo el tiempo era para esto, cuando el mundo sabe lo que ha pasado, que no podía nada mejorar de la expectación con que quedó el señor D. Juan.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
182r,1   «hacer» ladelermasefuecon
182r,2   loqueponeendesengañocadadi
182r,3   ayVEreparecomosonlos
182r,4   consejosyloquesepagavade
182r,5   lloscomohapermitidodios
182r,6   loqueVEmedicemedinacelic
182r,7   ontantocomorecaeen
182r,8   elnolevastaparatraer
182r,9   unavidaconmenoszozobra
182v,1   delaqueconelpasalode[…]
182v,2   lenzuelaescosar[…]
182v,3   culaescandalizando[…]
182v,4   mundoyartovieninpr[…]
182v,5   oesynosequefrutopuede[…]
182v,6   relquesumugergovierne?[…]
182v,7   vosqueshamehecho[…]
182v,8   daploqueVEmedicedelavoda[…]
182v,9   hijadedonluisponc[…]
182v,10  lascartasdemonterona?[…]
182v,11  eyylehiciesenfue[…]
182v,12  ayelpapeldelseñordon[…]
182v,13  anconsobrescrito[…]
182v,14  hanvenidoestaestafe?[…]
183r,1   ynojuzgarayoelti
183r,2   enpoeraparaestoquan
183r,3   doelmundosaveloquehapasado
183r,4   quenopodianadamejorardela
183r,5   espectacionconquequedo
183r,6   elseñordonjuan
```

</details>

## 6. El cardenal a D. Pedro · La Puente, 22 de marzo de 1676 (ff. 185r-186r)

**La artillería, Italia y Alburquerque.**

Bien creo el celo de V.E. […] trabajará en la artill[e]ría. Ojalá ayuden a […] para que logre el dar fo[rm]a a lo que siempre he con[side]rado no la tenía. Y las nuevas [de] Italia, poco consuelo […]; si no nos ayudamos, cu[án]tos habrá que a Albur[quer]que le deseen no viva es[per]ando el logro de su ambición, y no el desengaño; y en [es]te tiempo, señor, que no se mide […] razón, siempre se pue[de] temer de no caer en peor.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
185v,1   viencreoelcelodeVE[…]
185v,2   travajaraenlaar?til[…]
185v,3   riaojalaayudena[…]
185v,4   paraquelogreeldarfo[…]
185v,5   aloquesienprehecon[…]
185v,6   radonolateniaylasnuevas[…]
185v,7   italiapococonsuelo?[…]
185v,8   sinonosayudamosqu?[…]
185v,9   toshabraqueaalhr[…]
185v,10  queledeseennovivaes[…]
185v,11  ndoellogrodesuanvi[…]
185v,12  onynoeldesenganoyen[…]
185v,13  tetienposeñorquenosemide[…]
185v,14  razonsienpresepue[…]
186r,1   temerdenocaerenpeor
```

</details>

## 7. El cardenal a D. Pedro · Aranjuez, marzo de 1677 (el día queda en el pliegue) (ff. 587r-587v)

**La Reina madre no quiere ver cómo está.**

*[En claro: ha topado a la Reina con jaqueca, no la ha visto, y ha querido salga el parte,]* que no parece se desengaña que su hijo no querrá tan frecuente correspondencia y tener que escribir una carta cada día; y es lástima no se desengañe del estado en que se halla. Y aseguro a V.E. es gran penalidad andar con estas señoras.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
587r,1   «salga el parte» quenoparecese
587r,2   desengañaquesuhijonoquer
587r,3   ratanfrequentecores
587r,4   pondenciaytenerqueesc
587r,5   rivirunacartacadadia
587r,6   yeslastimanosedesengane
587r,7   delestadoenquesehallay
587r,8   aseguroaVEe?sgran
587v,1   penalidadandarcone[…]
587v,2   sseñoras «A mi S.ra B.L.M.»
```

</details>

## 8. El cardenal a D. Pedro · Aranjuez, 5 (?) de marzo de 1677 (ff. 588r-589r)

**La Reina madre no quiere salir de Aranjuez.**

[Aseguro a V.E.] que lo que aquí se pasa lo sabe Dios, y ahora ando a pleito para que se señale día para salir; *y las cosas caseras de la casa de la Reina, costándome harto embarazo.* Y la camarera le parece ha de resucitar desde aquí; *y habiendo enviado a D. Pedro de Porras y al Dr. Fariñas al Alcázar a ver las posadas de las damas, uno dice una cosa y otro otra, según he oído.* Y la Reina tiene mala gana de salir de aquí, *y no sé qué h[…]* quiere aguar[dar] la respuesta de su corre[o]. El gasto que hacen aqu[í e]s considerable, y yo pi[en]so que la Reina no se desenga[ña] del estado en que se halla, [y] muchos de los que la acom[pa]ñan. *Mucho me he admirado de lo que V.E. me di[ce de]* D. Agustín Espínola, [y c]ierto no sé qué lo pueda ha[ber] ocasionado, cuando sabe qué medido es él y que se ha resguardado; pero con[fie]so a V.E. en los chismes [que de]ben de andar estarán metidos todos. *Bien creo yo deseará* despachar a Montesarcho; pues ve V.E. en qué manejo vino con Su Alteza y cuán antiguo es lo que Montesarcho hizo. *Bien contento estará Humanes y D. Diego de Portugal, que* nunca creí echara por este lado.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
588r,1   queloqueaquisepasalosavedios
588r,2   yaoraandoapleytopara
588r,3   queseseñalediaparasaliry
588r,4   «las cosas caseras de la casa de la Reyna costandome arto embarazo y» lacamarera
588r,5   leparecehaderesucita
588r,6   rdesdeaqui «y haviendo embiado a D.P.º de Porras…»
588r,7   «oydo» ylareynatienemalaganade
588v,1   salir . deaqui «y no sè que h…»
588v,2   «trevida? q.» quiereag?uar[…]
588v,3   larespuestadesucore[…]
588v,4   elgastoquehacenaqu[…]
588v,5   sconsiderableyyopi?[…]
588v,6   soquelareynanosedesenga[…]
588v,7   delestadoenquesehalla[…]
588v,8   muchosdelosquelaacon[…]
588v,9   ñan . «Mucho me he admirado de lo q. V.E. me di…»
588v,10  donagustinespinola[…]
588v,11  iertonosequelopuedaha[…]
588v,12  ocasionadoquandosave
588v,13  quemedidoeselyqueseha[…]
588v,14  resguardadoperocon[…]
588v,15  soaVEenloschismes[…]
589r,1   vendeandarestaranmeti?
589r,2   dostodos «Bien creo yo deseara» des
589r,3   pacharamontesarcho
589r,4   puesveVEenquemanejovinoc
589r,5   onsualtezayquanan
589r,6   tiguoesloquemontesarch
589r,7   ohizo . «Bien contento estara Humanes y D. Diego»
589r,8   «de Portugal q.» nuncacreyhe
589r,9   charaporestelado «No se ofre…»
```

</details>

## 9. El cardenal a D. Pedro · Aranjuez, 22 (?) de marzo de 1677 (ff. 614r-615r)

**D. Juan y la jornada de Aragón.**

*Doy a V.E. infinitas gracias por el* aviso que me da de haberse quedado el señor D. Juan con mi carta, que siempre me pude prometer lo mismo, porque nunca creí el de Medina hubiera hablado palabra si no es con or[den] del de Su Alteza, porque le he conocido muy estrecho de no exc[e]der de aquella voluntad. No sé cómo el señor D. [J]uan podrá hallar sa[li]da a tanto como se le di[ce], y siendo de justici[a]. *Aseguro a V.E. que* no entien[do] estas cosas, y que Su Alteza no sé con quién c[o]nfiere. Y en la jorna[da] de Aragón, por lo que apunta Medinaceli, debe de quere[r]me solo para que yo pase a […]; de todas maneras se pade[ce]. Y acuérdome lo que V.E. me di[jo] me había de suceder en Madrid, y siempre, por eso, me ha debido poco la Corte.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
614r,1   «Doy a V.E. infinitas gracias por el» avi
614r,2   soquemedadehaversequedadoel
614r,3   señordonjuanconmica
614r,4   rtaquesienpremepudepro
614r,5   meterlomesmoporquenunca
614r,6   creyeldemedinahuvier
614r,7   ahabladopalabrasinoe
614r,8   sconor?deldesualteza
614r,9   porqueleheconocidomuc?
614v,1   estrechodenoecc[…]
614v,2   derdeaquellavoluntad[…]
614v,3   nosecomoelseñordon[…]
614v,4   uanpodrahallarsa[…]
614v,5   daatantocomoseledi[…]
614v,6   eysiendodejustici?[…]
614v,7   «Aseguro a V.E. que» noentiendo?[…]
614v,8   estascosasyquesualte?[…]
614v,9   zanoseconquienc[…]
614v,10  nfiereyenlajorna[…]
614v,11  dearagonporloqueapu?[…]
614v,12  tamedinacelidevedequere[…]
614v,13  mesoloparaqueyopasea[…]
614v,14  detodasmanerassepadec?[…]
614v,15  yacuerdomeloqueVEmedi[…]
615r,1   mehaviadesucederenma
615r,2   dridysienpreporeso
615r,3   mehadevidopocolacorte
```

</details>

## 10. El cardenal a D. Pedro · Villasequilla, 25 de marzo de 1677 (ff. 656r-657r)

**El trato a la Reina madre y al propio cardenal.**

Cosa rara es cómo se trata a la Reina, y cuán sin atender a su decencia; y a mí a ultrajarme, que las palabritas del señor D. Juan son para reducirme a la pasiva. Y cierto que le hiciera dolor a V.E. la Reina, que en lo interior no sé qué se tendrá, pero en lo exterior no hay pobre más rendi[da], y como me decía hoy, me podí[a]n haber llamado tantos dí[as] como he estado en Aranjuez, y ahora quiere[n] la haga falta, cuando necesita de mi asistenci[a] para componer sus cosas y entrar con alguna de[c]encia en Toledo. Remito a V.E. copia de lo que me escri[be] Eguía, y le respondo; y [ta]mbién el señor D. Juan, lo mismo de Medinaceli, y V.E. [se] persuada que todo se lo ha comunicado a Su Alteza. Si es[tas] respuestas agradasen a V.E. como esotras, me fuera de gran consuelo. Y bueno es lo de Medina Sidonia: todo es emplastar; y créame V.E., no hay de quien fiar.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
656r,1   «S.r» cosararaescomosetra
656r,2   taalareynayquansinatende
656r,3   rasudecenciayamiaultr
656r,4   ajarmequelaspalabritasdel
656r,5   señordonjuansonparareduc
656r,6   irmealapasivayciertoquele
656r,7   hicieradoloraVElarey
656r,8   naqueenlointerir[xe]ornosequese?
656r,9   tendraperoenloesterior
656v,1   nohaypobremasrendi[…]
656v,2   ycomomedeciaoymepodi[…]
656v,3   nhaverllamadotantosdi[…]
656v,4   comoheestadoenara[…]
656v,5   juezyaoraquiere?[…]
656v,6   lahagafaltaquando[…]
656v,7   necesitademiasistenci[…]
656v,8   paraconponersuscosa[…]
656v,9   yentrarconalgunade[…]
656v,10  enciaentoledo . remito?[…]
656v,11  VEcopiadeloquemeescr[…]
656v,12  eguiaylerespondoy[…]
656v,13  nvienelseñordonjuan[…]
656v,14  lomismodemedinaceliyVE[…]
656v,15  persuadaquetodoselohaco?[…]
656v,16  municadosualteza . sies?[…]
657r,1   tasrespuestasag?radase
657r,2   naVEcomoesotrasmefue
657r,3   radegranconsueloyh
657r,4   enoeslodemedinasidonia . todo
657r,5   esenplastarycreameVE
657r,6   nohaydequienfiar «Dios»
```

</details>

## 11. El cardenal a D. Pedro · Toledo, 27 (?) de marzo de 1677 (ff. 675r-675v)

**«Traerme como correo»: el cardenal no quiere ir a Aragón.**

*Por lo que V.E. verá por las dos cartas cuyas copias remito a V.E., lo que se ofrece;* y si a V.E. parecieren bien, serán mi mayor consuelo. El señor D. Juan me trata como V.E. considerará, y ha de ser imposible mantenerme con él. Y mire V.E. si me metí con las cosas de la Reina, o me metió; y cómo ni me quiere hacer obrar y traerme como correo. Y qué graciosa cosa es pensar que pase a [A]ragón, y más conociendo lo que se tiene en el señor D. Juan. *V.E. deseare esté convalecido…*

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
675r,1   «Por lo que V.E. vera por las dos cartas cuyas copias remito a V.E. lo que se ofrece» ysiaVEparecierenvie
675r,2   nseranmimayorconsuelo
675r,3   elseñordonjuanmetrataco
675r,4   moVEconsiderarayhade
675r,5   serinposiblemantenermeco
675r,6   nelymireVEsimemeticon
675r,7   lascosasdelareynaome
675r,8   metioycomonismequiereh
675r,9   acerobrarytraerme
675r,10  comocoreoyquegracio
675v,1   sacosaespensarquepasea[…]
675v,2   ragonymasconociendo
675v,3   loquese?tieneenelseñordo
675v,4   njuan «V.E. deseare este convalecido»
```

</details>

## 12. El cardenal al duque de Segorbe · Sin fecha; marzo de 1677 (inferido por el sitio en el tomo) (f. 658r)

**Todo el mundo habla ya del viaje.**

Veo lo que V.E. me dice en cuanto a la jornada, y no sé que nada pueda ser más público, porque no hay del menor al mayor nadie que no lo sepa. Lo que me sucede escribo a Eguía, y porque V.E. lo sabrá, no lo repito. No sé el empleo que se me quiera dar, y cuando lo oiga lo pensaré, porque deseo caer en la cuenta de cómo se me trata y no qué se quiere de mí.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
658r,h1  l?cardenalmiseñor
658r,h2  l?señorduquedesogorve
658r,1   veoloqueVEmediceen?quanto
658r,2   alajornadaynosequenadapuedaser
658r,3   maspublicoporquenohaydelmeno
658r,4   ra?lmayornaidequenolosepaloque
658r,5   mesucedeescrivoa?egu
658r,6   iayporqueVElosabranolore
658r,7   pi?to . noseelenpleoquesemeq
658r,8   uieradaryquandolooyg
658r,9   alopensareporquedeseoca
658r,10  erenlaquentadecomosemetr
658r,11  ataynoquesequieredemi .
```

</details>

## 13. El duque de Segorbe al cardenal · Sin fecha; marzo de 1677 (inferido por el sitio en el tomo) (f. 660r)

**El duque cuenta lo que sabe del viaje a Aragón. Leída en parte el día 27; ahora, entera.**

Lo que puedo responder a V.Em. en lo que toca a la jornada de Aragón es que, luego que oí hablar en ella, di cuenta a V.Em. en la forma que me permitía el silencio de entonces, añadiendo había entendido el que V.Em. sería uno de los que fuesen a ella. Hoy no está pública, aunque hay orden de ir previniendo lo que toca a criados. Persuádome que hasta que V.Em. esté acá no se publicará, para lo cual se insta en que venga V.Em. siquiera por tres o cuatro días.

<details><summary>Lo que da la clave, renglón a renglón</summary>

```text
660r,h1  lseñorduquedesogor
660r,h2  alcardenalmiseñor
660r,1   loquepuedoresponderaVEmenlo
660r,2   quetocaalajornadadearag
660r,3   onesqueluegoqueoyhabla
660r,4   renelladiquentaaVEmenla
660r,5   formaquemepermi?tiaelsilen
660r,6   ciodeentoncesañadien
660r,7   dohaviaentendidoelqueVEmse
660r,8   riaunodelosquefuesenae
660r,9   lla . oynoestapublicaau
660r,10  nquehayordendeirprevini
660r,11  endoloquetocaacriados .
660r,12  persuadomequeastaqueVEmeste
660r,13  acanosepublicaraparalo
660r,14  qualseinstaenquevenga
660r,15  VEmsiquieraportreso
660r,16  quatrodias .
```

</details>
