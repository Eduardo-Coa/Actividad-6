"""Módulo que define la clase Mensajeria."""

from .vehiculo import Vehiculo


class Mensajeria(Vehiculo):
    """Vehículo de reparto de paquetería y mensajería."""

    def __init__(
        self,
        placa: str,
        marca: str,
        modelo: str,
        anio: int,
        capacidad_carga_kg: float,
        empresa: str,
    ) -> None:
        super().__init__(placa, marca, modelo, anio)
        self.capacidad_carga_kg = capacidad_carga_kg
        self.empresa = empresa

    def tipo_servicio(self) -> str:
        return "Mensajería - reparto de paquetería"

    def mostrar_info(self) -> str:
        return (
            f"{super().mostrar_info()}\n"
            f"  Empresa: {self.empresa}\n"
            f"  Capacidad de carga: {self.capacidad_carga_kg} kg"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["capacidad_carga_kg"] = self.capacidad_carga_kg
        data["empresa"] = self.empresa
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Mensajeria":
        return cls(
            placa=data["placa"],
            marca=data["marca"],
            modelo=data["modelo"],
            anio=data["anio"],
            capacidad_carga_kg=data["capacidad_carga_kg"],
            empresa=data["empresa"],
        )
