class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

class Inventario:
    def __init__(self):
        self.productos = {}  # Diccionario para búsquedas rápidas
        self.contador = 1

    def agregar_producto(self, nombre, cantidad, precio):
        producto = Producto(self.contador, nombre, cantidad, precio)
        self.productos[self.contador] = producto
        self.contador += 1

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]

    def actualizar_producto(self, id_producto, nombre, cantidad, precio):
        if id_producto in self.productos:
            producto = self.productos[id_producto]
            producto.nombre = nombre
            producto.cantidad = cantidad
            producto.precio = precio

    def mostrar_productos(self):
        return list(self.productos.values())

    def buscar_producto(self, nombre):
        return [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]