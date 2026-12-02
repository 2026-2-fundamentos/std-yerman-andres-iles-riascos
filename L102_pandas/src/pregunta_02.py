def pregunta_02():
   
    with open("data/tbl0.tsv", "r", encoding="utf-8") as f:
        encabezado = f.readline().rstrip("\r\n")

    return len(encabezado.split("\t"))
