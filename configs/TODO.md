# configs/ — reglas de puntuación versionadas

> **Nota para la IA que guíe esta fase:** acompaña a `src/scoring/TODO.md`
> (mismo foco pedagógico: lógica separada de configuración). Recuerda
> que estos yaml son para las temporadas **pre-2022/23** (proxy labels,
> ver `ROADMAP.md` → "Hallazgo clave sobre las fuentes de datos") — el
> ejemplo de abajo usa "2025-26" solo para mostrar la forma del archivo,
> no porque sea la temporada real que va a necesitar.

## Objetivo
Separar los "números que cambian" (pesos de la fórmula de puntos) del
código que los usa.

## TODO
- [ ] Crear `scoring_rules.yaml` con esta forma aproximada (ajusta los
      valores reales que investigues — la fórmula ha cambiado varias
      veces a lo largo de los años, así que investígala para cada
      temporada pre-2022/23 que vayas a usar; esto es solo la estructura):

  ```yaml
  temporada: "2025-26"
  penalizaciones:
    tarjeta_roja_directa: -5
    doble_amarilla: -4
    amarilla: -2
    falta_cometida: -1
    penalti_cometido: -3
    gol_propia: -3
    gol_encajado_por_defensa_portero: -2
  bonificaciones:
    gol_chilena: 1
    penalti_panenka: 1
  por_posicion:
    portero:
      gol: 10
      asistencia: 5
      porteria_cero: 4
    defensa:
      gol: 6
      asistencia: 3
      porteria_cero: 4
    centrocampista:
      gol: 5
      asistencia: 3
    delantero:
      gol: 4
      asistencia: 3
  ```

- [ ] Investiga y reemplaza los valores por los reales (busca "nuevas
      puntuaciones LaLiga Fantasy" de la temporada que te interese).
- [ ] Si en el futuro trabajas con varias temporadas, crea un yaml por
      temporada (`scoring_rules_2024_25.yaml`, etc.) porque la fórmula
      cambia — así tu `fantasy_rules.py` sabe cuál cargar según el año.

## Pista
No hardcodees el nombre del archivo en `fantasy_rules.py` — pásalo como
parámetro, así puedes reusar la misma función para distintas temporadas.
