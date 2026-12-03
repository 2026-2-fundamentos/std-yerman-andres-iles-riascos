import pandas as pd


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

    raise NotImplementedError
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


def build_cohort_analysis() -> pd.DataFrame:
    data_path = Path(__file__).resolve().parents[1] / "data" / "sales.csv.gz"
    output_dir = Path(__file__).resolve().parents[1] / "submission"

    output_dir.mkdir(parents=True, exist_ok=True)

    # Leer los datos
    sales = pd.read_csv(data_path)
    sales["OrderDate"] = pd.to_datetime(sales["OrderDate"])

    # Eliminar registros sin cliente o fecha
    sales = sales.dropna(subset=["CustomerID", "OrderDate"])

    # Obtener el mes de cada compra
    sales["purchase_month"] = sales["OrderDate"].dt.to_period("M")

    # Identificar el mes de primera compra de cada cliente
    sales["cohort_month"] = sales.groupby("CustomerID")[
        "purchase_month"
    ].transform("min")

    # Calcular los meses transcurridos desde la primera compra
    sales["period_index"] = (
        (sales["purchase_month"].dt.year - sales["cohort_month"].dt.year) * 12
        + sales["purchase_month"].dt.month
        - sales["cohort_month"].dt.month
    )

    # Contar clientes distintos por cohorte y período
    active = (
        sales.groupby(["cohort_month", "period_index"])["CustomerID"]
        .nunique()
        .reset_index(name="active_customers")
    )

    # Calcular el tamaño de cada cohorte
    cohort_sizes = (
        active[active["period_index"] == 0]
        [["cohort_month", "active_customers"]]
        .rename(columns={"active_customers": "cohort_size"})
    )

    # Unir tamaños y calcular retención
    retention = active.merge(cohort_sizes, on="cohort_month")
    retention["retention_rate"] = (
        retention["active_customers"] / retention["cohort_size"]
    )

    # Organizar columnas y ordenar resultados
    retention["cohort_month"] = retention["cohort_month"].astype(str)

    retention = retention[
        [
            "cohort_month",
            "period_index",
            "active_customers",
            "cohort_size",
            "retention_rate",
        ]
    ].sort_values(["cohort_month", "period_index"])

    retention["period_index"] = retention["period_index"].astype(int)

    # Guardar archivo CSV
    retention.to_csv(
        output_dir / "cohort_retention.csv",
        index=False
    )

    # Preparar datos para el mapa de calor
    heatmap_data = retention.pivot(
        index="cohort_month",
        columns="period_index",
        values="retention_rate"
    )

    # Crear mapa de calor
    fig, ax = plt.subplots(figsize=(12, 7))

    image = ax.imshow(
        heatmap_data,
        aspect="auto",
        cmap="YlGnBu",
        vmin=0,
        vmax=1
    )

    # Mostrar porcentajes; los valores no observados quedan vacíos
    for row in range(heatmap_data.shape[0]):
        for col in range(heatmap_data.shape[1]):
            value = heatmap_data.iloc[row, col]

            if pd.notna(value):
                ax.text(
                    col,
                    row,
                    f"{value:.0%}",
                    ha="center",
                    va="center",
                    color="black"
                )

    ax.set_title("Retención de clientes por cohorte")
    ax.set_xlabel("Meses desde la primera compra")
    ax.set_ylabel("Cohorte de primera compra")

    ax.set_xticks(range(len(heatmap_data.columns)))
    ax.set_xticklabels(heatmap_data.columns)

    ax.set_yticks(range(len(heatmap_data.index)))
    ax.set_yticklabels(heatmap_data.index)

    colorbar = fig.colorbar(image, ax=ax)
    colorbar.set_label("Tasa de retención")
    colorbar.ax.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda value, _: f"{value:.0%}")
    )

    fig.tight_layout()
    fig.savefig(
        output_dir / "cohort_retention_heatmap.png",
        dpi=150
    )
    plt.close(fig)

    return retention
