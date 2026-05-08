"""Módulo que define la clase Taxi."""

from .vehiculo import Vehiculo


class Taxi(Vehiculo):
    """Vehículo de servicio urbano de pasajeros, afiliado a una empresa de taxis."""

    def __init__(
        self,
        placa: str,
        marca: str,
        modelo: str,
        anio: int,
        numero_movil: str,
        empresa_afiliada: str,
    ) -> None:
        super().__init__(placa, marca, modelo, anio)
        self.numero_movil = numero_movil
        self.empresa_afiliada = empresa_afiliada

    def tipo_servicio(self) -> str:
        return "Taxi - servicio urbano de pasajeros"

    def mostrar_info(self) -> str:
        return (
            f"{super().mostrar_info()}\n"
            f"  Móvil: {self.numero_movil}\n"
            f"  Empresa afiliada: {self.empresa_afiliada}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["numero_movil"] = self.numero_movil
        data["empresa_afiliada"] = self.empresa_afiliada
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Taxi":
        return cls(
            placa=data["placa"],
            marca=data["marca"],
            modelo=data["modelo"],
            anio=data["anio"],
            numero_movil=data["numero_movil"],
            empresa_afiliada=data["empresa_afiliada"],
        )
