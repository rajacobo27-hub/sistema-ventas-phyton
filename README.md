# 🛒 Sistema de Ventas en Python

Este proyecto ha sido desarrollado en el marco de la asignatura de Análisis y Diseño de Sistemas.
Su propósito es gestionar el inventario y transacciones de un sistema de ventas básico.

## ✨ Funcionalidades del Sistema
- Registro de productos, incluyendo control de precios y existencias (stock).
- Simulación de un carrito de compras interactivo.
- Cálculo de importes totales, subtotales e impuestos aplicables.
  
## 📐 Arquitectura y Estructura del Código
El sistema implementa una separación de responsabilidades estructurada en el archivo `ventas.py`:
```python
class Producto: # Entidad que gestiona los atributos del artículo.
class Venta: # Clase encargada de la lógica del carrito y transacciones.
class Controlador: # Componente que administra el flujo del menú principal.
```
