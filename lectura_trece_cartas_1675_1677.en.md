# Thirteen letters in cipher of the Cardinal of Aragón, 1675-1677: a reading

Biblioteca Nacional de España, Mss/2043. Read on 2026-12-29 in the library's viewer, and corrected on the 30th with a second copy of the signs. **This is a draft: it still needs review by an expert.** [En español](lectura_trece_cartas_1675_1677.md) · [The four papers and the other two letters](lectura_cartas_aragon_1675.en.md) · [Front page](README.md)

## In a few words

We have gone through the whole volume. Almost all its cipher letters carry a solution of the period in the margin, or have a clear copy on another leaf. These thirteen do not: we have found no copy of them. Eleven are from Cardinal Pascual de Aragón to his brother Don Pedro; the other two passed between the cardinal and the Duke of Segorbe.

- **December 1675 to March 1676.** The fear that Valenzuela, the Queen Mother's favourite, may return. What Medinaceli will do. Whom the King should marry.
- **March 1677.** Don Juan José de Austria now governs. The Queen Mother is at Aranjuez, is about to enter Toledo, and will not see where she has been left. The cardinal complains that he is used “as a courier” and does not want to go to Aragon with the King.

## What is checked and what is not

- **Checked.** The key was closed earlier, with other leaves of the volume, and no value has been changed here (a second sign for “que”, `44`, has been added). What it gives looks like Spanish: on a measure made with *Don Quixote*, these letters score −2.16 and *Don Quixote* itself −2.08. The best of 1,000 shuffled keys stays at −3.44 (`analisis/control_trece_cartas.py`).
- **Checked, word by word.** Of 1,554 words, 1,379 (88.7%) come whole from the signs, with nothing supplied or corrected. The fold cuts most of the others; 39 have a doubtful sign. They can be seen in the [strict reading](analisis/lectura_estricta_trece.md), in the spelling of the cipher.
- **Inferred.** What stands in square brackets [ ] is hidden by the fold of the volume and completed from the sense. “(?)” marks an uncertain reading; “[…]”, what we could not complete.
- **Checked with a second copy.** The signs were copied again, without seeing the first copy, the key or the reading. The two copies give the same sign in 4,035 of 4,228 places (95.4%). Where they do not, we went back to the photo at higher magnification.
- **Inferred.** The numbers 96, 291, 296, 299, 361, 396, 441, 616, 621 and perhaps 916 (its shape is doubtful) mean nothing, like other three-figure numbers already known.
- **With a limit.** `ga` and `ya` (na, la), `ge` and `ye` (ne, le), and `go` and `yo` (no, lo) look very much alike in this hand. The second copy, made from the shape alone, chooses the same letter 270 times out of 294.
- **NOT VERIFIED.** The second copies were made by automatic readers (separate Claude sessions), not by a person. Where the two copies differed, the decision was taken by someone who already knew the key. There is no copy of the period to compare with.
- **Not done.** The parts in clear have been copied only in part: they are in italics, and sometimes summarised. The postscripts are almost all uncopied.

**Earlier readings.** For **f. 660r** there was already an almost complete one: Cyphersolver published it on 27 December 2026, made with our key ([reading 3](https://github.com/dbourdeau/cyphersolver/blob/main/targets/aragon1676/medellin_reading_3.md), for Brice Dudout). Ours agrees with it and adds what was left open there. Of the other twelve we have found no earlier reading. We have not been able to consult Estenaga's biography of the cardinal or Maura's books, which might quote some of them.

The translation follows our modernised Spanish text. Below each letter, folded, is what the key gives, line by line.

## 1. The cardinal to Don Pedro · Toledo, 28 December 1675 (ff. 79r-81r)

**Valenzuela, Monterrey and the King's "slavery".**

*[In clear: the Prior's letter and the parishes; the Prior must appeal]* to the vice-chancellor, who was the one with a duty to favour him. *[In clear: he is comforted by what Don Esteban Carrillo says.]*

[…] How right Your Excellency is in what you [s]ay of Monterrey: he is very badly advised, unless he thinks he must be afraid [of] Valenzuela and has to satis[fy] him […] for everything is so out of order that there is no use in reasoning. I shall send Your Excellency the copy of what I answer the K[ing (?)] on the request; although he will not read [it], I do my duty. They hold the King in strange slavery, and the one who will end up so, Medinaceli. And indeed Your Excellency is witty about Astorga. The truth is that he does seem to have justice on his side, since acting badly is how one gets on; *and what astonishes me,* the calm of those who act like this; for Don Diego de Velasco sent off a courier, something must have happened in the Council, and Your Excellency must have been missed there. *But he will laugh, because Your Excellency, from what I see in everyone (?),* if he were to worry, I do not know where we should end up. Valenzuela will stay. And in my view *[in clear: he praises the papers Don Pedro collects],* which did not seem to me any great thing. They bring me into the dance in one of the verses, in which it calls (?) lord Don Juan *[goes on in clear].*

*Postscript in his own hand: I send Your Excellency what* Medellín *writes to me [and what (?)] I answered him; I am very sorry for what Your Excellency tells me* […]

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 2. The cardinal to Don Pedro · Ventosilla, 1 February 1676 (ff. 169r-170v)

**Fear that Valenzuela may return; the Council of War.**

*I confess to Your Excellency* that it has grieved me that you could think I judged that the Duke of Medinaceli was moving you to anything that did not come from himself; for whoever knows Your Excellency, how could they (?) in the present times [per]suade themselves of anything else? For […] I know myself, and what Your Excellency h[as] to overlook in me for the honour [you] do [me]; and so I find how unfit I am for anything. And Your Excellency will see for yourself how little everything has changed in [sub]stance, and in the state [of t]hat business you will find how much it is to be feared that Valenzuela may return, and the strange maxims of the […]. The artillery, I am well aware, will be in the care of Your Excellency's zeal, and […] what is squandered in arm[s (?) …]. In the armies and everywhere Your Excellency will find great pity; but in your hands there will be far less of it. And it is very like Your Excellency to take the trouble of going to the Council of War, for that will put an end to the usual tales.

*Postscript in his own hand, copied in part: … what Your Excellency does not believe of me.* [Mede]llín *tells me nothing, except that he is* [with]drawn.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 3. The cardinal to Don Pedro · Ventosilla, 5 (?) February 1676 (ff. 171r-172r)

**Whom the King should marry.**

*How worthy of Your Excellency's understanding and prudence was* what you said to Medinaceli! He must be in great fear. And look, Your Excellency, with as much as God gave you, even if you achieve no more than marrying the King to the Bavarian lady, whose qualities are such, you do God a great service. In my opinion […] put aside the folly both of the archduchess and of the Queen's sister, and let them suffer what the King [has] found out, that […] attend for every reason [to] marrying him to someone he will be happy with, and not to someone he may loathe. And be assured, Your Excellency, that a great remedy is needed in the crown loans, because what they cost the King is beyond belief. And I put myself at Your Excellency's feet for the favour [you did] me in what you said. He is remarkable, and one can tell from everything how that business goes with neither feet nor head. And a fine widening of the conscience it is in Alburquerque and the Admiral to want to bring Valenzuela back.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 4. The cardinal to Don Pedro · Toledo, 10 February 1676 (ff. 179r-180r)

**The Bishop of Girona; Osuna wants to be lord high steward.**

*I can assure Your Excellency that the letter the Bishop of Girona sends you has grieved me much,* and it is a very strange thing that in such a calamity Medinaceli should press those poor men; *[in clear: God will repay Don Pedro for the comfort of what he wrote to the Bishop]. When I see* Osuna a claimant to the post of lord high steward, and remember what Medellín told us, I turn to thinking of the good spirit [with] which he will ask for it. Certainly what is happening is past saving. Quirós helps himself mightily; and it is certain, as Your Excellency would […] these things when you were amusing yourself in [the] garden.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 5. The cardinal to Don Pedro · Toledo, 16 February 1676 (ff. 182r-183r)

**Medinaceli, Valenzuela and a paper from Don Juan.**

The Lerma lady has gone, which undeceives one more each day; and let Your Excellency note what the councils are like and how much store was set by them, since God has allowed what you tell me [of] Medinaceli. With all that falls on him, it is not enough for him to lead a life with less anxiety than the one he goes through with him. The business of Valenzuela is a r[idic]ulous thing, scandalising [the] world, and quite impr[ope]r it is; and I do not know what fruit can come of his wife governing (?) [the] royal woods. What Your Excellency tells me of the wedding [of the] daughter of Don Luis Ponc[e] was n[ew]s to me. *[In clear: Many papers with which Your Excellency has favoured me … and I should hold it no less a miracle that]* the letters of Monterón (?) should reach [the K]ing and sway him, and the paper of lord Don Juan, with a cover address […], have come by this post; and I should not have thought this was the time for it, when the world knows what has happened, for nothing could improve on the expectation in which lord Don Juan was left.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 6. The cardinal to Don Pedro · La Puente, 22 March 1676 (ff. 185r-186r)

**The artillery, Italy and Alburquerque.**

I do believe Your Excellency's zeal […] will work on the artillery. I hope they help […] so that you manage to give a shape to what I have always thought had none. And the news [from] Italy, little comfort […]; if we do not help ourselves, how many there will be who wish that Albur[quer]que may not live waiting for his ambition to be fulfilled, rather than for disillusion; and in [th]ese times, sir, when […] reason is not the measure, one may always fear falling into something worse.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 7. The cardinal to Don Pedro · Aranjuez, March 1677 (the day is lost in the fold) (ff. 587r-587v)

**The Queen Mother will not see how she stands.**

*[In clear: he found the Queen with a migraine, has not seen her, and wanted the dispatch to go,]* for she does not seem to realise that her son will not want such frequent correspondence, and to have to write a letter every day; and it is a pity that she does not see the state she is in. And I assure Your Excellency that it is a great hardship to deal with these ladies.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 8. The cardinal to Don Pedro · Aranjuez, 5 (?) March 1677 (ff. 588r-589r)

**The Queen Mother does not want to leave Aranjuez.**

[I assure Your Excellency] that God knows what goes on here, and now I am fighting to have a day set for leaving; *and the household matters of the Queen's house, which give me trouble enough.* And the lady-in-waiting thinks she is going to rise again from here; *and having sent Don Pedro de Porras and Dr Fariñas to the Alcázar to see the ladies' lodgings, one says one thing and the other another, from what I have heard.* And the Queen has little wish to leave here, *and I do not know what […]* she wants to wait for the answer brought by her courier. What they spend here is considerable, and I think the Queen does not see the state she is in, [nor do] many of those who are with her. *I was much astonished by what Your Excellency tells me [of]* Don Agustín Espínola, and truly I do not know what can have caused it, when it is known how measured he is and that he has kept himself safe; but I confess to Your Excellency that in the gossip [that m]ust be going round they will all be mixed up. *I do believe he will want* to send Montesarcho off; for Your Excellency sees in what dealings he came with His Highness, and how old is the thing that Montesarcho did. *Humanes will be well pleased, and Don Diego de Portugal, who* I never thought would go off this way.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 9. The cardinal to Don Pedro · Aranjuez, 22 (?) March 1677 (ff. 614r-615r)

**Don Juan and the journey to Aragon.**

*I give Your Excellency endless thanks for the* news that lord Don Juan kept my letter, which I could always have promised myself, because I never believed that the Duke of Medina would have said a word except by order of His Highness's man, for I have known him to be very strict in never going beyond that will. I do not know how lord Don Juan will find a way out of all that he is told, and that with justice. *I assure Your Excellency that* I do not understand these things, and that I do not know with whom His Highness takes counsel. And in the journey to Aragon, from what Medinaceli hints, he must want me only so that I go on to […]; in any case one suffers. And I remember what Your Excellency told me would happen to me in Madrid; and for that reason I have always cared little for the Court.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 10. The cardinal to Don Pedro · Villasequilla, 25 March 1677 (ff. 656r-657r)

**How the Queen Mother and the cardinal himself are treated.**

It is a strange thing how the Queen is treated, and with how little regard for her dignity; and as for me, to insult me, for the fine little words of lord Don Juan are meant to reduce me to doing nothing. And truly the Queen would move Your Excellency to pity, for what she has within I do not know, but outwardly there is no poor woman more worn out, and as she was telling me today, they could have called me on any of the many days I have been in Aranjuez, and now they want me to fail her, when she needs my help to put her affairs in order and to enter Toledo with some dignity. I send Your Excellency a copy of what Eguía writes to me, and my answer; and lord Don Juan too, the same about Medinaceli, and let Your Excellency be persuaded that he has passed it all on to His Highness. If these answers pleased Your Excellency as those others did, it would be a great comfort to me. And that is a fine business of Medina Sidonia's: it is all patching up; and believe me, Your Excellency, there is no one to trust.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 11. The cardinal to Don Pedro · Toledo, 27 (?) March 1677 (ff. 675r-675v)

**"Using me as a courier": the cardinal does not want to go to Aragon.**

*From the two letters whose copies I send, Your Excellency will see what there is to say;* and if they seem right to you, they will be my greatest comfort. Lord Don Juan treats me as Your Excellency may imagine, and it will be impossible for me to hold on with him. And look, Your Excellency, whether I meddled in the Queen's affairs or he put me in them; and how he does not even want to let me act, and uses me as a courier. And what a funny thing it is to think that I should go on to Aragon, all the more knowing what one has in lord Don Juan. *I should wish Your Excellency to be recovered…*

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 12. The cardinal to the Duke of Segorbe · No date; March 1677 (inferred from its place in the volume) (f. 658r)

**Everyone is already talking about the journey.**

I see what Your Excellency tells me about the journey, and I do not know that anything could be more public, because from the least to the greatest there is no one who does not know it. What is happening to me I write to Eguía, and since Your Excellency will hear of it, I do not repeat it. I do not know what employment they may want to give me, and when I hear it I shall think about it, because what I wish to understand is how I am treated, and not what is wanted of me.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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

## 13. The Duke of Segorbe to the cardinal · No date; March 1677 (inferred from its place in the volume) (f. 660r)

**The duke tells what he knows of the journey to Aragon. Read in part on the 27th; now in full.**

What I can answer Your Eminence about the journey to Aragon is that, as soon as I heard it spoken of, I told Your Eminence of it in the way that the silence of that time allowed me, adding that I had understood that Your Eminence would be one of those to go on it. Today it is not public, although there is an order to start getting ready what concerns the servants. I am persuaded that it will not be made public until Your Eminence is here, and for that reason they press Your Eminence to come, even if only for three or four days.

<details><summary>What the key gives, line by line (in Spanish)</summary>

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
