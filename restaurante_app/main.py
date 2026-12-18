# main.py (prueba directa sin depender de rutas)

class Producto:
    def __init__(self, nombre: str, precio: float, categoria: str, disponible: bool = True):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.disponible = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.categoria}] {self.nombre} - ${self.precio:.2f} ({estado})"


class Cliente:
    def __init__(self, nombre: str, telefono: str):
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos = []

    def registrar_pedido(self, descripcion_pedido: str) -> None:
        self.pedidos.append(descripcion_pedido)

    def __str__(self) -> str:
        return f"Cliente: {self.nombre} | Tel: {self.telefono} | Pedidos: {len(self.pedidos)}"


class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto: Producto) -> None:
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        self.clientes.append(cliente)

    def asignar_pedido_a_cliente(self, nombre_cliente: str, nombre_producto: str) -> bool:
        cliente_encontrado = next((c for c in self.clientes if c.nombre.lower() == nombre_cliente.lower()), None)
        producto_encontrado = next((p for p in self.productos if p.nombre.lower() == nombre_producto.lower()), None)

        if cliente_encontrado and producto_encontrado:
            if not producto_encontrado.disponible:
                print(f"Aviso: '{producto_encontrado.nombre}' está agotado.")
                return False
            cliente_encontrado.registrar_pedido(producto_encontrado.nombre)
            return True

        print("No se pudo registrar el pedido: verifique cliente o producto.")
        return False

    def mostrar_resumen(self) -> None:
        print(f"=== {self.nombre.upper()} ===")
        print("\n--- Menú de Productos ---")
        for i, prod in enumerate(self.productos, start=1):
            print(f"{i}. {prod}")
        print("\n--- Clientes Registrados ---")
        for i, cli in enumerate(self.clientes, start=1):
            print(f"{i}. {cli}")
            if cli.pedidos:
                print(f"   Pedidos: {', '.join(cli.pedidos)}")


def main() -> None:
    restaurante = Restaurante("Asados MM")
    restaurante.agregar_producto(Producto("Encebollado", 4.50, "Plato fuerte", disponible=True))
    restaurante.agregar_producto(Producto("Jugo de maracuyá", 1.75, "Bebida", disponible=True))
    restaurante.agregar_producto(Producto("Seco de pollo", 5.00, "Plato fuerte", disponible=False))

    restaurante.registrar_cliente(Cliente("María Palacios", "0998235683"))
    restaurante.registrar_cliente(Cliente("Hugo Garcia", "0982518234"))

    restaurante.asignar_pedido_a_cliente("María Palacios", "Encebollado")
    restaurante.asignar_pedido_a_cliente("María Palacios", "Jugo de maracuyá")
    restaurante.asignar_pedido_a_cliente("Hugo Garcia", "Seco de pollo")

    restaurante.mostrar_resumen()


if __name__ == "__main__":
    main()

