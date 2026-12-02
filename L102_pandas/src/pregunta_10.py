def pregunta_10():
    
    import pandas as pd

    df = pd.read_csv("data/tbl0.tsv", sep="\t")
    resultado = (
        df.groupby("c1")["c2"]
        .apply(lambda s: ":".join(str(v) for v in sorted(s)))
        .to_frame("c2")
    )
    return resultado