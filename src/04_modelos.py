"""Comparación de modelos con validación cruzada (5 particiones) y conjunto de prueba."""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold
from comun import RESULTADOS, SEMILLA, VARIABLES, crear_modelos, dividir

train, test = dividir()
filas = []
for nombre in crear_modelos():
    r2_cv = []
    for i, j in KFold(5, shuffle=True, random_state=SEMILLA).split(train):
        a, b = train.iloc[i], train.iloc[j]
        m = crear_modelos()[nombre]
        m.fit(a[VARIABLES], a["log_ingreso"], modelo__sample_weight=a["peso"])
        r2_cv.append(r2_score(b["log_ingreso"], m.predict(b[VARIABLES]), sample_weight=b["peso"]))
    m = crear_modelos()[nombre]
    m.fit(train[VARIABLES], train["log_ingreso"], modelo__sample_weight=train["peso"])
    p, y, w = m.predict(test[VARIABLES]), test["log_ingreso"], test["peso"]
    filas.append({"modelo": nombre, "R2_cv": np.mean(r2_cv), "desv_cv": np.std(r2_cv),
                  "R2_test": r2_score(y, p, sample_weight=w),
                  "RMSE_test": mean_squared_error(y, p, sample_weight=w) ** 0.5,
                  "MAE_test": mean_absolute_error(y, p, sample_weight=w)})
tabla = pd.DataFrame(filas).round(3)
print(f"train = {len(train)}, test = {len(test)}")
print(tabla.to_string(index=False))
tabla.to_csv(RESULTADOS / "02_comparacion_modelos.csv", index=False)
