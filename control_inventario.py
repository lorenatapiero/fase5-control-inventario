
# PROBLEMA 3: CONTROL DE INVENTARIO Y REABASTECIMIENTO

# 1. Crear la matriz de inventario
inventario = [
    ["A001", "Velas aromaticas", 10, 25],
    ["A002", "Esencias", 30, 20],
    ["A003", "Colorantes", 5, 15],
    ["A004", "Mechas", 8, 20],
    ["A005", "Moldes", 18, 18]
]


# 2. Funcion para calcular la cantidad a solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# 3. Funcion principal para mostrar el inventario
def mostrar_inventario():

    print("==========================================")
    print("       CONTROL DE INVENTARIO")
    print("==========================================")

    print("Articulo              Cantidad a solicitar")
    print("------------------------------------------")

    # Recorrer la matriz de inventario
    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Calcular la cantidad necesaria
        cantidad = calcular_reabastecimiento(
            stock_actual, stock_minimo
        )

        print(nombre, ":", cantidad, "unidades")

    print("------------------------------------------")
    print("Proceso finalizado.")


# 4. Ejecutar el programa
mostrar_inventario()
