# Fase 1 — Obtención de datos (scraping)

> **Nota para la IA que guíe esta fase:** ver "Instrucciones para la IA"
> en `ROADMAP.md` para el contrato pedagógico completo. Foco de esta
> fase: que Juan diferencie "pedir un HTML" de "parsearlo" — es habitual
> confundir por qué `read_html()` devuelve una lista de tablas, o no
> entender por qué el rate limiting importa aunque el request individual
> "funcione". Recuérdale también fijar `jugador_id` (ver "Contrato de
> datos" en `ROADMAP.md`) desde esta fase — si lo deja para después, el
> `merge` de la Fase 2 se complica innecesariamente.

## Objetivo
Entender de dónde salen los datos antes de automatizar nada. Vas a traer
estadísticas reales de partidos (goles, asistencias, minutos, tarjetas)
desde una fuente pública.

## Fuente investigada: futbolfantasy.com
Verificado a mano (fetch directo, no de memoria):
- `robots.txt` es permisivo — sin `Disallow` en `/laliga/*` ni `/analytics/*`.
- Dos tipos de página, ambas HTML renderizado en servidor (sin JS/JSON
  escondido, así que `pandas.read_html()` o BeautifulSoup deberían bastar,
  sin necesidad de Selenium):
  - `/laliga/estadisticas/jugador/{año}/todos/total` → stats crudas por
    jugador y temporada (goles, tarjetas, paradas, despejes, minutos...).
    Disponible desde **2012/13** (`año=2013`) hasta la actual.
  - `/laliga/puntos/{año}/{jornada}` → puntos por jugador de esa jornada,
    con el desglose (goles, portería a cero, tarjetas...) ya embebido en
    el HTML de cada fila.
- **Ojo con el sistema de puntuación**: esta página tiene varias pestañas
  (Comunio, Biwenger, Futmondo, Picas, Fantasy Marca...). El sistema
  **"LaLiga Fantasy" oficial solo existe como pestaña desde la temporada
  2022/23 (`año=2023`) en adelante** — confirmado que en 2021/22 y antes
  NO aparece esa opción, solo los otros sistemas. Esto cambia cómo se
  reparten las Fases 1/3 (ver más abajo y `ROADMAP.md`).

## Conceptos a investigar
- Qué es una request HTTP (`requests.get`)
- `pandas.read_html()` — lee tablas HTML directo a DataFrame, sin
  BeautifulSoup, ideal para tablas de stats como estas
- Headers / User-Agent (algunos sitios bloquean requests sin esto)
- Rate limiting: por qué no puedes pedir 500 páginas seguidas sin pausas
  (`time.sleep`)
- Guardar datos crudos (`to_csv`) versionados por temporada/jornada

## TODO
- [ ] Instalar `requests` y `lxml` (o `html5lib`) en el `.venv`.
- [ ] Antes de escribir código: abre en el navegador una página de cada
      tipo (`/laliga/estadisticas/jugador/{año}/...` y
      `/laliga/puntos/{año}/{jornada}`) e inspecciona la tabla real —
      confirma tú mismo la estructura, no te fíes solo de esta nota.
- [ ] Crear `stats_scraper.py`: función que reciba año + (opcional)
      jornada, y devuelva un DataFrame con las stats crudas de esa página.
- [ ] Crear `points_scraper.py`: función que reciba año + jornada +
      sistema ("laliga-fantasy" u otro) y devuelva puntos + desglose por
      jugador.
- [ ] Probar cada función contra UNA sola jornada/temporada primero, no
      un bucle sobre todo el histórico — valida que las columnas son las
      que esperas.
- [ ] Guardar el resultado en `data/raw/<temporada>_<jornada>.csv`.
- [ ] Añadir `time.sleep()` entre requests si vas a iterar sobre varias
      jornadas/temporadas.

## Pistas
- `read_html()` devuelve una LISTA de DataFrames (una por tabla), tienes
  que encontrar el índice correcto.
- Si `read_html` falla o devuelve columnas raras (multi-índice), es normal
  en tablas de stats deportivas — investiga `df.columns` y
  `droplevel()`/`get_level_values()`.
- El desglose de puntos en `/laliga/puntos/...` viene como texto dentro
  de la fila (tipo "1 Goles 7 p"), no como columnas limpias — puede que
  necesites regex o parseo de texto además de `read_html`.
- No hagas scraping agresivo: cachea localmente lo que ya descargaste
  (si el CSV ya existe en `data/raw/`, no lo vuelvas a pedir).

## Cuándo pasar a la Fase 2
Cuando tengas en `data/raw/` un CSV real, con stats de varios jugadores
de al menos una jornada, cargable sin errores con `pd.read_csv`.
