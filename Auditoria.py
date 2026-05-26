# ============================================
# PROBLEMA 3 - AUDITORÍA DE INVENTARIO
# Estudiante: Manuel Alejandro Aranda Pillimue
# Curso: Fundamentos de Programación - 213022
# Fase 5 - Evaluación Final POA
# Descripción: Este programa evalúa el inventario de una tienda y determina cuánto se debe pedir de cada artículo.


# FUNCIÓN para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    """
    Esta función recibe el stock actual y el stock mínimo de un artículo.
    Devuelve la cantidad exacta que se debe pedir.
    """
    if stock_actual < stock_minimo:
        # Si falta stock, pedir la diferencia
        return stock_minimo - stock_actual
    else:
        # Si hay suficiente stock, no pedir nada
        return 0


# MATRIZ_DE_INVENTARIO
# Cada fila es: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    [201, "Cuaderno", 8, 15],
    [202, "Lápiz", 25, 10],
    [203, "Borrador", 3, 5],
    [204, "Regla", 10, 10],
    [205, "Marcador", 2, 8]
]


# MOSTRAR_RESULTADOS
print("=" * 50)
print("        LISTA DE PEDIDOS - INVENTARIO")
print("=" * 50)
print()

# Recorremos cada artículo de la matriz
for articulo in inventario:
    # Extraemos los datos de cada artículo
    codigo = articulo[0]      # Código del artículo
    nombre = articulo[1]       # Nombre del artículo
    stock_actual = articulo[2] # Stock actual
    stock_minimo = articulo[3] # Stock mínimo requerido
    
    # Llamamos a la función para saber cuánto pedir
    cantidad = calcular_pedido(stock_actual, stock_minimo)
    
    # Mostramos el resultado
    if cantidad > 0:
        print(f"{nombre} (Código: {codigo}) -> Pedir: {cantidad} unidades")
    else:
        print(f"{nombre} (Código: {codigo}) -> Stock suficiente (0 unidades)")

print()
print("=" * 50)
print("Fin de la auditoría")
