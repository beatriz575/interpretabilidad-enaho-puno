"""Coeficientes, importancia por permutación y dependencia parcial (PDP e ICE)."""
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.inspection import PartialDependenceDisplay, permutation_importance
from comun import RESULTADOS, SEMILLA, VARIABLES, entrenar

modelos, train, test = entrenar()

lineal = modelos["Regresion lineal"]
coef = pd.DataFrame({"variable": lineal["pre"].get_feature_names_out(),
                     "coeficiente": lineal["modelo"].coef_}).sort_values("coeficiente")
print(coef.round(3).to_string(index=False))
coef.to_csv(RESULTADOS / "03_coeficientes.csv", index=False)

imp = {}
for nombre, m in modelos.items():
    r = permutation_importance(m, test[VARIABLES], test["log_ingreso"], scoring="r2",
                               n_repeats=30, random_state=SEMILLA,
                               sample_weight=test["peso"])
    imp[nombre] = pd.Series(r.importances_mean, index=VARIABLES)
imp = pd.DataFrame(imp).sort_values("Random Forest")
print(imp.round(3))
imp.to_csv(RESULTADOS / "04_importancia_permutacion.csv")
ax = imp.plot.barh(figsize=(9, 6))
ax.set_xlabel("Caída del R2 al desordenar la variable")
ax.figure.tight_layout()
ax.figure.savefig(RESULTADOS / "04_importancia_permutacion.png", dpi=150)

variables = ["edad", "nivel_educ", "horas_semana"]
fig, ejes = plt.subplots(1, 3, figsize=(15, 4.5))
PartialDependenceDisplay.from_estimator(
    modelos["XGBoost"], test[VARIABLES].astype(float), variables,
    kind="both", subsample=100, random_state=SEMILLA, ax=ejes)
fig.tight_layout()
fig.savefig(RESULTADOS / "05_pdp_ice.png", dpi=150)
