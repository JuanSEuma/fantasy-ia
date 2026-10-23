# Fase 7 — Simulador de equipo

> **Nota para la IA que guíe esta fase:** ver "Instrucciones para la IA"
> en `ROADMAP.md` para el contrato pedagógico completo. Foco de esta
> fase: es agregación pandas simple sobre reglas de negocio. El riesgo
> es que Juan se ponga a optimizar ("cuál es el mejor equipo posible
> dado un presupuesto") antes de tener el caso simple funcionando —
> si lo intenta, redirígelo a la Pista de abajo en vez de ayudarle a
> resolver la optimización todavía.

## Objetivo
Pasar de "puntos esperados por jugador" a "puntos esperados de un equipo
completo de 11 (o 15) jugadores", con reglas propias del juego.

## Conceptos a investigar
- Reglas de LaLiga Fantasy: capitán (puntos x2), banquillo, formación
  válida (cuántos defensas/centrocampistas/delanteros mínimo)
- Cómo sumar/agregar una lista de predicciones individuales en pandas
  (`.sum()`, `.apply()` sobre un subconjunto de filas)

## TODO
- [ ] `aggregate_team.py`: función que reciba una lista de IDs de
      jugadores + quién es el capitán, use `predict_player.py` de la
      Fase 6 para cada uno, y devuelva el total del equipo.
- [ ] Añade la validación de formación (ej. no puedes meter 6 defensas
      si el máximo permitido es 5).
- [ ] Prueba con un equipo real que arms tú a mano y revisa si el total
      te resulta creíble.

## Pista
No compliques esto con optimización todavía (ej. "cuál es el mejor
equipo posible dado un presupuesto") — eso sería un problema de
optimización combinatoria aparte, interesante pero para después. Por
ahora: equipo dado → puntuación esperada.

## Cuándo pasar a la Fase 8
Cuando puedas pasarle una lista de 11 jugadores + capitán y te devuelva
un único número de puntos totales esperados.
