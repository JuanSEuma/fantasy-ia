# Fase 3 — Fórmula de puntuación (proxy labels)

> **Nota para la IA que guíe esta fase:** ver "Instrucciones para la IA"
> en `ROADMAP.md` para el contrato pedagógico completo. Foco de esta
> fase: es la primera vez en el proyecto que Juan separa lógica
> (`fantasy_rules.py`) de configuración (`scoring_rules.yaml`) — resiste
> la tentación de decirle los valores exactos de la fórmula, esa
> investigación forma parte del ejercicio (ver `configs/TODO.md`).

## Objetivo
Para temporadas **anteriores a 2022/23** no hay puntos oficiales de
LaLiga Fantasy en futbolfantasy.com (ver hallazgo en
`src/scraping/TODO.md`) — solo stats crudas. Para esas temporadas, los
reconstruimos aplicando la fórmula pública de puntuación sobre las stats
que ya scrapeaste en la Fase 1 con `stats_scraper.py`.

Para 2022/23 en adelante, ya tienes los puntos reales directos con
`points_scraper.py` — no necesitas esta fórmula para esos años, pero
te sirve para **verificar tu implementación**: aplícala a una jornada
de una temporada reciente y compara tu resultado contra el punto real
scrapeado. Si coinciden, tu fórmula está bien y puedes confiar en ella
para las temporadas antiguas donde no hay forma de verificar contra
un dato real.

## Conceptos a investigar
- Vectorización: por qué `np.select()` o `np.where()` es mejor que un
  `for` fila por fila o incluso que `.apply()`
- Funciones puras (misma entrada → misma salida, sin efectos secundarios)
- Diccionarios/mapas de configuración separados del código (por eso
  `configs/scoring_rules.yaml` es un archivo aparte, ver su propio TODO)

## TODO
- [ ] Anota en `configs/scoring_rules.yaml` la tabla de puntos por
      posición (portero, defensa, centrocampista, delantero) y las
      penalizaciones (tarjetas, goles en propia, etc.) — investígala tú,
      está documentada públicamente por LaLiga Fantasy/Relevo.
- [ ] `fantasy_rules.py`: función que reciba una fila (o DataFrame
      completo) de stats crudas + posición del jugador, y devuelva los
      puntos según la tabla cargada del yaml.
- [ ] Empieza solo con lo universal: goles, asistencias, minutos jugados,
      tarjetas, portería a cero. Deja para después las métricas más
      finas tipo "recuperaciones" o "despejes" si tu fuente de datos no
      las tiene — anota esa limitación como comentario.
- [ ] Aplica la función a todo tu DataFrame de la Fase 1-2 y guarda el
      resultado en `data/proxy_labels/`.

## Pistas
- Carga el yaml con `pyyaml` (`pip install pyyaml`), no hardcodees los
  números en el `.py` — así cuando cambie la fórmula de una temporada a
  otra, solo tocas el yaml.
- Compara mentalmente 2-3 jugadores conocidos: si un delantero que metió
  3 goles en una jornada te da menos puntos que un defensa sin goles,
  algo está mal en tu función antes de seguir.

## Cuándo pasar a la Fase 4
Cuando tengas `data/proxy_labels/` con una columna `puntos_estimados`
por jugador y jornada (temporadas pre-2022/23), y hayas verificado tu
fórmula contra puntos reales de `data/real_labels/` en 2-3 jornadas
de una temporada reciente.
