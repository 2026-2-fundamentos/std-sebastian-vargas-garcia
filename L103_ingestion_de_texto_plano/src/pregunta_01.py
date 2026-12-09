import pandas as pd


def pregunta_01():
    """
    El archivo `data/clusters_report.txt` es un reporte de clústeres de
    palabras clave pensado para ser leído por una persona, no por un programa:
    los encabezados ocupan varias líneas, las columnas están alineadas con
    espacios y la lista de palabras clave de un clúster continúa en las líneas
    siguientes.

    Su tarea es convertir ese reporte en un DataFrame de Pandas con una fila
    por clúster y las columnas:

    - `cluster`: número del clúster, como entero.
    - `cantidad_de_palabras_clave`: como entero.
    - `porcentaje_de_palabras_clave`: como número decimal; por ejemplo, el
      texto `15,9 %` debe quedar como `15.9`.
    - `principales_palabras_clave`: todas las palabras clave del clúster en un
      solo texto, separadas por una coma y un único espacio.

    Retorne el DataFrame.

    Ejemplo del formato de la respuesta (se omite la última columna):

           cluster  cantidad_de_palabras_clave  porcentaje_de_palabras_clave
        0        1                         105                          15.9
        1        2                         102                          15.4
        ...
    """

    with open("data/clusters_report.txt", encoding="utf-8") as file:
        lineas = file.readlines()

    filas = []
    # Las primeras 4 líneas son el encabezado
    for linea in lineas[4:]:
        partes = linea.split()

        if len(partes) == 0:
            continue

        # Una línea que empieza con un número marca un clúster nuevo
        if partes[0].isdigit():
            fila = {
                "cluster": int(partes[0]),
                "cantidad_de_palabras_clave": int(partes[1]),
                "porcentaje_de_palabras_clave": float(partes[2].replace(",", ".")),
                # partes[3] es el símbolo %
                "principales_palabras_clave": " ".join(partes[4:]),
            }
            filas.append(fila)
        else:
            # Es la continuación de las palabras clave del último clúster
            filas[-1]["principales_palabras_clave"] += " " + " ".join(partes)

    df = pd.DataFrame(filas)
    df["principales_palabras_clave"] = df["principales_palabras_clave"].str.rstrip(".")
    return df
