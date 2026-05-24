
menu = [
    ["Hamburguesa", "Comida", 32000],
    ["Papas Fritas", "Acompañamiento", 8000],
    ["Pizza Personal", "Comida", 28000],
    ["Jugo Natural", "Bebida", 5500],
    ["Gaseosa", "Bebida", 4500],
    ["Tres Leches", "Postre", 12000],
    ["Helado de fresa", "Postre", 4500],
    ["Lasaña", "Comida", 22000]
]
def calcular_precio_final(categoria_producto, precio_completo, categoria_objetivo, umbral_precio):
 
    if categoria_producto == categoria_objetivo and precio_completo > umbral_precio:
        descuento = precio_completo * 0.15
        precio_descuento = precio_completo - descuento
        return precio_descuento
    else:
       
        return precio_completo

categoria_promocion = "Comida"
umbral = 15000

print("==================================================")
print("       REPORTE DE PRECIOS Y PROMOCIONES           ")
print("==================================================")


for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_completo = producto[2]
    
    precio_descuento = calcular_precio_final(categoria, precio_completo, categoria_promocion, umbral)
    
    print(f"Producto:   {nombre}")
    print(f"Categoría:  {categoria}")
    print(f"Precio completo: ${precio_completo}")
    print(f"Precio final: ${precio_descuento}")
    print("-" * 50)
