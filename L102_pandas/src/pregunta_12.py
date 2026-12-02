def pregunta_12():
  
    import pandas as pd

    df = pd.read_csv("data/tbl2.tsv", sep="\t")
    df["par"] = df["c5a"] + ":" + df["c5b"].astype(str)
    resultado = (
        df.groupby("c0")["par"]
        .apply(lambda s: ",".join(sorted(s)))
        .reset_index()
        .rename(columns={"par": "c5"})
    )
    return resultado