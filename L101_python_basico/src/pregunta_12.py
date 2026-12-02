def pregunta_12():
    """
    Para cada letra de la primera columna (`letter`), sume todos los valores
    numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
    Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"A": 177, "B": 187, "C": 114, ...}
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

            if len(parts) < 5:
                continue

            letra = parts[0]
            for par in parts[4].split(","):
                if ":" not in par:
                    continue  # omite el encabezado u otros textos
                _, valor = par.split(":", 1)
                try:
                    sumas[letra] += int(valor)
                except ValueError:
                    continue

    return dict(sorted(sumas.items()))
