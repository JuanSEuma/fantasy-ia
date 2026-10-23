# Progreso de la sesión — para retomar en otra terminal/sesión

> Este archivo es un resumen de estado, no reemplaza `ROADMAP.md` ni los
> `TODO.md` de cada fase (esos siguen siendo la referencia de contenido y
> del contrato pedagógico). Bórralo o actualízalo cuando ya no lo necesites.

## Fase 0 — Fundamentos de pandas ✅ COMPLETA

Notebook: `notebooks/00_fundamentos_pandas.ipynb`, dataset:
`data/raw/LaLiga_Matches.csv` (11664 partidos, 1995-96 a 2025-26 parcial).

Hechos los 5 ejercicios:
1. Máximo goleador histórico (local + visitante combinados, `idxmax`).
2. Promedio de goles local vs. visitante por equipo (confirmada la
   "ventaja de local").
3. Los 5 partidos con más goles combinados (`sort_values(by=...)`).
4. Partidos por temporada (`value_counts`) — se detectó que 1995-96 y
   1996-97 tienen 462 partidos (22 equipos esos años) y 2025-26 solo 100
   (temporada en curso, no completa).
5. `SettingWithCopyWarning`: en pandas 3.0.5 (la versión instalada) ya no
   salta este warning porque Copy-on-Write es obligatorio desde esa
   versión — se verificó que `aux = df[condición]` es siempre copia
   independiente. Se dio por entendido el concepto igualmente.

También resuelto en el camino: errata `"Villareal"` vs `"Villarreal"` en
el dataset (dos nombres para el mismo equipo, corregida con `.replace()`
antes de agrupar).

## Fase 1 — Scraping — EN PROGRESO

Entorno: `requests` y `lxml` ya instalados en el `.venv`.

### Investigación ya hecha sobre futbolfantasy.com (verificada con curl + pandas, no de memoria)

**Página de estadísticas** — `futbolfantasy.com/laliga/estadisticas/jugador/{año}/todos/total`
- 1 sola tabla (`id="dtStatsJugador"`), 41 columnas, 728 filas para año=2024.
- Varias columnas no tienen texto en la cabecera `<th>`, solo un `<img>`
  (icono de gol, bota de asistencia, tarjeta...) → `pandas.read_html()`
  las nombra `Unnamed: 3`, `Unnamed: 4`, etc.
- El HTML sí trae el nombre real en el atributo `data-tooltip` de cada
  `<th>` (ej. `data-tooltip="Goles"`, `data-tooltip="Tarjetas amarillas"`)
  — pendiente decidir cómo mapear eso a nombres de columna legibles
  (parsear el HTML crudo en vez de fiarse solo de `read_html`, o
  renombrar a mano con un diccionario posición→nombre).

**Página de puntos** — `futbolfantasy.com/laliga/puntos/{año}/{jornada}`
- 20 tablas (una por equipo) para año=2024, jornada=1.
- Confirmado: la pestaña "LaLiga Fantasy" sí existe para año=2024
  (temporada 2023/24), junto con Comunio/Biwenger/Futmondo.
- El desglose de puntos viene como texto plano con números separados por
  espacio dentro de la fila (no en columnas limpias) — hace falta
  parseo de texto, tal como avisaba `src/scraping/TODO.md`.

### Siguiente paso pendiente
Escribir `stats_scraper.py`: función que reciba un año, haga
`requests.get` con User-Agent, y pase el HTML a `pd.read_html()` (la
tabla que interesa es la única, índice `[0]`). Falta que Juan lo escriba
y pruebe contra un año, y confirme `df.columns`.

## Prompt para continuar en otra sesión/terminal

```
Estoy con el proyecto fantasy-ia (aprendizaje de pandas/ML). Lee
ROADMAP.md (contrato pedagógico: no me des el código, guíame con
pistas/Socrático, sé conciso) y PROGRESO.md (estado real: Fase 0
completa, Fase 1 en progreso con la investigación de las páginas de
futbolfantasy.com ya hecha). Sigamos desde ahí: toca escribir
stats_scraper.py según src/scraping/TODO.md.
```
