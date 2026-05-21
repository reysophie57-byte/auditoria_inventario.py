# =========================================
# Fase 5 - Fundamentos de Programación
# Problema 3 - Auditoría de Inventario
# Estudiante: Sofía del Pilar Reyes Bernal
# Grupo: 213022_590
# =========================================

# Matriz de artículos
articulos = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 12, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 7, 7],
    [105, "USB", 2, 6]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Título principal
print("=================================")
print(" LISTA DE REABASTECIMIENTO ")
print("=================================")

# Recorrer matriz
for articulo in articulos:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamado de la función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
    print("=================================")

# Mensaje final
print("Proceso de auditoría finalizado correctamente.")