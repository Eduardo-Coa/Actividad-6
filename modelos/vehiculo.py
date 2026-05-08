+"""Módulo que define la clase abstracta Vehiculo."""

from abc import ABC, abstractmethod


class Vehiculo(ABC):
    """
    Clase abstracta que representa un vehículo de la flota.

    No puede instanciarse directamente. Cada subclase concreta debe
    implementar tipo_servicio() según el servicio que presta.
    """

    def __init__(
        self,
        placa: str,
        marca: str,
        modelo: str,
        anio: int,
    ) -> None:
        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.anio = anio

    @abstractmethod
    def tipo_servicio(self) -> str:
        """Retorna una descripción del tipo de servicio que presta el vehículo."""

    def mostrar_info(self) -> str:
        """Devuelve una descripción legible del vehículo."""
        return (
            f"Vehículo: {self.marca} {self.modelo} ({self.anio})\n"
            f"  Placa: {self.placa}\n"
            f"  Tipo de servicio: {self.tipo_servicio()}"
        )

    def to_dict(self) -> dict:
        """Serializa el vehículo a un diccionario apto para JSON."""
        return {
            "tipo": self.__class__.__name__,
            "placa": self.placa,
            "marca": self.marca,
            "modelo": self.modelo,
            "anio": self.anio,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Vehiculo":
        """
        Reconstruye el vehículo correcto según el campo 'tipo' del diccionario.

        Los imports son diferidos (dentro del método) para evitar
        importaciones circulares con los módulos de las subclases.
        """
        from .taxi import Taxi
        from .mensajeria import Mensajeria
        from .transporte_publico import TransportePublico

        tipo = data["tipo"]
        if tipo == "Taxi":
            return Taxi.from_dict(data)
        elif tipo == "Mensajeria":
            return Mensajeria.from_dict(data)
        elif tipo == "TransportePublico":
            return TransportePublico.from_dict(data)
        raise ValueError(f"Tipo de vehículo desconocido: {tipo!r}")

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(placa={self.placa!r}, marca={self.marca!r})"
