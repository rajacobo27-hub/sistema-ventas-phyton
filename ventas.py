class Producto:
  def __init__(self, nombre, precio, stock):
    self.nombre = nombre
    self.precio = precio
    self.stock = stock
    
class Venta:
  def __init__(self):
    self.carrito = []
    
def agregar_producto(self, producto, cantidad):
  if producto.stock >= cantidad:
    self.carrito.append({"producto": producto, "cantidad": cantidad})
    return True
  return False
  
def calcular_total(self):
  total = sum(item["producto"].precio * item["cantidad"] for item in self.carrito)
  return total
  
class Controlador:
  def __init__(self):
    self.producto_demo = Producto("Laptop", 800.00, 10)
    self.venta_actual = Venta()
    
def menu_principal(self):
  print("--- SISTEMA DE VENTAS V1.0 ---")
  print(f"Producto disponible: {self.producto_demo.nombre} - Precio: ${self.producto_demo.precio}")
  print("1. Agregar al carrito")
  print("2. Ver total de venta")
  print("3. Salir")
  if __name__ == "__main__":
    sistema = Controlador()
    # Ejecución simulada del menú
    sistema.menu_principal()
