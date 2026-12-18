# modelos/producto.py

class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, nombre: str, precio: float, categoria: str, disponible: bool = True):
        # Atributos básicos del producto
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza si el producto está disponible o agotado."""
        self.disponible = disponible

    def __str__(self) -> str:
        # Representación legible del objeto en texto
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.categoria}] {self.nombre} - ${self.precio:.2f} ({estado})"

