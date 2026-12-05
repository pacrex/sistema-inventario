from Producto import Producto


def buscar_productos(productos, texto):
    """Devuelve los productos cuyo nombre o código contiene el texto."""
    texto = texto.lower()
    return [
        p for p in productos
        if texto in p.nombre.lower() or texto in p.codigo.lower()
    ]


if __name__ == "__main__":
    inventario = [
        Producto("P001", "Teclado USB", 350.0, 25),
        Producto("P002", "Mouse inalámbrico", 220.0, 40),
        Producto("P003", "Monitor 24 pulgadas", 2800.0, 10),
    ]
    for producto in buscar_productos(inventario, "mouse"):
        producto.mostrar_informacion()