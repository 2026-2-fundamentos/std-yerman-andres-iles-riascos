import pandas as pd


def pregunta_08():
    """
    Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
    letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
    tuplas `(valor, letras)` ordenada por el valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
    """
    df = pd.read_csv("data/data.csv.gz", sep="\t", header=None)

    agrupado = (
        df.groupby(1)[0]
        .apply(lambda s: sorted(set(s)))
        .sort_index()
    )

    return [(int(valor), letras) for valor, letras in agrupado.items()]