from src.lectura import leer_datos


def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """
    limits = {}
    for row in leer_datos():
        letter, value = row[0], int(row[1])
        maximum, minimum = limits.get(letter, (value, value))
        limits[letter] = (max(maximum, value), min(minimum, value))

    return [(letter, *limits[letter]) for letter in sorted(limits)]
