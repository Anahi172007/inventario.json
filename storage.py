import json
from producto import Producto

class Storage:
    """
    Clase encargada de manejar la persistencia del inventario en un archivo JSON.
    """

    @staticmethod
    def guardar_inventario(productos: dict, archivo: str = "inventario.json"):
        """
        Guarda los productos del inventario en un archivo JSON.
        :param productos: Diccionario con los productos {id: Producto}
        :param archivo: Nombre del archivo JSON
        """
        try:
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump(
                    {pid: {"id": p.id, "nombre": p.nombre,
                           "cantidad": p.cantidad, "precio": p.precio}
                     for pid, p in productos.items()},
                    f, indent=4, ensure_ascii=False
                )
        except Exception as e:
            print(f"Error al guardar inventario: {e}")

    @staticmethod
    def cargar_inventario(archivo: str = "inventario.json") -> dict:
        """
        Carga los productos desde un archivo JSON.
        :param archivo: Nombre del archivo JSON
        :return: Diccionario con los productos {id: Producto}
        """
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {pid: Producto(**info) for pid, info in data.items()}
        except FileNotFoundError:
            print("No se encontró el archivo de inventario. Se iniciará vacío.")
            return {}
        except Exception as e:
            print(f"Error al cargar inventario: {e}")
            return {}
