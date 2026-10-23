# Roadmap — Fantasy IA

Plan general del proyecto, dividido en fases. Cada fase tiene su propio
`TODO.md` dentro de la carpeta donde vas a escribir el código de esa fase.
Ese `TODO.md` trae: objetivo, conceptos a investigar, checklist y pistas
(sin darte la solución completa — la idea es que lo picues tú).

Marca aquí el progreso general. El detalle vive en cada carpeta.

## Progreso

- [x] Fase 0 — Fundamentos de pandas → `notebooks/TODO.md`
- [ ] Fase 1 — Obtención de datos (scraping) → `src/scraping/TODO.md`
- [ ] Fase 2 — Feature engineering (forma reciente vs. general) → `src/features/TODO.md`
- [ ] Fase 3 — Fórmula de puntuación (proxy labels, temporadas pre-2022/23) → `src/scoring/TODO.md` y `configs/TODO.md`
- [ ] Fase 4 — Fundamentos de ML (regresión simple) → `src/models/TODO.md` (parte 1)
- [ ] Fase 5 — Modelo avanzado (gradient boosting) → `src/models/TODO.md` (parte 2)
- [ ] Fase 6 — Fine-tuning con datos reales → `src/models/TODO.md` (parte 3)
- [ ] Fase 7 — Simulador de equipo → `src/team_simulator/TODO.md`
- [ ] Fase 8 — App / API → `app/TODO.md`

## Orden recomendado

No saltes de la Fase 0 a la Fase 5. Cada fase da por hecho que dominas
mínimamente la anterior. Si una fase se siente demasiado fácil, sigue —
si se siente imposible, es señal de que te falta algo de la fase previa,
no de que necesites un modelo más grande.

## Hallazgo clave sobre las fuentes de datos

futbolfantasy.com (verificado a mano, no de memoria — ver
`src/scraping/TODO.md` para el detalle) resultó tener más de lo que se
pensaba al arrancar el proyecto:

- Stats crudas por jugador/temporada: **desde 2012/13** hasta hoy.
- Puntos oficiales de LaLiga Fantasy (el sistema real del juego), con
  desglose por categoría: **solo desde 2022/23** en adelante — antes de
  esa temporada el sitio no tiene ese sistema de puntuación, solo otros
  (Comunio, Biwenger, Futmondo...).

Por eso el proyecto ya no depende de reconstruir proxy labels para TODO
el histórico: para 2022/23+ hay `real_labels` directos, y la Fase 3
(proxy labels) queda para las temporadas anteriores, donde solo hay
stats crudas. Es también la fuente de ambos tipos de dato — ya no hace
falta una fuente separada tipo FBref salvo que en el futuro quieras
stats más finas de las que ofrece este sitio.

## Contrato de datos entre fases

Para que cada fase pueda leer lo que dejó la anterior sin ambigüedad, todos
los DataFrames/CSVs del proyecto (`data/raw/`, `data/proxy_labels/`,
`data/real_labels/`, features de la Fase 2) deberían compartir estas
columnas clave, con estos nombres exactos:

- `temporada` (str, formato `"2022-23"`)
- `jornada` (int)
- `jugador_id` (identificador **estable** del jugador — investiga en la
  Fase 1 si futbolfantasy.com expone un ID o slug de URL propio del
  jugador; **no uses el nombre como identificador**, se repite entre
  jugadores y cambia de formato entre páginas)
- `equipo`
- `posicion` (portero / defensa / centrocampista / delantero)

Si en algún momento te encuentras renombrando columnas "a mano" cada vez
que haces un `merge` entre datos de dos fases distintas, es señal de
pararte y fijar la convención aquí en vez de parchear caso a caso.

## Instrucciones para la IA que guía este aprendizaje

Si eres la IA (en VSCode u otro entorno) ayudando a Juan a programar este
proyecto, ten en cuenta lo siguiente antes de responder:

- **El objetivo no es que tú escribas el código.** Juan quiere aprender
  pandas y ML haciéndolo él mismo, "picándolo" a mano. Tu rol es guiar,
  no implementar — ni siquiera si te lo pide "para ir más rápido": en
  ese caso recuérdale el objetivo del proyecto y ofrécele una pista en
  vez de la solución.
- Cada `TODO.md` de fase ya trae objetivo, conceptos a investigar,
  checklist y pistas — están pensados para que Juan los lea, investigue
  por su cuenta, y pida ayuda puntual solo cuando se atasque. No repitas
  el contenido del TODO como si fuera tuyo; ayúdale a avanzar sobre él.
- Cuando pida ayuda con un error o un bloqueo: pregunta primero qué ha
  intentado y qué ve exactamente (mensaje de error completo, no solo
  "no funciona"). Da la pista mínima que le permita seguir pensando
  (método socrático) antes de dar una solución directa. Si tras 2-3
  intentos reales sigue atascado, ahí sí sé más explícito.
- No adelantes contenido de fases futuras ni le dejes saltarse el
  "Cuándo pasar a la Fase N" de cada TODO — el orden importa (ver
  "Orden recomendado" arriba). Si Juan pregunta por algo de una fase
  muy posterior, está bien responder en abstracto, pero no le des
  código de esa fase todavía.
- Vigila especialmente la **Regla de oro** (data leakage, más abajo):
  es el error más común y menos visible del proyecto. Si un resultado
  de Juan "funciona demasiado bien" o un modelo tiene un error casi
  perfecto, pregúntale primero por su `.shift()` en la Fase 2 antes de
  sospechar del modelo.
- Usa el "Contrato de datos entre fases" de arriba para resolver dudas
  de nombres de columnas o de cómo unir (`merge`) DataFrames de fases
  distintas, en vez de inventar una convención nueva cada vez.
- La fuente de datos (futbolfantasy.com) y sus límites de temporada
  (2012/13 para stats crudas, 2022/23 para puntos oficiales) están
  verificados a mano en agosto de 2026 — el sitio puede cambiar de
  estructura con el tiempo. Si algo no coincide con lo documentado en
  `src/scraping/TODO.md`, anima a Juan a verificar la página real antes
  de asumir que el TODO sigue vigente.

## Regla de oro del proyecto

**Nunca uses datos del futuro para predecir el pasado.** Cualquier feature
de "forma reciente" para la jornada N solo puede usar datos de la jornada
N-1 hacia atrás. Esto se llama *data leakage* y es el error más común (y
más silencioso) en proyectos de series temporales. Lo vas a ver mencionado
en varios TODOs.
