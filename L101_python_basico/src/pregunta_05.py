def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """
    import gzip
    import re

    extremos = {}
    with gzip.open("data/data.csv.gz", "rt") as f:
        for line in f:
            parts = re.split(r"[\t,;\s]+", line.strip())
            if len(parts) < 2:
                continue
            try:
                valor = int(parts[1])
            except ValueError:
                continue  # omite encabezado u otras filas no numéricas
            letra = parts[0]
            if letra not in extremos:
                extremos[letra] = [valor, valor]  # [máximo, mínimo]
            else:
                extremos[letra][0] = max(extremos[letra][0], valor)
                extremos[letra][1] = min(extremos[letra][1], valor)

    return [(letra, mx, mn) for letra, (mx, mn) in sorted(extremos.items())]