def pregunta_06():
    """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

    Observe que el orden es mínimo y luego máximo, al contrario de la
    pregunta 5.

    Ejemplo del formato de la respuesta:

        [("aaa", 1, 9), ("bbb", 1, 9), ...]
    """
    import csv
    import gzip

    extremos = {}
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

            for par in parts[4].split(","):
                if ":" not in par:
                    continue  # omite el encabezado u otros textos
                clave, valor = par.split(":", 1)
                try:
                    valor = int(valor)
                except ValueError:
                    continue
                if clave not in extremos:
                    extremos[clave] = [valor, valor]  # [mínimo, máximo]
                else:
                    extremos[clave][0] = min(extremos[clave][0], valor)
                    extremos[clave][1] = max(extremos[clave][1], valor)

    return [(clave, mn, mx) for clave, (mn, mx) in sorted(extremos.items())]