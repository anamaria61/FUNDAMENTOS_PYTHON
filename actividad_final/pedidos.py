carrito = [] #esta lista vacía como está fuera de las funciones, 
# permiten que estas modifiquen y agreguen datos a la lista

def agregar_al_pedido(id_prod, cantidad):
    import productos #acá se importa el modulo producos
    lista = productos.obtener_productos() #se llama la función del modulo productos
    
    for p in lista: #para producto en lista
        if p['id'] == id_prod: #Compara que el id escrito en producto este en la lista
            item = {
                "nombre": p['nombre'],
                "cantidad": cantidad,
                "precio_u": p['precio'],
                "total": p['precio'] * cantidad #se multiplica el precio por la cantidad de producto "llevado"
            }
            carrito.append(item) #agrega el resultado dentro de la lista vacia
            print(f"{p['nombre']} añadido al pedido.")
            return
    print("Producto no encontrado.")

def ver_pedido_actual():
    if not carrito: #si el carrito está vacío:
        print("\nEl pedido está vacío.")
        return
    
    print("\n--- Mi Pedido Actual ---")
    total_compra = 0 #es un acumulador, se le van sumando los totales de los productos
    for i in carrito:
        print(f"{i['nombre']} x{i['cantidad']} | Subtotal: ${i['total']}")
        total_compra += i['total'] #Aca se acumula la "plata", el dinero
    print(f"TOTAL A PAGAR: ${total_compra}")