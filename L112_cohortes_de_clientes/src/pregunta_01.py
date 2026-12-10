import os

import matplotlib
import pandas as pd
import seaborn as sns

# "Agg" permite guardar la gráfica sin abrir una ventana
matplotlib.use("Agg")

import matplotlib.pyplot as plt


def build_cohort_analysis() -> pd.DataFrame:
    """
    Una tienda quiere saber si sus clientes vuelven a comprar después de su
    primera compra. Para responder, agrupe a los clientes en cohortes según
    el mes de su primera compra y mida, mes a mes, qué proporción de cada
    cohorte vuelve a comprar. Use `data/sales.csv.gz`, que tiene una fila por
    orden con su cliente (`CustomerID`) y su fecha (`OrderDate`).

    Use estas definiciones:

    - `cohort_month`: el mes de la primera compra del cliente, escrito como
      `AAAA-MM`.
    - `period_index`: los meses transcurridos desde `cohort_month`; es 0 en el
      mes de la primera compra, 1 en el mes siguiente, y así sucesivamente.
    - `active_customers`: la cantidad de clientes distintos de la cohorte que
      compraron en ese período.
    - `cohort_size`: la cantidad de clientes de la cohorte, es decir, sus
      clientes activos en el período 0.
    - `retention_rate`: `active_customers` sobre `cohort_size`.

    Genere dos archivos en `submission/`:

    1. `cohort_retention.csv`, sin el índice de Pandas, con las columnas
       `cohort_month`, `period_index`, `active_customers`, `cohort_size` y
       `retention_rate`, y una fila por cada combinación cohorte–período
       observada, ordenadas por cohorte y período.

    2. `cohort_retention_heatmap.png`, un mapa de calor de `retention_rate`
       con una fila por cohorte (eje vertical) y una columna por período
       (eje horizontal). Muestre los valores como porcentajes. Los períodos
       que todavía no se pueden observar para una cohorte no significan
       retención cero: déjelos vacíos en el mapa.

    La función también debe retornar la tabla de retención.

    Ejemplo del formato de `cohort_retention.csv`:

        cohort_month,period_index,active_customers,cohort_size,retention_rate
        2022-01,0,100,100,1.0
        2022-01,1,26,100,0.26
        ...
    """

    df = pd.read_csv("data/sales.csv.gz", parse_dates=["OrderDate"])

    # Fecha de la primera compra de cada cliente
    primera = df.groupby("CustomerID")["OrderDate"].transform("min")

    df["cohort_month"] = primera.dt.strftime("%Y-%m")
    df["period_index"] = (df["OrderDate"].dt.year - primera.dt.year) * 12 + (
        df["OrderDate"].dt.month - primera.dt.month
    )

    tabla = (
        df.groupby(["cohort_month", "period_index"])["CustomerID"]
        .nunique()
        .reset_index(name="active_customers")
    )

    # El tamaño de la cohorte son los clientes activos en el período 0
    tamanos = tabla[tabla["period_index"] == 0][["cohort_month", "active_customers"]]
    tamanos = tamanos.rename(columns={"active_customers": "cohort_size"})

    tabla = tabla.merge(tamanos, on="cohort_month")
    tabla["retention_rate"] = tabla["active_customers"] / tabla["cohort_size"]

    os.makedirs("submission", exist_ok=True)
    tabla.to_csv("submission/cohort_retention.csv", index=False)

    # Mapa de calor: las combinaciones que no existen quedan vacías
    matriz = tabla.pivot(
        index="cohort_month", columns="period_index", values="retention_rate"
    )
    plt.figure(figsize=(10, 6))
    sns.heatmap(matriz, annot=True, fmt=".0%", cmap="Blues")
    plt.title("Retención por cohorte")
    plt.xlabel("Meses desde la primera compra")
    plt.ylabel("Cohorte")
    plt.tight_layout()
    plt.savefig("submission/cohort_retention_heatmap.png")
    plt.close()

    return tabla
