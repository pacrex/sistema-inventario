# Changelog

Todos los cambios importantes del Sistema de Inventario se documentan en este archivo.

## [1.0.2] - 2026-12-05
### Corregido
- Se corrigió la asignación de la existencia en la clase Producto, que dejaba el valor en 0 en lugar de usar el valor recibido.

## [1.0.1] - 2026-12-05
### Nota
- Versión con error provocado para la práctica. Las pruebas fallaron y el workflow de liberación no publicó ningún paquete.

## [1.0.0] - 2026-12-05
### Agregado
- Clase Producto con código, nombre, precio y existencia.
- Búsqueda de productos por nombre.
- Pruebas unitarias del sistema.
- Workflows de Build, Pruebas y Liberación con GitHub Actions.