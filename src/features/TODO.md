# Fase 2 — Feature engineering (el corazón del proyecto)

> **Nota para la IA que guíe esta fase:** ver "Instrucciones para la IA"
> en `ROADMAP.md` para el contrato pedagógico completo. Foco de esta
> fase: el data leakage es invisible hasta que se evalúa un modelo (Fase
> 4+). Haz que Juan verifique su rolling **a mano, ahora**, en vez de
> esperar a sospechar por un error de modelo demasiado bueno más
> adelante — para entonces cuesta mucho más encontrar el fallo. Usa
> `jugador_id`, `temporada` y `jornada` (ver "Contrato de datos" en
> `ROADMAP.md`) como claves de `merge`, no el nombre del jugador.

## Objetivo
Convertir el histórico crudo de un jugador en features que resuman su
"forma": una versión de largo plazo (20 jornadas) y una de corto plazo
(5 jornadas). Trabaja sobre las stats crudas de `stats_scraper.py`
(Fase 1) — el objetivo aquí es la forma del jugador, no sus puntos.
Convertir el histórico crudo de un jugador en features que resuman su
"forma": una versión de largo plazo (20 jornadas) y una de corto plazo
(5 jornadas).

## Conceptos a investigar
- `groupby()` combinado con `.rolling(window=N)`
- `.shift(1)` — por qué lo necesitas (ver "regla de oro" en el ROADMAP)
- Medias móviles simples vs. ponderadas (¿un gol hace 3 jornadas pesa
  igual que uno la jornada pasada?)
- `.transform()` vs `.apply()` en groupby (diferencia de rendimiento y
  cuándo usar cada uno)
- Cómo traer datos del rival de esta jornada (dificultad del rival,
  local/visitante) vía otro `merge`

## TODO
- [ ] `long_term_form.py`: por jugador, media móvil de goles / asistencias
      / minutos / tarjetas de las **últimas 20 jornadas**.
- [ ] `rolling_form.py`: lo mismo pero a **5 jornadas**.
- [ ] En ambos: usa `.shift(1)` antes del rolling para que la jornada N
      no incluya datos de la propia jornada N.
- [ ] `opponent_strength.py`: una feature simple para empezar (ej. puesto
      en la clasificación del rival, o goles encajados promedio del
      rival) y si es local o visitante.
- [ ] Escribe un test manual: elige un jugador y una jornada al azar,
      calcula a mano (o en Excel/notebook) el promedio de las 5 jornadas
      anteriores, y compara contra lo que da tu función.

## Pistas
- Si tu `groupby().rolling()` te devuelve un índice raro (MultiIndex),
  es esperado — investiga `.reset_index()` para aplanar el resultado
  antes de volver a unirlo al DataFrame principal.
- El error más común aquí es el data leakage silencioso: tu modelo
  "funciona sospechosamente bien" es la señal #1 de que te filtró el
  futuro. Si en la Fase 5 tu modelo tiene un error casi perfecto,
  vuelve aquí primero antes de sospechar del modelo.

## Cuándo pasar a la Fase 3
Cuando tengas un DataFrame con, por cada jugador y jornada, sus columnas
de forma a 5 y a 20 jornadas, y hayas verificado a mano al menos un caso.
