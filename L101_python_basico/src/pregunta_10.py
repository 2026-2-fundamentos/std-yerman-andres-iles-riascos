import pandas as pd


def pregunta_10():
    """
    Para cada registro del archivo, en el mismo orden en que aparecen,
    retorne una tupla con la letra de la primera columna (`letter`), la
    cantidad de elementos de la cuarta columna (`codes`) y la cantidad de
    pares de la quinta columna (`metrics`). El resultado es una lista con una
    tupla por registro.

    Ejemplo del formato de la respuesta:

        [("E", 3, 5), ("A", 3, 4), ("B", 4, 4), ...]
    """
    df = pd.read_csv("data/data.csv.gz", sep="\t", header=None)

    resultado = []
    for _, row in df.iterrows():
        letra = str(row.iloc[0]).strip()

        codes_raw = "" if pd.isna(row.iloc[3]) else str(row.iloc[3]).strip()
        cant_codes = len([item for item in codes_raw.split(",") if item.strip()]) if codes_raw else 0

        metrics_raw = "" if pd.isna(row.iloc[4]) else str(row.iloc[4]).strip()
        cant_metrics = len([par for par in metrics_raw.split(",") if par.strip()]) if metrics_raw else 0

        resultado.append((letra, cant_codes, cant_metrics))

    return resultado
