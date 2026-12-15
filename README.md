# Interpretabilidad de modelos: ingreso laboral en Puno (ENAHO 2025)

Proyecto del curso de Ciencia de Datos (VIII semestre), Facultad de Ingeniería Estadística e Informática, Universidad Nacional del Altiplano – Puno.

**Autora:** Beatriz Umiña Machaca

## Problema
¿Qué factores explican el ingreso laboral mensual de los ocupados de la región Puno, y qué tan bien podemos interpretar lo que aprende un modelo de machine learning?

## Datos
- ENAHO 2025, módulo 500 (Empleo e Ingresos), INEI.
- Ocupados de Puno con ingreso reportado: 1043 (de 1714 ocupados).
- Objetivo: `log(ingreso_mensual)`, con `ingreso_mensual = (I524A1 o I530A) / 12`.
- Detalle de variables en `docs/diccionario_variables.md`.

## Resultados
| Modelo | R² validación cruzada | R² prueba | RMSE | MAE |
|---|---|---|---|---|
| Regresión lineal | 0.454 | 0.338 | 1.191 | 0.801 |
| Random Forest | 0.479 | 0.326 | 1.201 | 0.781 |
| XGBoost | 0.531 | 0.358 | 1.173 | 0.738 |

RMSE y MAE están en escala logarítmica.

- XGBoost predice mejor, aunque su R² en prueba es menor que en validación cruzada.
- En XGBoost pesan más la categoría ocupacional, las horas trabajadas y el nivel educativo.
- SHAP: vivir en área rural y ser mujer tienden a reducir el ingreso predicho.
- La identidad étnica casi no aporta a la predicción en este modelo.

## Limitaciones
- Las explicaciones describen lo que aprendió el modelo; no demuestran causalidad.
- Muchos independientes agropecuarios no tienen ingreso en el módulo 500 y quedan fuera, así que el campo está subrepresentado.
- Los trabajadores familiares no remunerados no entran por no tener ingreso.
- La partición no agrupa a las personas por hogar ni conglomerado.

## Cómo reproducir
1. `git clone https://github.com/beatriz575/interpretabilidad-enaho-puno.git`
2. `pip install -r requirements.txt`
3. Descargar el módulo 500 de la ENAHO 2025 (microdatos del INEI) y colocar `Enaho01a-2025-500.csv` en `data/raw/`.
4. Ejecutar en orden:

        python src/01_extraer_puno.py
        python src/02_limpiar_datos.py
        python src/03_exploracion.py
        python src/04_modelos.py
        python src/05_interpretacion_global.py
        python src/06_shap.py

Los gráficos y tablas quedan en `resultados/`.
