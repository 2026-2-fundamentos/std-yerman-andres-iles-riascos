from collections import Counter
import pandas as pd


def pregunta_09():
    """
    Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
    de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
    claves en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"aaa": 13, "bbb": 16, "ccc": 23, ...}
    """
    df = pd.read_csv("data/data.csv.gz", sep="\t", header=None)

    conteo = Counter()
    for campo in df.iloc[:, 4].dropna():
        for par in str(campo).split(","):
            par = par.strip()
            if par and ":" in par:
                clave = par.split(":", 1)[0].strip()
                conteo[clave] += 1

    return {clave: conteo[clave] for clave in sorted(conteo)}