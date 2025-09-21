
from clases import mascota
from clases.mascota import Perro, Gato  
from clases.cliente import Cliente
from clases.venta import Venta
from clases.inventario import Inventario
from clases.producto import Producto


def registrar_mascota():
    tipo=input("Ingrese el tipo de mascota (Perro/Gato): ").strip().lower()
    nombre=input("Ingrese el nombre de la mascota: ")
    edad=int(input("Ingrese la edad de la mascota: "))
    salud=input("Ingrese el estado de salud de la mascota: ")
    precio=float(input("Precio de la mascota: "))

    if tipo == "perro":
        raza=input("Ingrese la raza del perro: ")
        nivel_energia=input("Ingrese el nivel de energía del perro (Bajo/Medio/Alto): ")
        return Perro(nombre, edad, salud, precio, raza, nivel_energia)    
    
    elif tipo == "gato":    
        raza=input("Ingrese la raza del gato: ")
        independencia=input("Ingrese el nivel de independencia del gato (Bajo/Medio/Alto): ")
        return Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("Tipo de mascota no válido. Intente de nuevo.")
        return None 
    
    return mascota


def registrar_cliente():
    
    nombre=input("Ingrese el nombre del cliente: ")
    direccion=input("Ingrese la dirección del cliente: ")
    telefono=input("Ingrese el teléfono del cliente: ")
    cliente = Cliente(nombre, direccion, telefono)
    return cliente

def registrar_producto():
    nombre=input("Ingrese el nombre del producto: ")
    categoria=input("Ingrese la categoria del producto: ")
    precio=float(input("Ingrese el precio del producto: "))
    cantidad=int(input("Ingrese la cantidad del producto: "))
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto


def registrar_venta(clientes, inventario):
    nombre_cliente = input("Ingrese el nombre del cliente: ")
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None)
    if not cliente:
        print("Cliente no encontrado. Registre al cliente primero.")
        return
    
    productos = []

    while True:
        nombre_producto = input("Nombre del producto (deje vacio para finalizar): ")
        if not nombre_producto:
            break   
        producto = next((p for p in inventario.productos if p.nombre == nombre_producto), None)
        if producto:
            productos.append(producto)
        else:
            print("Producto no encontrado en el inventario.")
    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("La venta ha sido registrada con exito")
    else:
        print("No se registraron productos para la venta.")

def mostrar_menu():
    print("\n--- Menú de la Tienda de Mascotas ---")
    print("1. Registrar Mascota")
    print("2. Registrar Cliente")
    print("3. Registrar Producto")
    print("4. Registrar Venta")
    print("5. Mostrar info sobre Mascotas")
    print("6. Mostrar info sobre Clientes")
    print("7. Mostrar info sobre Productos")
    print("8. Generar Alerta de inventario")
    print("9. Salir")

def main():
    mascotas = []
    clientes = []
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == '1':
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print("Mascota registrada con éxito.")
        elif opcion == '2':
            cliente = registrar_cliente()
            clientes.append(cliente)
            print("Cliente registrado con éxito.")
        elif opcion == '3':
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("Producto registrado con éxito.")
        elif opcion == '4':
            registrar_venta(clientes, inventario)      
        elif opcion == '5':
            for m in mascotas:
                print(m.mostrar_info()) 
        elif opcion == '6':
            for c in clientes:
                print(c)    
        elif opcion == '7':
            for p in inventario.productos:
                print(f"Producto: {p.nombre}, Categoria: {p.categoria}, Precio: ${p.precio}, Cantidad: {p.cantidad}")
        elif opcion == '8':
            umbral = int(input("Ingrese el umbral mínimo para alertas de inventario: "))
            print(inventario.generar_alerta(umbral))    
        elif opcion == '9':
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")    

if __name__ == "__main__":
    main()
           
                                  
        

 


