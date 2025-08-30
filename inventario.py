from producto import Producto
from storage import Storage

class Inventario:
    """
    Clase que gestiona la colección de productos del inventario.
    Usa un diccionario para búsquedas rápidas por ID.
    """

    def __init__(self):
        self.productos = Storage.cargar_inventario()

    def guardar(self):
        Storage.guardar_inventario(self.productos)

    def añadir_producto(self, producto: Producto):
        if producto.id in self.productos:
            print("❌ Ya existe un producto con ese ID.")
        else:
            self.productos[producto.id] = producto
            self.guardar()
            print("✅ Producto añadido con éxito.")

    def eliminar_producto(self, id: str):
        if id in self.productos:
            del self.productos[id]
            self.guardar()
            print("✅ Producto eliminado con éxito.")
        else:
            print("❌ No se encontró un producto con ese ID.")

    def actualizar_producto(self, id: str, cantidad=None, precio=None):
        if id in self.productos:
            if cantidad is not None:
                self.productos[id].cantidad = cantidad
            if precio is not None:
                self.productos[id].precio = precio
            self.guardar()
            print("✅ Producto actualizado con éxito.")
        else:
            print("❌ No se encontró un producto con ese ID.")

    def buscar_producto(self, nombre: str):
        encontrados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        if encontrados:
            for p in encontrados:
                print(p)
        else:
            print("❌ No se encontraron productos con ese nombre.")

    def mostrar_todos(self):
        if self.productos:
            print("\n📦 Inventario completo:")
            for p in self.productos.values():
                print(p)
        else:
            print("⚠️ El inventario está vacío.")
