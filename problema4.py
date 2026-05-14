# Matriz con información de películas y series
titulos = [
    ["Inception", 2010, 9, "Ciencia Ficción"],
    ["Avatar", 2009, 8, "Acción"],
    ["Interstellar", 2014, 10, "Ciencia Ficción"],
    ["Titanic", 1997, 7, "Drama"],
    ["Joker", 2019, 9, "Drama"],
    ["The Batman", 2022, 8, "Acción"],
    ["Dune", 2021, 9, "Ciencia Ficción"]
]

# Función para contar títulos
def contar_titulos(lista, calificacion_minima, anio_limite):

    contador = 0

    for titulo in lista:

        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# Datos para evaluar
calificacion_minima = 8
anio_limite = 2015

# Llamado de función
resultado = contar_titulos(
    titulos,
    calificacion_minima,
    anio_limite
)

# Mostrar resultado
print("RESULTADO FINAL")
print("-----------------------")
print("Calificación mínima:", calificacion_minima)
print("Año límite:", anio_limite)
print("Cantidad de títulos que cumplen:", resultado)