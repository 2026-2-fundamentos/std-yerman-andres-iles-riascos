def pregunta_01():
 
    with open("data/tbl0.tsv", "r", encoding="utf-8") as f:
        lineas = [line for line in f if line.strip()]

    return len(lineas) - 1  # descuenta la fila del encabezado