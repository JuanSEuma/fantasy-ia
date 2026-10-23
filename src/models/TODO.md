# Fases 4, 5 y 6 — Modelado

> **Nota para la IA que guíe esta fase:** ver "Instrucciones para la IA"
> en `ROADMAP.md` para el contrato pedagógico completo. Esta es la parte
> más sensible a que la IA "resuelva por él" — resiste especialmente la
> tentación de decirle qué features usar o qué hiperparámetros poner.
> Haz que compare siempre contra su propio baseline (Parte 1) antes de
> aceptar que un modelo más complejo "mejoró" algo.

Se divide en 3 partes progresivas. No saltes directo a la parte 2.

---

## Parte 1 (Fase 4) — Fundamentos de ML con regresión simple

### Objetivo
Entender qué es "entrenar un modelo" sin magia ni cajas negras grandes.

### Conceptos a investigar
- Train / test split — y por qué en series temporales **no puede ser
  aleatorio** (`train_test_split` de sklearn con `shuffle=True` es un
  error aquí): tienes que partir por fecha, entrenar con jornadas viejas
  y evaluar con jornadas nuevas.
- Overfitting: qué es, cómo se ve (error de entrenamiento bajo, error de
  test alto)
- Métricas de regresión: MAE (error absoluto medio) y RMSE — qué mide
  cada una y por qué RMSE penaliza más los errores grandes
- `sklearn.linear_model.LinearRegression`

### TODO
- [ ] Con tu DataFrame de `data/proxy_labels/` + features de la Fase 2,
      separa entrenamiento (jornadas 1-N) y test (últimas jornadas).
- [ ] Entrena una `LinearRegression` con 2-3 features simples (media de
      goles a 5 jornadas, minutos jugados) prediciendo `puntos_estimados`.
- [ ] Calcula MAE y RMSE en test. Anota el número — es tu baseline.
- [ ] Grafica predicción vs. real (un scatter simple) para un jugador.

### Pista
Si tu baseline (predecir simplemente "la media histórica del jugador")
tiene un MAE parecido a tu regresión lineal, tu modelo no está aportando
nada todavía — es una comparación que vale la pena hacer siempre.

---

## Parte 2 (Fase 5) — Gradient boosting (LightGBM)

### Objetivo
El estándar real para datos tabulares como este.

### Conceptos a investigar
- Qué es gradient boosting (a alto nivel: muchos árboles pequeños que
  corrigen el error de los anteriores)
- `TimeSeriesSplit` de sklearn (validación cruzada respetando el orden
  temporal)
- Feature importance — qué variables está usando más el modelo
- Overfitting con árboles: `num_leaves`, `max_depth`, `n_estimators`

### TODO
- [ ] Instala `lightgbm`.
- [ ] `pretrain.py`: entrena con TODAS las features de la Fase 2 (no solo
      2-3) usando `TimeSeriesSplit`.
- [ ] Compara MAE/RMSE contra tu baseline de la Parte 1.
- [ ] Imprime feature importance — ¿tiene sentido lo que el modelo
      considera importante? Si "tarjetas amarillas" pesa más que "goles"
      para un delantero, sospecha.

---

## Parte 3 (Fase 6) — Fine-tuning con datos reales

### Objetivo
Calibrar el modelo (pre-entrenado con proxy_labels de temporadas
pre-2022/23) usando los puntos reales de `data/real_labels/`, que ahora
cubre varias temporadas (2022/23 en adelante, no solo la actual — ver
`src/scraping/TODO.md`). Al tener varias temporadas reales, puedes usar
las primeras para fine-tuning y dejar la más reciente como test, en vez
de depender solo de las jornadas ya jugadas de la temporada en curso.

### TODO
- [ ] `finetune.py`: reentrena (o ajusta) el modelo de la Parte 2 usando
      `data/real_labels/` como target, partiendo de los pesos/features
      ya aprendidos.
- [ ] Compara el error del modelo pre-entrenado vs. el fine-tuneado sobre
      las mismas jornadas reales — el fine-tuneado debería ganar.
- [ ] `predict_player.py`: función final que, dado un jugador y una
      jornada futura, devuelve puntos esperados.

## Cuándo pasar a la Fase 7
Cuando `predict_player.py` te dé un número de puntos esperados para un
jugador cualquiera, y ese número te resulte razonable a ojo (no 200 ni
-50).
