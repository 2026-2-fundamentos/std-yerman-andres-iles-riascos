def pregunta_04():
    """
    Cuente cuántos registros hay en cada mes, usando la fecha de la tercera
    columna (`date`). Represente el mes como un texto de dos dígitos y retorne
    una lista de tuplas `(mes, cantidad)` ordenada por el mes.

    Ejemplo del formato de la respuesta:

        [("01", 3), ("02", 4), ("03", 2), ...]
    """
    import gzip
    import re
    from collections import Counter

    conteo = Counter()
    with gzip.open("data/data.csv.gz", "rt") as f:
        for line in f:
            parts = re.split(r"[\t,;\s]+", line.strip())
            if len(parts) < 3:
                continue
            fecha = parts[2].split("-")
            if len(fecha) != 3:
                continue  # omite encabezado u otras filas sin fecha
            conteo[fecha[1]] += 1

    return sorted(conteo.items())