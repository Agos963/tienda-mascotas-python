import datetime


class Venta:
    def __init__(self,cliente,lista_prod):
        self.cliente = cliente
        self.lista_prod = lista_prod
        self.fecha = datetime.datetime.now()
        self.total = self.calcular_total()

    def calcular_total(self):
        return sum(prod.precio * prod.cantidad for prod in self.lista_prod)
    
    def registrar_venta(self):
        self.cliente.registrar_compra(self.lista_prod)
        # Aquí podrías agregar lógica para guardar la venta en una base de datos o archivo
        return f"Venta registrada: {self.mostrar_info()}"
    
    def mostrar_info(self):
        productos_info = ', '.join([f"{prod.nombre} (x{prod.cantidad})" for prod in self.lista_prod])
        return f"Cliente: {self.cliente.nombre}, Productos: [{productos_info}], Total: ${self.total}, Fecha: {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}"