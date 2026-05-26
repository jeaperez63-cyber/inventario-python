# Nombre del estudiante: Juan Esteban Alvarez Perez
# Grupo: 201
# Programa: Fundamentos de Programacion
# Código fuente: autoría propia

# Matriz de artículos
inventario = [
    ["A01", "Mouse", 5, 10],
    ["A02", "Teclado", 12, 10],
    ["A03", "Monitor", 3, 8],
    ["A04", "USB", 20, 15],
    ["A05", "Audífonos", 2, 6]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar pedidos
print("LISTA DE PEDIDOS\n")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("----------------------")