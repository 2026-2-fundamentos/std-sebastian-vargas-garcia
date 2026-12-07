from src.lectura import leer_datos
def pregunta_01():
    """
    Calcule la suma de los valores de la segunda columna (`value`) del
    archivo `data/data.csv.gz` y retorne el resultado como un número entero.

    Ejemplo del formato de la respuesta:

        214
    """
    rows = leer_datos()
    return sum(int(row[1]) for row in rows)