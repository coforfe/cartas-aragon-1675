# Cuatro papeles en cifra del Mss/2043 (hacia 1675): registro de trabajo

Biblioteca Nacional de España, Mss/2043. La lectura está en `lectura_cartas_aragon_1675.md`; la clave y el sistema, en `README.es.md`.

## Idea general

El tomo guarda cartas en cifra del cardenal Pascual de Aragón. Una de ellas lleva la solución de la época al margen: de ahí sale la clave. Se comprueba en otra página y se usa para leer cuatro papeles sueltos.

## Qué hay

| Folios | Qué es | Copia en claro |
|:---:|:---|:---:|
| 28r-28v | Papel 1: respuesta del cardenal al conde de Medellín | 29r |
| 30r-31v | Papel 2: el conde de Medellín al cardenal | 32r-32v |
| 50r-51v | Papel 3: el conde de Medellín al cardenal | 48r |
| 52r-52v | Papel 4: respuesta del cardenal al conde de Medellín | 49r |
| 135v-136r | Carta del cardenal a su hermano: de aquí sale la clave | al margen |
| 136v-137r | Final de esa carta y principio de otra: página apartada | al margen |

## Pruebas

### Prueba 1 · La clave cerrada en una página apartada (2026-12-26)

- **Scripts:** `analisis/tabla_1675.py`, `analisis/prueba_reserva.py`
- **Semilla:** 20280001
- **Orden:** `python3 -I analisis/prueba_reserva.py .`
- **Resultados:** `resultados/prueba1_reserva.json`
- **Predicción sellada:** `resultados/prediccion_1.md`, guardada en el historial antes de copiar los signos de la página

**Antes de mirar.** Al menos el 95 % de los signos con valor y 0,90 de coincidencia con el margen. Por debajo de 0,70, refutada.

**Resultado.** 248 signos, 245 con valor (98,8 %). Coincidencia, 0,9885; 10 de 14 renglones, idénticos. Mil tablas al azar: media 0,244, máxima 0,329. Superada.

**Límite.** Antes de hacer la clave se habían visto unos 45 valores en las notas de Brice Dudout, que usó estas mismas páginas. Los signos los copió el mismo lector que hizo la clave, aunque sin ver el margen.

### Prueba 2 · La tabla del f. 558r en el f. 558v (2026-12-30)

- **Scripts:** `analisis/leer_f558.py`, `analisis/comprobar_f558.py`; tabla, `analisis/tabla_f558_v1.py`.
- **Semilla:** 20285581 (control).
- **Orden:** `python3 -I analisis/comprobar_f558.py .`
- **Resultados:** `resultados/f558_comprobacion_v1.txt`, `f558_lectura_v1.txt`, `f558_decisiones_v1.tsv`.
- **Predicción sellada:** `resultados/f558_prediccion_v1.md`, commit 1fa5eb0, antes de abrir el texto en claro del f. 558v.

**Antes de mirar.** Otra cifra, en una carta de un hermano del cardenal. El f. 558r (112 signos) se comparó con su texto en claro (f. 556r) y dio la tabla. El f. 558v (77 signos) quedó apartado (`resultados/f558_reserva_v1.md`). Pasa con 0,80 de los signos con valor; refutada por debajo de 0,50.

**Resultado.** 72 de 76, 0,947. De los valores vistos en el recto, 62 de 65; de los puestos por la regla de la fila, 10 de 11. Con los valores barajados, 0,024 de media y 0,145 el mejor de 1.000. **Avance.** Los cuatro fallos: `28` por «me», `2` por «e» y dos veces el signo de «que» por «qui». Sin valor, `feg` (r13) y `llo` (v14).

**Límite.** Un solo lector, en el visor. La copia del vuelto se escribió con la tabla ya pensada. El f. 557v se había visto en pequeño; no contiene el pasaje. El texto en claro abrevia algunas palabras («Ex.ª», «Ant.º»), que en la cuenta van resueltas. La clave no es la primera: Brice Dudout había enviado la suya el mismo día, a las 04:55 UTC ([propuesta 5356](https://github.com/dbourdeau/cyphersolver/pull/5356)); la nuestra se envió a las 09:34, sin conocer aquella.

**Otras hojas.** Miradas en el visor las otras cinco piezas en cifra distinta (ff. 34r, 37r-38v, 40r, 41r y 250r): ninguna usa esta tabla.

## Comprobación posterior: los cuatro papeles y sus copias

Los signos de los papeles 1 y 2 se guardaron en el historial antes de leer las copias. Los de los papeles 3 y 4 se copiaron antes de ver las suyas, pero se guardaron a la vez que ellas. Excepción: tres renglones del f. 50v, que faltaban y se copiaron después. No había predicción sellada.

| Papel | Con su copia | Con la mejor copia ajena |
|:---:|:---:|:---:|
| 1 | 0,986 | 0,250 |
| 2 | 0,971 | 0,204 |
| 3 | 0,972 | 0,223 |
| 4 | 0,974 | 0,268 |

La medida es la parte de letras que coinciden en orden, tras igualar b/v/u, i/y y otras variantes de la época. Lo que falta para 1 son sobre todo letras tapadas por el pliegue.

## Segunda tanda (2026-12-27): ff. 72-75, f. 660 e imagen 496

Nueve fotos nuevas (imágenes 74-77, 496 y 662-665), con permiso de la persona usuaria; procedencia en `datos/PROCEDENCIA.md`. Se pidió en Cyphersolver (aviso 4270): mirar los ff. 72, 658 y 660, buscar antes copias en claro, y transcribir de nuevo la imagen 496.

- **Ff. 72r-73v (papel 5).** Carta del conde de Medellín al cardenal, 63 renglones y 953 signos (`resultados/transcripcion_v1_f72_74.txt`), copiados antes de mirar la copia en claro del f. 75r (`resultados/copia_en_claro_f75r.txt`). **Comprobado:** con la tabla v2 sin cambios coincide el 93,7 % de las letras de la copia (`analisis/cotejar_f72_74.py`, `resultados/cotejo_f72_74.json`). Control negativo, la misma lectura frente a las copias de los papeles 1 a 4: 0,21-0,30. No había predicción sellada. Solo se vio antes, en una miniatura, el título del f. 75r.
- **F. 74v.** Cuatro renglones de través, en cifra: «copia de carta del señor conde de Medellín al cardenal mi señor» (comprobado).
- **Ff. 659-661 (papel 6).** **Comprobado:** solo el f. 660r está escrito en cifra. El 659r enseña los mismos signos en los mismos sitios, tenues y sin invertir (calco en el 659v visto al trasluz); el 660v es el 660r al trasluz, invertido. El 660r (`resultados/transcripcion_v1_f660.txt`) es una carta «del señor duque de Sogor[be] al cardenal mi señor», leída en parte y sin copia. En esta mano `ga`/`ya`, `ge`/`ye` y `gi`/`yi` casi no se distinguen: se han elegido por el sentido (inferido) y van marcados.
- **Imagen 496.** 21 renglones, 291 signos (`resultados/transcripcion_v1_img496.txt`). La lectura de la época al lado, en `resultados/margen_img496.txt`. Coincidencia (`analisis/cotejar_img496.py`): f. 493r, 0,90 la nuestra frente a 0,77 la de Cyphersolver, sin el primer renglón, que ellos no transcriben; f. 492v, 0,69 frente a 0,67. Con el primer renglón (lo que guarda `resultados/cotejo_img496.json`): 0,89 frente a 0,74. La de Cyphersolver es la de su `targets/aragon1676/decryption.txt`, leída el 2026-12-27 después de cerrar nuestra transcripción. **Límite:** la columna en claro se veía en los mismos recortes; no es una transcripción ciega.
- **Observación.** En «tuve» y «Cartuja» la clave pide `tu` = tu, y en «duque» `tu` = du. La tabla v2 solo tiene `tu` = du (casilla inferida por la regla de filas). Queda anotado y no se cambia la tabla.

## Tercera tanda (2026-12-29): el tomo entero y las trece cartas sin copia

- **Recorrido.** Imágenes 1 a 687, vistas en el visor de la Biblioteca, sin descargar. **Comprobado:** 135 piezas con cifra; 33 con la solución de la época al margen, 83 con copia en claro en otra hoja, 6 en otras cifras y 13 sin margen ni copia encontrada. La copia se identificó por el comienzo o por el tema, no letra a letra. El cuaderno de descifrados del tomo no trae estas trece.
- **Transcripción.** Un lector, en el visor, conociendo ya la clave (`resultados/trece_cartas_transcripcion_v1.txt`, que no se corrige). Los 28 cambios de los dos repasos están en `resultados/trece_cartas_decisiones.tsv`, con su motivo. En la versión 2 hay 300 renglones y 4.217 signos, 62 de ellos dudosos; el pliegue corta 133 renglones.
- **Control** (`analisis/control_trece_cartas.py`, semilla 20430012, sobre la transcripción v1 y sin los signos dudosos). 4.136 signos. Parecido con el castellano del *Quijote*, por trigramas: la clave, −2,156; la mejor de 1.000 claves barajadas, −3,436 (media, −4,116); el propio *Quijote*, −2,084. Todas las páginas quedan entre −1,84 y −2,59. No llevaba predicción sellada.
- **La lectura contra la clave** (`analisis/trece_cartas.py`). La lectura escrita a mano coincide con lo que da la clave en el 98,4 % de las letras, sin contar la ortografía ni lo que va entre corchetes. Lo que difiere son abreviaturas («D.» por «don») y signos dudosos.
- **Segundo repaso.** Al volver a las fotos cambiaron tres sílabas `yo`/`go`: en el f. 587r, «**no** parece se desengaña que su hijo **no** querrá»; en el 588v, «no sé qué **lo** pueda haber ocasionado». La pista de la forma (ojo cerrado, `ga`, `go`; ojo abierto, `ya`, `yo`) la dio antes Cyphersolver en su lectura 3.
- **Otras deducciones (inferido).** `do` vale «fo», como pedía la fila; Cyphersolver lo había anotado el 27 de diciembre, al revisar el f. 660r (aviso 4392). Los números 291, 296, 361, 396, 616, 621 y quizá 916 no valen nada. El signo `xe`, a final de frase, hace de punto; también esto lo había apuntado Cyphersolver. Van en `analisis/tabla_1675_v3.py`; ningún valor anterior cambia.
- **El f. 660r.** Cyphersolver publicó el 27 de diciembre una lectura casi completa, hecha con nuestra clave (`targets/aragon1676/medellin_reading_3.md`). La vimos después de cerrar la nuestra. Coinciden, salvo una palabra: allí se suponía «publicada» y los signos dan «pública». La nuestra lee además «forma», «ella», «criados» y «días», que allí quedaban abiertas.
- **Corrección del papel 5.** Cyphersolver copió el f. 75v, que nosotros no habíamos mirado: la carta acaba en «obligacion de Juramento». Habíamos leído «obligado con juramento». Corregido en la lectura, con aviso.
- **Lecturas anteriores.** Tres búsquedas en internet no dieron ninguna edición de estas cartas. NO VERIFICADO: la biografía del cardenal de Estenaga y los libros de Maura.

## Cuarta tanda (2026-12-30): segunda copia de los signos de las trece cartas

- **Quién copió.** Cuatro lectores automáticos (sesiones de Claude), en el visor y sin descargar nada. El lector 1 (ff. 182r-183r y 185v-186r) conocía la tabla. Los lectores 2 (las mismas), 3 (ff. 79r-80v, 169r-170v, 171r-172r y 179r-v) y 4 (las siete de 1677) no vieron la tabla, la lectura ni la primera copia. Los lectores 3 y 4 avisaron de que las instrucciones de otro proyecto traen valores de una clave distinta, que no usaron. Sus copias no se corrigen.
- **Acuerdo** (`analisis/comparar_copias_trece.py`, `resultados/copias_trece_acuerdo.txt`). **Comprobado:** la primera copia y las copias a ciegas dan el mismo signo en 4.035 de 4.228 sitios (95,4 %); contando `g` e `y` como una sola forma, 4.059 (96,0 %). Donde las dos ven una sílaba con `g` o con `y`, eligen la misma letra 270 de 294 veces; el lector 2 decía no poder separarlas bien en el f. 182-183 (18 de 31) y los otros dos sí (82 de 84 y 151 de 159).
- **Decisiones.** Las diferencias se miraron en las capturas, con más aumento, por quien ya conocía la clave. Van con su motivo en `resultados/trece_cartas_decisiones.tsv` (129 en total). La versión 2 tiene ahora 304 renglones y 4.260 signos, 42 de ellos dudosos.
- **Tabla v4** (`analisis/tabla_1675_v4.py`, inferido). `44` = que, segundo signo, en cuatro sitios; y sin valor, 96, 299 y 441. `ge~` (ñe), añadido en la v3, ya no se ve en ninguna carta: era una rayita mal copiada en el f. 587r. Ningún valor anterior cambia.
- **Lo que cambia de sentido.** Un renglón entero que faltaba (656r,9), «Toledo» por «todo» (656v,10), «no entiendo» por «yo entiendo» (614v,7), «salida» (614v,4), «palabritas» (656r,4), «cierto» (588v,11), «también» (656v,13) y varias de los ff. 79 a 183.
- **Cuenta estricta.** 1.379 de 1.554 palabras (88,7 %); antes, 1.351 de 1.547 (87,3 %). De las 175 que faltan, 39 llevan un signo dudoso; a casi todas las demás las corta el pliegue, y unas pocas están corregidas («desengañe», sin rayita en la cifra).
- **Límite.** Lectores automáticos, no personas; y el control con claves barajadas sigue hecho sobre la transcripción v1.

## Decisiones

- La tabla v1 no se ha tocado. Lo aprendido después está en `tabla_1675_v2.py`: `9` = m, `278` = V. Em., `cu` = h y también bu, y los números de tres cifras sin valor.
- Dos signos del papel 2 se corrigieron al ampliar la foto, después de ver la copia: 30r,9 (24, no 21) y 31v,2 (`cu` al final).
- **Error de partida:** se eligieron estos papeles creyendo que no tenían solución, porque no la llevan encima ni al margen. Había que mirar antes las hojas vecinas.

## Pendiente

- Revisión por una persona experta.
- Un segundo lector independiente para las trece cartas.
- ~~La cifra de Medellín.~~ Brice Dudout ha enviado una clave para los ff. 33r, 37r-38v, 40r y 41r ([propuesta 5359](https://github.com/dbourdeau/cyphersolver/pull/5359), 30-12-2026). Los ff. 34r y 250r van en la misma cifra, con su texto en claro al pie.
- Repasar el papel 5 con la segunda copia de los signos de Cyphersolver (`medellin_transcription_3.txt`).
- Consultar a Estenaga y a Maura: podrían citar alguna de las trece cartas.
