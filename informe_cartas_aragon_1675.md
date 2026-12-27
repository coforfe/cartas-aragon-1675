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

## Decisiones

- La tabla v1 no se ha tocado. Lo aprendido después está en `tabla_1675_v2.py`: `9` = m, `278` = V. Em., `cu` = h y también bu, y los números de tres cifras sin valor.
- Dos signos del papel 2 se corrigieron al ampliar la foto, después de ver la copia: 30r,9 (24, no 21) y 31v,2 (`cu` al final).
- **Error de partida:** se eligieron estos papeles creyendo que no tenían solución, porque no la llevan encima ni al margen. Había que mirar antes las hojas vecinas.

## Pendiente

- Revisión por una persona experta.
- Recorrer el tomo y ver qué cartas en cifra no tienen copia en claro.
- Descargar el f. 75v (imagen 78) para cotejar los dos últimos renglones del papel 5, si la persona usuaria lo autoriza.
- Buscar una copia en claro del f. 660r (quizá en el cuaderno «Descifrado de las cartas…», hacia el f. 353, según Cyphersolver; NO VERIFICADO).
