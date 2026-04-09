def obtener_productos():
    return [ #aquí se retorna la lista de los productos disponibles
        {"id": 1, "nombre": "Plancha", "precio": 200000},
        {"id": 2, "nombre": "Rizadora", "precio": 180000},
        {"id": 3, "nombre": "Cepillo electrico", "precio": 100000},
        {"id": 4, "nombre": "Secador 4 en 1", "precio": 250000}
    ]

def mostrar_catalogo():
    print("\n--- Catálogo de Productos ---")
    for p in obtener_productos():
        print(f"{p['id']}. {p['nombre']} - ${p['precio']}")
#acá se toma elemento por elemento y los muestra en listas
