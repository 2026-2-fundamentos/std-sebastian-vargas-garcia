from src.lectura import leer_datos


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

    limits = {}
    for row in leer_datos():
        for pair in row[4].split(","):
            key, text = pair.split(":")
            value = int(text)
            minimum, maximum = limits.get(key, (value, value))
            limits[key] = (min(minimum, value), max(maximum, value))

    return [(key, *limits[key]) for key in sorted(limits)]
