import productos
import pedidos
import historial

def menu():
    while True:
        print("\n========= TIENDA PYTHON =========")
        print("1. Ver productos")
        print("2. Agregar al pedido")
        print("3. Listar mi pedido")
        print("4. Finalizar compra (Pagar)")
        print("5. Ver historial de compras")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            productos.mostrar_catalogo()
        
        elif opcion == "2":
            productos.mostrar_catalogo()
            try:
                id_p = int(input("Ingrese el ID del producto: "))
                cant = int(input("Ingrese la cantidad: "))
                pedidos.agregar_al_pedido(id_p, cant)
            except ValueError:
                print("Por favor, ingrese números válidos.")

        elif opcion == "3":
            pedidos.ver_pedido_actual()

        elif opcion == "4":
            historial.registrar_compra(pedidos.carrito) #se pasa la informacion del carrito
            pedidos.carrito.clear() # Se limpia el carrito despues de la compra

        elif opcion == "5":
            historial.ver_historial()

        elif opcion == "6":
            print("¡Gracias por su visita!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()