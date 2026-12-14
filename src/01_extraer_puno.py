"""Paso 2 - Extracción de los datos de Puno (ENAHO 2025, módulo 500).

Lee el CSV original (muy pesado), conserva solo las columnas del
diccionario de variables y las personas de la región Puno
(UBIGEO que empieza con 21), y guarda un archivo liviano en
data/processed/.
"""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / "data" / "raw" / "Enaho01a-2025-500.csv"
SALIDA = RAIZ / "data" / "processed" / "enaho2025_mod500_puno.csv"

COLUMNAS = [
    "UBIGEO", "ESTRATO", "OCU500", "FAC500A",
    "P207", "P208A", "P209", "P301A", "P507", "P510A1",
    "P513A1", "P558C", "I513T", "I524A1", "I530A",
]


def main() -> None:
    if not ENTRADA.exists():
        raise FileNotFoundError(
            f"No se encontró {ENTRADA}. Descarga el módulo 500 de la ENAHO 2025 "
            "y colócalo en data/raw/ (ver README)."
        )

    partes = []
    # El archivo pesa ~250 MB: se lee por bloques para no saturar la memoria.
    for bloque in pd.read_csv(
        ENTRADA,
        sep=";",
        encoding="latin1",
        usecols=COLUMNAS,
        dtype=str,
        chunksize=20000,
    ):
        bloque["UBIGEO"] = bloque["UBIGEO"].str.strip().str.zfill(6)
        partes.append(bloque[bloque["UBIGEO"].str.startswith("21")])

    puno = pd.concat(partes, ignore_index=True)
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    puno.to_csv(SALIDA, index=False, encoding="utf-8")

    print(f"Personas de Puno: {len(puno)}")
    print(f"Columnas: {len(puno.columns)}")
    print(f"Archivo guardado en: {SALIDA}")


if __name__ == "__main__":
    main()
