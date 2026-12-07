from src.lectura import leer_datos


def pregunta_08():
    """
    Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
    letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
    tuplas `(valor, letras)` ordenada por el valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
    """

    letters_by_value = {}
    for row in leer_datos():
        letter, value = row[0], int(row[1])
        letters_by_value.setdefault(value, set()).add(letter)

    return [
        (value, sorted(letters))
        for value, letters in sorted(letters_by_value.items())
    ]
