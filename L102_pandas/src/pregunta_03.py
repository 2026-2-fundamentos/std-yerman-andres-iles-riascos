def pregunta_03():
 
    import pandas as pd

    df = pd.read_csv("data/tbl0.tsv", sep="\t")
    conteo = df["c1"].value_counts().sort_index()
    conteo.index.name = "c1"
    conteo.name = "count"
    return conteo