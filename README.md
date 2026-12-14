# Interpretabilidad de modelos: ingreso laboral en Puno (ENAHO 2025)

Proyecto del curso de Ciencia de Datos (VIII semestre), Facultad de Ingeniería Estadística e Informática, Universidad Nacional del Altiplano – Puno.

**Autora:** Beatriz Umiña Machaca

## Problema

¿Qué factores explican el ingreso laboral mensual de los ocupados de la región Puno, y qué tan bien podemos interpretar lo que aprende un modelo de machine learning?

## Datos

- Fuente: Encuesta Nacional de Hogares (ENAHO) 2025, **módulo 500 (Empleo e Ingresos)**, INEI.
- Población de estudio: personas ocupadas de Puno (`OCU500 == 1`, `UBIGEO` que empieza con 21) con ingreso reportado.
- Variable objetivo: `ingreso_mensual = (I524A1 + I530A) / 12`. Las variables `I524A1` e `I530A` están imputadas, deflactadas y anualizadas, por eso se dividen entre 12. Se modela `log(ingreso_mensual)`.
- Variables explicativas candidatas: sexo (`P207`), edad (`P208A`), nivel educativo (`P301A`), estado civil (`P209`), categoría ocupacional (`P507`), registro en SUNAT (`P510A1`), horas trabajadas (`I513T`), años en la ocupación (`P513A1`), estrato (`ESTRATO`) y autoidentificación étnica (`P558C`).

## Método

1. Modelo de referencia: regresión lineal.
2. Modelos no lineales: Random Forest y XGBoost.
3. Interpretabilidad: coeficientes, importancia por permutación, gráficos de dependencia parcial (PDP) y valores SHAP.
4. Comparación de modelos con validación cruzada.

## Cómo reproducir

1. Clonar el repositorio:
   `git clone https://github.com/beatriz575/interpretabilidad-enaho-puno.git`
2. Instalar las dependencias:
   `pip install -r requirements.txt`
3. Descargar el módulo 500 de la ENAHO 2025 desde la página de microdatos del INEI y colocar `Enaho01a-2025-500.csv` en `data/raw/`.
4. Ejecutar los notebooks en orden desde la carpeta `notebooks/`.

## Estado del proyecto

En desarrollo. Los resultados se irán agregando por etapas del proceso de ciencia de datos.
