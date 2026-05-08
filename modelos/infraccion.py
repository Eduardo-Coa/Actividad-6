"""Módulo que define la clase abstracta Infraccion."""

from abc import ABC, abstractmethod


class Infraccion(ABC):
    """
    Clase abstracta que representa una infracción de tránsito registrada en un trayecto.

    No puede instanciarse directamente. Cada subclase concreta debe
    implementar calcular_gravedad() con su propia lógica.
    """

    def __init__(
        self,
        fecha: str,
        monto: float,
        descripcion: str,
        ubicacion: str,
    ) -> None:
        self.fecha = fecha
        self.monto = monto
        self.descripcion = descripcion
        self.ubicacion = ubicacion

    @abstractmethod
    def calcular_gravedad(self) -> str:
        """Retorna la gravedad de la infracción: 'leve', 'grave' o 'gravísima'."""

    def mostrar_info(self) -> str:
        """Devuelve una descripción legible de la infracción."""
        return (
            f"  Fecha: {self.fecha}\n"
            f"  Descripción: {self.descripcion}\n"
            f"  Ubicación: {self.ubicacion}\n"
            f"  Monto: ${self.monto:,.2f}\n"
            f"  Gravedad: {self.calcular_gravedad()}"
        )

    def to_dict(self) -> dict:
        """Serializa la infracción a un diccionario apto para JSON."""
        return {
            "tipo": self.__class__.__name__,
            "fecha": self.fecha,
            "monto": self.monto,
            "descripcion": self.descripcion,
            "ubicacion": self.ubicacion,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Infraccion":
        """
        Reconstruye la subclase correcta según el campo 'tipo' del diccionario.

        Los imports son diferidos para evitar importaciones circulares.
        """
        from .exceso_velocidad import ExcesoVelocidad
        from .semaforo_rojo import SemaforoRojo
        from .mal_parqueo import MalParqueo

        tipo = data["tipo"]
        if tipo == "ExcesoVelocidad":
            return ExcesoVelocidad.from_dict(data)
        elif tipo == "SemaforoRojo":
            return SemaforoRojo.from_dict(data)
        elif tipo == "MalParqueo":
            return MalParqueo.from_dict(data)
        raise ValueError(f"Tipo de infracción desconocido: {tipo!r}")

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(fecha={self.fecha!r}, gravedad={self.calcular_gravedad()!r})"
