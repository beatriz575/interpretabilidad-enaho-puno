"""Datos, modelos y rutas compartidos por los scripts 03 a 06."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # los gráficos se guardan en resultados/

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from xgboost import XGBRegressor

RAIZ = Path(__file__).resolve().parents[1]
RESULTADOS = RAIZ / "resultados"
RESULTADOS.mkdir(exist_ok=True)

NUMERICAS = ["mujer", "edad", "nivel_educ", "horas_semana", "anios_ocupacion", "area_rural"]
CATEGORICAS = ["estado_civil", "cat_ocupacional", "registro_sunat", "etnia"]
VARIABLES = NUMERICAS + CATEGORICAS
SEMILLA = 42


def cargar():
    df = pd.read_csv(RAIZ / "data" / "processed" / "puno_ocupados_modelo.csv")
    df["peso"] = df["factor_expansion"] / df["factor_expansion"].mean()
    return df


def dividir():
    return train_test_split(cargar(), test_size=0.25, random_state=SEMILLA)


def crear_modelos():
    # La regresión lineal necesita variables dummy; los árboles usan los códigos.
    dummies = ColumnTransformer(
        [("cat", OneHotEncoder(handle_unknown="ignore", drop="first"), CATEGORICAS)],
        remainder="passthrough")
    return {
        "Regresion lineal": Pipeline([("pre", dummies), ("modelo", LinearRegression())]),
        "Random Forest": Pipeline([("modelo", RandomForestRegressor(
            n_estimators=500, min_samples_leaf=10, max_features=0.5,
            random_state=SEMILLA, n_jobs=-1))]),
        "XGBoost": Pipeline([("modelo", XGBRegressor(
            n_estimators=300, max_depth=3, learning_rate=0.03, subsample=0.8,
            colsample_bytree=0.8, random_state=SEMILLA))]),
    }


def entrenar():
    train, test = dividir()
    modelos = crear_modelos()
    for m in modelos.values():
        m.fit(train[VARIABLES], train["log_ingreso"], modelo__sample_weight=train["peso"])
    return modelos, train, test
