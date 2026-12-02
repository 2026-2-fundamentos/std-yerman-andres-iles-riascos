def pregunta_03():
    """
    Sume los valores de la segunda columna (`value`) para cada letra de la
    primera columna (`letter`). Retorne una lista de tuplas `(letra, suma)`
    ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 53), ("B", 36), ("C", 27), ...]
    """
    import gzip
    import re
    from collections import defaultdict

    sumas = defaultdict(int)
    with gzip.open("data/data.csv.gz", "rt") as f:
        for line in f:
            parts = re.split(r"[\t,;\s]+", line.strip())
            if len(parts) < 2:
                continue
            try:
                valor = int(parts[1])
            except ValueError:
                continue  # omite encabezado u otras filas no numéricas
            sumas[parts[0]] += valor

    return sorted(sumas.items())
