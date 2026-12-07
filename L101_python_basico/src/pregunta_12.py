from src.lectura import leer_datos


def pregunta_12():
    """
    Para cada letra de la primera columna (`letter`), sume todos los valores
    numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
    Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"A": 177, "B": 187, "C": 114, ...}
    """

    totals = {}
    for row in leer_datos():
        letter = row[0]
        total = sum(int(pair.split(":")[1]) for pair in row[4].split(","))
        totals[letter] = totals.get(letter, 0) + total

    return dict(sorted(totals.items()))
