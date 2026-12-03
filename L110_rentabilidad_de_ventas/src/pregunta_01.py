import pandas as pd


def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Una cadena de suministros de oficina vende mucho, pero la gerencia
    sospecha que parte de esas ventas no deja utilidad. El archivo
    `data/superstore_orders.csv.gz` tiene una fila por línea de pedido, con
    el número de pedido (`Order ID`), las ventas (`Sales`), la utilidad
    (`Profit`), el descuento aplicado (`Discount`, como proporción), el
    segmento del cliente (`Customer Segment`) y la categoría del producto
    (`Product Category`). Una utilidad negativa significa que la línea se
    vendió con pérdida.

    Use estas definiciones:

    - Margen (`profit_margin`): utilidad sobre ventas.
    - Línea con pérdida: una línea cuya utilidad es negativa.
    - `loss_line_rate`: la proporción de líneas con pérdida.
    - `lost_profit`: la suma de las pérdidas de las líneas con pérdida,
      escrita como número positivo.
    - Rango de descuento (`discount_band`): `0%` si no hubo descuento,
      `1%-5%` si fue mayor que 0 y hasta 5 %, `6%-10%` si fue mayor que 5 % y
      hasta 10 %, y `más de 10%` en otro caso.

    Genere tres archivos en `submission/`, sin el índice de Pandas y con las
    columnas en el orden indicado:

    1. `profitability_summary.csv`, con una sola fila: `lines` (cantidad de
       líneas), `orders` (pedidos distintos), `sales`, `profit`,
       `profit_margin`, `loss_lines` (cantidad de líneas con pérdida),
       `loss_line_rate` y `lost_profit`.

    2. `discount_summary.csv`, con una fila por rango de descuento, en el
       orden en que se definieron arriba: `discount_band`, `lines`, `sales`,
       `profit`, `profit_margin`, `loss_line_rate` y `lost_profit`.

    3. `priority_segments.csv`, con los cinco segmentos segmento–categoría
       que más utilidad pierden: `Customer Segment`, `Product Category`,
       `lines`, `sales`, `profit`, `profit_margin` y `lost_profit`. Considere
       solamente segmentos con al menos 100 líneas y ordénelos por
       `lost_profit` de mayor a menor.

    La función también debe retornar las tres tablas, en el mismo orden.

    Ejemplo del formato de `discount_summary.csv`:

        discount_band,lines,sales,profit,profit_margin,loss_line_rate,...
        0%,166,170539.05,29472.3789,0.1728,0.488,...
        ...
    """

    raise NotImplementedError



import pandas as pd
from pathlib import Path


def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:

    ruta = Path(__file__).resolve().parents[1]

    datos = pd.read_csv(
        ruta / "data" / "superstore_orders.csv.gz",
        sep=";",
        decimal=","
    )

    datos["is_loss"] = datos["Profit"] < 0
    datos["lost_profit"] = (-datos["Profit"]).where(datos["is_loss"], 0)

    datos["discount_band"] = "más de 10%"

    datos.loc[datos["Discount"] == 0, "discount_band"] = "0%"

    datos.loc[
        (datos["Discount"] > 0) & (datos["Discount"] <= 0.05),
        "discount_band"
    ] = "1%-5%"

    datos.loc[
        (datos["Discount"] > 0.05) & (datos["Discount"] <= 0.10),
        "discount_band"
    ] = "6%-10%"

    def calcular_indicadores(grupo):
        ventas = grupo["Sales"].sum()
        utilidad = grupo["Profit"].sum()

        return pd.Series({
            "lines": len(grupo),
            "sales": ventas,
            "profit": utilidad,
            "profit_margin": utilidad / ventas if ventas != 0 else 0,
            "loss_line_rate": grupo["is_loss"].mean(),
            "lost_profit": grupo["lost_profit"].sum()
        })

    resumen = calcular_indicadores(datos).to_frame().T

    resumen.insert(1, "orders", datos["Order ID"].nunique())
    resumen["loss_lines"] = datos["is_loss"].sum()

    resumen = resumen[
        ["lines", "orders", "sales", "profit", "profit_margin",
         "loss_lines", "loss_line_rate", "lost_profit"]
    ]

    orden_descuentos = ["0%", "1%-5%", "6%-10%", "más de 10%"]

    descuentos = (
        datos.groupby("discount_band", sort=False)
        .apply(calcular_indicadores, include_groups=False)
        .reset_index()
    )

    descuentos["discount_band"] = pd.Categorical(
        descuentos["discount_band"],
        categories=orden_descuentos,
        ordered=True
    )

    descuentos = descuentos.sort_values(
        "discount_band"
    ).reset_index(drop=True)

    descuentos = descuentos[
        ["discount_band", "lines", "sales", "profit",
         "profit_margin", "loss_line_rate", "lost_profit"]
    ]

    segmentos = (
        datos.groupby(["Customer Segment", "Product Category"])
        .apply(calcular_indicadores, include_groups=False)
        .reset_index()
    )

    segmentos = segmentos[segmentos["lines"] >= 100]

    segmentos = segmentos.sort_values(
        "lost_profit", ascending=False
    ).head(5)

    segmentos = segmentos[
        ["Customer Segment", "Product Category", "lines", "sales",
         "profit", "profit_margin", "lost_profit"]
    ].reset_index(drop=True)

    carpeta = ruta / "submission"
    carpeta.mkdir(exist_ok=True)

    resumen.to_csv(
        carpeta / "profitability_summary.csv",
        index=False
    )

    descuentos.to_csv(
        carpeta / "discount_summary.csv",
        index=False
    )

    segmentos.to_csv(
        carpeta / "priority_segments.csv",
        index=False
    )

    return resumen, descuentos, segmentos
