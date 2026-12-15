"""Análisis exploratorio del ingreso mensual de los ocupados de Puno."""
import matplotlib.pyplot as plt
import numpy as np
from comun import RESULTADOS, cargar

df = cargar()
fig, ejes = plt.subplots(1, 2, figsize=(11, 4))
ejes[0].hist(df["ingreso_mensual"], bins=50)
ejes[0].set_title("Ingreso mensual (S/)")
ejes[1].hist(df["log_ingreso"], bins=40)
ejes[1].set_title("Logaritmo del ingreso")
fig.tight_layout()
fig.savefig(RESULTADOS / "01_distribucion_ingreso.png", dpi=150)

etiquetas = {"mujer": {0: "Hombre", 1: "Mujer"}, "area_rural": {0: "Urbana", 1: "Rural"}}
for var, nombres in etiquetas.items():
    # promedio ponderado por el factor de expansión
    media = df.groupby(var)[["ingreso_mensual", "peso"]].apply(
        lambda g: np.average(g["ingreso_mensual"], weights=g["peso"]))
    print(f"\nIngreso promedio según {var}:")
    print(media.rename(index=nombres).round(1).to_string())
