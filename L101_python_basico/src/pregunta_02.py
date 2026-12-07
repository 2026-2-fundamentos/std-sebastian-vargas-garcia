from src.lectura import leer_datos
def pregunta_02():
    """
    Cuente cuántos registros hay para cada letra de la primera columna
    (`letter`). Retorne una lista de tuplas `(letra, cantidad)` ordenada
    alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 8), ("B", 7), ("C", 5), ...]
    """
    rows = leer_datos()
    dic = {}
    for letter in [row[0] for row in rows]:
        if letter not in dic:
            dic[letter] = 1
        else: dic[letter]+= 1

    lista = list(dic.items())
    lista.sort(key = lambda x: x[0])
    return lista
print(pregunta_02())
