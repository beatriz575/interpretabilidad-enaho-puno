"""Paso 2 - Limpieza de los datos de Puno y construcción de la variable objetivo.

Entrada : data/processed/enaho2025_mod500_puno.csv  (salida de 01_extraer_puno.py)
Salida  : data/processed/puno_ocupados_modelo.csv

Decisiones de limpieza (ver docs/diccionario_variables.md):
- Se conservan los ocupados (OCU500 == 1) con ingreso reportado.
- I524A1 (dependientes) e I530A (independientes) nunca coinciden en la misma
  persona, por lo que el ingreso se toma de la variable que tenga valor.
- Los ingresos están anualizados: se dividen entre 12 para obtener el mensual.
- P510A1 (registro en SUNAT) tiene vacíos por el flujo del cuestionario;
  los vacíos se codifican como 9 = sin información.
- P558C se agrupa porque algunas categorías tienen muy pocos casos.
"""
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / "data" / "processed" / "enaho2025_mod500_puno.csv"
SALIDA = RAIZ / "data" / "processed" / "puno_ocupados_modelo.csv"

NUMERICAS = [
    "ESTRATO", "OCU500", "P207", "P208A", "P209", "P301A", "P507",
    "P510A1", "P513A1", "P558C", "I513T", "I524A1", "I530A",
]


def main() -> None:
    df = pd.read_csv(ENTRADA, dtype=str)

    # Texto vacío -> valor perdido y conversión a números
    for col in df.columns:
        df[col] = df[col].str.strip().replace("", np.nan)
    df["FAC500A"] = df["FAC500A"].str.replace(",", ".", regex=False).astype(float)
    for col in NUMERICAS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    n_puno = len(df)
    df = df[df["OCU500"] == 1].copy()
    n_ocupados = len(df)

    # Variable objetivo: ingreso mensual (soles)
    ingreso_anual = df["I524A1"].fillna(df["I530A"])
    df["ingreso_mensual"] = ingreso_anual / 12
    df = df[df["ingreso_mensual"] > 0].copy()
    n_modelo = len(df)
    df["log_ingreso"] = np.log(df["ingreso_mensual"])

    # Variables explicativas
    df["mujer"] = (df["P207"] == 2).astype(int)
    df["edad"] = df["P208A"]
    df["estado_civil"] = df["P209"].astype(int)
    df["nivel_educ"] = df["P301A"].astype(int)
    df["cat_ocupacional"] = df["P507"].astype(int)
    df["registro_sunat"] = df["P510A1"].fillna(9).astype(int)
    df["horas_semana"] = df["I513T"]
    df["anios_ocupacion"] = df["P513A1"]
    df["area_rural"] = (df["ESTRATO"] >= 6).astype(int)
    # 1 Quechua, 2 Aimara, 3 Mestizo, 4 Otro / no sabe
    df["etnia"] = df["P558C"].map({1: 1, 2: 2, 6: 3}).fillna(4).astype(int)
    df["factor_expansion"] = df["FAC500A"]

    columnas = [
        "log_ingreso", "ingreso_mensual", "mujer", "edad", "estado_civil",
        "nivel_educ", "cat_ocupacional", "registro_sunat", "horas_semana",
        "anios_ocupacion", "area_rural", "etnia", "factor_expansion",
    ]
    final = df[columnas].reset_index(drop=True)
    final.to_csv(SALIDA, index=False, encoding="utf-8")

    print(f"Personas de Puno:                 {n_puno}")
    print(f"Ocupados (OCU500 == 1):           {n_ocupados}")
    print(f"Ocupados con ingreso (muestra):   {n_modelo}")
    print(f"Valores perdidos en el archivo final: {int(final.isna().sum().sum())}")
    print()
    print(final["ingreso_mensual"].describe().round(1))
    print(f"\nArchivo guardado en: {SALIDA}")


if __name__ == "__main__":
    main()
