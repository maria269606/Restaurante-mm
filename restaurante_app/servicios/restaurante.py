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
        for i, prod in enumerate(self.productos, start=1):
            print(f"{i}. {prod}")
        for i, cli in enumerate(self.clientes, start=1):
            print(f"{i}. {cli}")


if __name__ == "__main__":
    demo = Restaurante("Prueba Directa")
    demo.agregar_producto(Producto("Jugo", 2.0, "Bebida"))
    demo.registrar_cliente(Cliente("Maria", "0982518234"))
    demo.asignar_pedido_a_cliente("Maria", "Jugo")
    demo.mostrar_resumen()

