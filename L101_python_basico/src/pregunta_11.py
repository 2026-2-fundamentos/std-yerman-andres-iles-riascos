def pregunta_11():
    """
    La cuarta columna (`codes`) contiene letras minúsculas separadas por
    comas. Para cada una de esas letras, sume los valores de la segunda
    columna (`value`) de los registros en los que aparece. Retorne un
    diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"a": 122, "b": 49, "c": 91, ...}
    """
    import csv
    import gzip
    from collections import defaultdict

    sumas = defaultdict(int)
    with gzip.open("data/data.csv.gz", "rt", newline="") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line:
                continue

            if "\t" in line:
                parts = line.split("\t")
            else:
                parts = next(csv.reader([line]))

            if len(parts) < 4:
                continue

            try:
                valor = int(parts[1])
            except ValueError:
                continue  # omite el encabezado u otras filas no numéricas

            for letra in parts[3].split(","):
                letra = letra.strip()
                if letra:
                    sumas[letra] += valor

    return dict(sorted(sumas.items()))