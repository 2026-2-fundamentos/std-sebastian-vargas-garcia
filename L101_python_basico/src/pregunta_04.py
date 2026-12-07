from src.lectura import leer_datos
def pregunta_04():
    """
    Cuente cuántos registros hay en cada mes, usando la fecha de la tercera
    columna (`date`). Represente el mes como un texto de dos dígitos y retorne
    una lista de tuplas `(mes, cantidad)` ordenada por el mes.

    Ejemplo del formato de la respuesta:

        [("01", 3), ("02", 4), ("03", 2), ...]
    """
    rows = leer_datos()
    dic = {}
    for letter in [row[2].split(sep="-")[1] for row in rows]:
        if letter not in dic:
            dic[letter] = 1
        else: dic[letter]+= 1

    lista = list(dic.items())
    lista.sort(key = lambda x: x[0])
    return lista