class Inventario:
    def __init__(self):
        self.productos = []
    
    def agregar_producto(self, producto):
        self.productos.append(producto)

    def actualizar_inventario(self, nombre, cantidad):
        for prod in self.productos:
            if prod.nombre == nombre:
                prod.actualizar_cantidad(cantidad)
                return f"Inventario actualizado: {prod}"
        return "Producto no encontrado" 

    def generar_alerta(self,umbral_min):
        alertas = [prod.nombre for prod in self.productos if prod.cantidad < umbral_min]
        return f"Productos con bajo inventario: {', '.join(alertas)}" if alertas else "No hay productos con bajo inventario"
    
    
    