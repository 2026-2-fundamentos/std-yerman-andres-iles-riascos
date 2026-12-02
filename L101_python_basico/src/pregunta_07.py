import pandas as pd


def pregunta_07():
    """
    Para cada valor distinto de la segunda columna (`value`), construya la
    lista de letras de la primera columna (`letter`) que aparecen con ese
    valor. Conserve las letras repetidas y el orden en que aparecen en el
    archivo. Retorne una lista de tuplas `(valor, letras)` ordenada por el
    valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["E", "B", "E"]), (2, ["A", "E"]), ...]
    """
    df = pd.read_csv("data/data.csv.gz", sep="\t", header=None)

    agrupado = (
        df.groupby(1)[0]
        .apply(list)
        .sort_index()
    )

    return [(int(valor), letras) for valor, letras in agrupado.items()]