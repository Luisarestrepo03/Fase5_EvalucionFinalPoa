# Matriz: [codigo, nombre, stock actual, stock minimo]

inventario = [
    [101, "Iphone 15", 15, 20],
    [102, "Iphone 15ProMax", 30, 25], 
    [103,  "Iphone 16", 8, 15],
    [104, "Samsung Galaxy S23", 10, 15],
    [105, "Google Pixel 8", 5, 12],
]

#funciones

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


print("Lista de pedidos")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("Articulo:", nombre)
    print("cantidad a pedir:", cantidad)
    print("-----------------------------")

