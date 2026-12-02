def pregunta_02():
    """
    Cuente cuántos registros hay para cada letra de la primera columna
    (`letter`). Retorne una lista de tuplas `(letra, cantidad)` ordenada
    alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 8), ("B", 7), ("C", 5), ...]
    """
    import gzip
    import re
    from collections import Counter

    conteo = Counter()
    with gzip.open("data/data.csv.gz", "rt") as f:
        for line in f:
            parts = re.split(r"[\t,;\s]+", line.strip())
            if len(parts) < 2:
                continue
            letra = parts[0]
            if letra.lower() == "letter":  # omite el encabezado
                continue
            conteo[letra] += 1

    return sorted(conteo.items())