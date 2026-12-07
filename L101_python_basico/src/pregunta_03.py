from src.lectura import leer_datos
def pregunta_03():
    """
    Sume los valores de la segunda columna (`value`) para cada letra de la
    primera columna (`letter`). Retorne una lista de tuplas `(letra, suma)`
    ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 53), ("B", 36), ("C", 27), ...]
    """
    rows = leer_datos()
    dic = {}
    letras = [row[0] for row in rows]
    valores = [int(row[1]) for row in rows]

    for letter, value in zip(letras, valores):
        if letter not in dic:
            dic[letter] = value
        else: dic[letter]+= value

    lista = list(dic.items())
    lista.sort(key = lambda x: x[0])
    return lista
print(pregunta_03())

