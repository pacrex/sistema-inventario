import os
import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from Producto import Producto
from busqueda import buscar_productos


class TestProducto(unittest.TestCase):
    def setUp(self):
        self.producto = Producto("P001", "Teclado USB", 350.0, 25)

    def test_datos_del_producto(self):
        self.assertEqual(self.producto.codigo, "P001")
        self.assertEqual(self.producto.nombre, "Teclado USB")
        self.assertEqual(self.producto.precio, 350.0)
        self.assertEqual(self.producto.existencia, 25)

    def test_mostrar_informacion(self):
        salida = StringIO()
        with redirect_stdout(salida):
            self.producto.mostrar_informacion()
        self.assertIn("P001", salida.getvalue())
        self.assertIn("Teclado USB", salida.getvalue())

    def test_buscar_por_nombre(self):
        inventario = [self.producto, Producto("P002", "Mouse", 220.0, 40)]
        resultado = buscar_productos(inventario, "mouse")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0].codigo, "P002")


if __name__ == "__main__":
    unittest.main()