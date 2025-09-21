class Cliente:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.historial_compras = []

    def actualizar_info(self, direccion=None, telefono=None):
        if direccion:
            self.direccion = direccion
        if telefono:
            self.telefono = telefono

    def registrar_compra(self, mascota):
        self.historial_compras.append(mascota) # Agrega la mascota al historial de compras

    def __str__(self):
        return f"Cliente(nombre={self.nombre}, direccion={self.direccion}, telefono={self.telefono})"   
    