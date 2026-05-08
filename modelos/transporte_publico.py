"""Módulo que define la clase TransportePublico."""

from .vehiculo import Vehiculo


class TransportePublico(Vehiculo):
    """Vehículo de transporte público en ruta fija de pasajeros."""

    def __init__(
        self,
        placa: str,
        marca: str,
        modelo: str,
        anio: int,
        numero_ruta: str,
        capacidad_pasajeros: int,
    ) -> None:
        super().__init__(placa, marca, modelo, anio)
        self.numero_ruta = numero_ruta
        self.capacidad_pasajeros = capacidad_pasajeros

    def tipo_servicio(self) -> str:
        return "Transporte público - ruta fija de pasajeros"

    def mostrar_info(self) -> str:
        return (
            f"{super().mostrar_info()}\n"
            f"  Ruta: {self.numero_ruta}\n"
            f"  Capacidad de pasajeros: {self.capacidad_pasajeros}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["numero_ruta"] = self.numero_ruta
        data["capacidad_pasajeros"] = self.capacidad_pasajeros
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "TransportePublico":
        return cls(
            placa=data["placa"],
            marca=data["marca"],
            modelo=data["modelo"],
            anio=data["anio"],
            numero_ruta=data["numero_ruta"],
            capacidad_pasajeros=data["capacidad_pasajeros"],
        )
