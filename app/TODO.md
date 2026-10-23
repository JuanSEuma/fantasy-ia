# Fase 8 — App / API

> **Nota para la IA que guíe esta fase:** ver "Instrucciones para la IA"
> en `ROADMAP.md` para el contrato pedagógico completo. Foco de esta
> fase: es la de menor densidad de aprendizaje ML/pandas y mayor
> "sensación de producto terminado" — está bien que Juan la haga rápido
> y simple. No fomentes sobre-invertir tiempo aquí a costa de las fases
> anteriores, que son las que realmente enseñan.

## Objetivo
Exponer el modelo para poder meter un equipo y recibir la puntuación
esperada, sin correr scripts sueltos a mano.

## Conceptos a investigar
- Diferencia entre una API (FastAPI) y una app con interfaz visual
  (Streamlit) — para un proyecto personal, Streamlit es más rápido de
  armar; FastAPI es más "profesional" si luego quieres que otra app la
  consuma.
- Endpoints REST básicos (si eliges FastAPI): `GET`, `POST`, request
  body con Pydantic.

## TODO
- [ ] Elige FastAPI o Streamlit (si no tienes preferencia, empieza con
      Streamlit: menos código para ver resultado visual rápido).
- [ ] Un único endpoint/pantalla: input = lista de jugadores + capitán,
      output = puntos esperados por jugador + total, usando
      `team_simulator/aggregate_team.py` de la Fase 7.
- [ ] Instala lo que elijas en el `.venv` (`fastapi` + `uvicorn`, o
      `streamlit`) y agrégalo a un `requirements.txt` en la raíz.

## Cuándo lo das por "terminado" (v1)
Cuando puedas escribir un equipo desde la interfaz (o un `curl`/Postman
si es API) y ver un número de vuelta, sin tocar código a mano cada vez.
