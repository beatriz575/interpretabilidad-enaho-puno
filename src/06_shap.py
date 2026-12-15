"""Valores SHAP de XGBoost (el mejor modelo): resumen global y dos personas concretas."""
import matplotlib.pyplot as plt
import numpy as np
import shap
import xgboost as xgb
from comun import RESULTADOS, VARIABLES, entrenar

modelos, train, test = entrenar()
modelo = modelos["XGBoost"]["modelo"]
X = test[VARIABLES]
# TreeSHAP exacto calculado por XGBoost; la última columna es el valor base
c = modelo.get_booster().predict(xgb.DMatrix(X), pred_contribs=True)
sv = shap.Explanation(values=c[:, :-1], base_values=c[:, -1], data=X.to_numpy(),
                      feature_names=VARIABLES)

shap.plots.beeswarm(sv, max_display=10, show=False)
plt.savefig(RESULTADOS / "06_shap_resumen.png", dpi=150, bbox_inches="tight")
plt.close()

pred = modelo.predict(X)
for etiqueta, i in [("ingreso_alto", int(np.argmax(pred))), ("ingreso_bajo", int(np.argmin(pred)))]:
    print(f"\n{etiqueta}: predicción aproximada S/ {np.exp(pred[i]):.0f} al mes")
    print(X.iloc[i].to_string())
    shap.plots.waterfall(sv[i], show=False)
    plt.savefig(RESULTADOS / f"07_shap_{etiqueta}.png", dpi=150, bbox_inches="tight")
    plt.close()
