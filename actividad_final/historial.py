registro_ventas = [] #lista que guarda otra listas dentro ella

def registrar_compra(lista_pedido): #recibe los productos que estaban en el carrito
    if not lista_pedido: #verifica que el carrito no esté vacio
        print("No hay nada que comprar.")
        return
#lista_pedido es una copia del pedido actual
#sin esta copia al borrar el carrito tambien se borra el historial
    
    # Guardamos una copia del pedido en el historial
    registro_ventas.append(list(lista_pedido)) #guarda esa copia en la lista vacia registro_ventas
    print("Compra finalizada con éxito y registrada en el historial.")

def ver_historial():
    if not registro_ventas:
        print("\nNo hay compras registradas en el historial.")
        return
    
    print("\n--- Historial de Compras ---")
    for idx, compra in enumerate(registro_ventas, 1): 
        print(f"\nCompra #{idx}:")
        total_venta = 0
        for item in compra:
            print(f"- {item['nombre']} | Cant: {item['cantidad']} \n| Unitario: ${item['precio_u']} | Total: ${item['total']}")
            total_venta += item['total']
        print(f"Valor Total de esta compra: ${total_venta}")

#registro_ventas es la lista de todas las compras
#enumerate toma la lista y le asigna una posicion (iniciando en 1) a los elementos de la lista
# idx guarda la posicion de estos elementos