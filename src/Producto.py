class Producto:
    """Representa un producto del sistema de inventario."""

    def __init__(self, codigo, nombre, precio, existencia):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.existencia = existencia

    def mostrar_informacion(self):
        print("Código:", self.codigo)
        print("Nombre:", self.nombre)
        print("Precio: $", self.precio)
        print("Unidades en inventario:", self.existencia)


if __name__ == "__main__":
    producto = Producto("P001", "Teclado USB", 350.0, 25)
    producto.mostrar_informacion()