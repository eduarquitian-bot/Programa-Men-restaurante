# Programa-Men-restaurante
Programa para fase final fundamentos de programación. 
# Matriz de productos: [Nombre, Categoría, Precio Base]
menu = [
    ["Hamburguesa", "Comida Rápida", 30000],
    ["Pizza", "Comida Rápida", 35000],
    ["Ensalada", "Saludable", 12000],
    ["Sopa", "Saludable", 20100],
    ["Jugo Natural", "Bebida", 8000],
    ["Café", "Bebida", 6000]
]

# Categoría objetivo y umbral
categoria_objetivo = "Comida Rápida"
umbral_precio = 20000

# Función para calcular precio final
def calcular_precio_final(producto):
    nombre, categoria, precio_base = producto
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * 0.85  # aplica 15% descuento
    else:
        precio_final = precio_base
    return precio_final

# Mostrar resultados
print("Menú con promoción aplicada:\n")
for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final(producto)
    print(f"{nombre} ({categoria}) - Precio base: ${precio_base} - Precio final: ${precio_final:.0f}") 
