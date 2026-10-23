# Fase 0 — Fundamentos de pandas

> **Nota para la IA que guíe esta fase:** ver "Instrucciones para la IA"
> en `ROADMAP.md` para el contrato pedagógico completo. Foco de esta
> fase: que Juan se sienta cómodo explorando un DataFrame por su cuenta
> (`df.info()`, `.loc`, `groupby`) *antes* de que se sume la complejidad
> de scraping/features encima. El dataset usado aquí es solo de práctica
> — no tiene por qué ser la fuente real del proyecto (futbolfantasy.com,
> ver `src/scraping/TODO.md`).

## Objetivo
Perder el miedo al DataFrame antes de meterte con scraping o IA.

## Conceptos a investigar
- `pd.Series` vs `pd.DataFrame`
- `read_csv`
- Indexado: `.loc[]`, `.iloc[]`, filtrado booleano (`df[df["goles"] > 0]`)
- `groupby()` + funciones de agregación (`.mean()`, `.sum()`, `.count()`)
- `merge()` / `join()` (cómo combinar dos tablas, ej. jugadores + equipos)
- `sort_values()`, `value_counts()`

## TODO
- [ ] Buscar un dataset de fútbol pequeño en CSV (Kaggle: "La Liga results"
      o similar) y guardarlo en `data/raw/`.
- [ ] Crear `notebooks/00_fundamentos_pandas.ipynb`.
- [ ] Cargar el CSV con `read_csv` y mostrar `df.head()`, `df.info()`,
      `df.describe()`.
- [ ] Responder con código (no a ojo):
  - ¿Qué equipo metió más goles en total?
  - ¿Cuál es el promedio de goles como local vs. como visitante?
  - ¿Cuáles son los 5 partidos con más goles combinados?
  - Si el dataset tiene fechas: ¿cuántos partidos hay por temporada?
- [ ] Provocar un `SettingWithCopyWarning` a propósito (modificando un
      DataFrame filtrado sin `.copy()`) y entender por qué aparece.

## Pistas
- `df.info()` te dice tipos de dato y nulos antes que nada — hazlo siempre
  primero con cualquier dataset nuevo.
- Para "promedio como local vs visitante" necesitas `groupby` sobre la
  columna del equipo local y otro sobre la del visitante, y luego combinar.
- Si algo no sale, no busques la respuesta directo: lee el error completo,
  suele decir exactamente qué tipo de dato esperaba pandas.

## Cuándo pasar a la Fase 1
Cuando puedas responder las 4 preguntas de arriba sin mirar la
documentación de pandas cada dos líneas.
