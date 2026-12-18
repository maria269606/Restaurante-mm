# modelos/cliente.py

class Cliente:
    """Representa a un cliente del restaurante."""

    def __init__(self, nombre: str, telefono: str):
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos = []

    def registrar_pedido(self, descripcion_pedido: str) -> None:
        """Registra un pedido asociado al cliente."""
        self.pedidos.append(descripcion_pedido)

    def __str__(self) -> str:
        return f"Cliente: {self.nombre} | Tel: {self.telefono} | Pedidos: {len(self.pedidos)}"

