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

## Decisiones

- La tabla v1 no se ha tocado. Lo aprendido después está en `tabla_1675_v2.py`: `9` = m, `278` = V. Em., `cu` = h y también bu, y los números de tres cifras sin valor.
- Dos signos del papel 2 se corrigieron al ampliar la foto, después de ver la copia: 30r,9 (24, no 21) y 31v,2 (`cu` al final).
- **Error de partida:** se eligieron estos papeles creyendo que no tenían solución, porque no la llevan encima ni al margen. Había que mirar antes las hojas vecinas.

## Pendiente

- Revisión por una persona experta.
- Recorrer el tomo y ver qué cartas en cifra no tienen copia en claro.
