# Diccionario de variables seleccionadas

Fuente: ENAHO 2025, módulo 500 (Empleo e Ingresos), INEI. Las categorías se tomaron del archivo `Diccionario_2025.pdf`.

## Variable objetivo

| Variable | Descripción | Tratamiento |
|---|---|---|
| `I524A1` | Ingreso total en la ocupación principal (imputado, deflactado, anualizado). Corresponde a trabajadores dependientes. | Dividir entre 12 para obtener el monto mensual. |
| `I530A` | Ganancia neta en la ocupación principal (imputada, deflactada, anualizada). Corresponde a trabajadores independientes. | Dividir entre 12 para obtener el monto mensual. |
| `ingreso_mensual` | Variable construida: `(I524A1 + I530A) / 12`. | Se modela su logaritmo, `log(ingreso_mensual)`, por el fuerte sesgo de los ingresos. |

Los valores monetarios deflactados están anualizados y ajustados al promedio del índice de precios (documento `DefinicionValoresMonetariosBasedeDatos.pdf`). Cómo se combinan `I524A1` e `I530A` cuando una persona tiene ambos valores se definirá en la etapa de limpieza.

## Filtros de población

| Variable | Regla |
|---|---|
| `UBIGEO` | Se conservan los códigos que empiezan con 21 (región Puno). |
| `OCU500` | Indicador de la PEA. Se conservan los ocupados (`OCU500 == 1`). |

## Variables explicativas candidatas

| Variable | Descripción | Categorías o unidad |
|---|---|---|
| `P207` | Sexo | 1 Hombre, 2 Mujer |
| `P208A` | Edad en años cumplidos | Años |
| `P209` | Estado civil | 1 Conviviente, 2 Casado(a), 3 Viudo(a), 4 Divorciado(a), 5 Separado(a), 6 Soltero(a) |
| `P301A` | Último nivel de estudios aprobado | 1 Sin nivel, 2 Inicial, 3 Primaria incompleta, 4 Primaria completa, 5 Secundaria incompleta, 6 Secundaria completa, 7 Superior no universitaria incompleta, 8 Superior no universitaria completa, 9 Superior universitaria incompleta, 10 Superior universitaria completa, 11 Maestría/Doctorado, 12 Básica especial |
| `P507` | Categoría ocupacional en la ocupación principal | 1 Empleador, 2 Trabajador independiente, 3 Empleado, 4 Obrero, 5 Trabajador familiar no remunerado, 6 Trabajador del hogar, 7 Otro |
| `P510A1` | Registro del negocio o empresa en la SUNAT | 1 Persona jurídica, 2 Persona natural (con RUC, RUS, RER u otro), 3 No registrado |
| `I513T` | Horas trabajadas la semana pasada en la ocupación principal (imputada) | Horas |
| `P513A1` | Tiempo en la ocupación principal | Años (99 = valor perdido) |
| `ESTRATO` | Estrato geográfico | 1 De 500 000 a más habitantes, 2 De 100 000 a 499 999, 3 De 50 000 a 99 999, 4 De 20 000 a 49 999, 5 De 2 000 a 19 999, 6 De 500 a 1 999, 7 Área de empadronamiento rural compuesto, 8 Área de empadronamiento rural simple |
| `P558C` | Autoidentificación étnica según antepasados y costumbres | 1 Quechua, 2 Aimara, 3 Nativo o indígena de la Amazonía, 4 Afroperuano, 5 Blanco, 6 Mestizo, 7 Otro, 8 No sabe/No responde, 9 Otro pueblo indígena u originario |

## Variables derivadas (definiciones propias)

- `area_rural`: 1 si `ESTRATO` está entre 6 y 8, 0 en caso contrario. Es una definición propia del proyecto.
- `log_ingreso`: logaritmo natural de `ingreso_mensual`.

## Notas

- `P558C` es una variable sensible. Se incluye como candidata y se discutirá su papel en la etapa de interpretación.
- El archivo CSV usa `;` como separador, codificación `latin1` y coma como separador decimal en el factor de expansión `FAC500A`.
