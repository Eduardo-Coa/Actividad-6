"""Módulo que define la clase ExcesoVelocidad."""

from .infraccion import Infraccion


class ExcesoVelocidad(Infraccion):
    """Infracción por conducir por encima del límite de velocidad permitido."""

    def __init__(
        self,
        fecha: str,
        monto: float,
        descripcion: str,
        ubicacion: str,
        velocidad_registrada: float,
        velocidad_limite: float,
    ) -> None:
        super().__init__(fecha, monto, descripcion, ubicacion)
        self.velocidad_registrada = velocidad_registrada
        self.velocidad_limite = velocidad_limite

    def calcular_gravedad(self) -> str:
        exceso = self.velocidad_registrada - self.velocidad_limite
        porcentaje = (exceso / self.velocidad_limite) * 100
        if porcentaje <= 20:
            return "leve"
        elif porcentaje <= 50:
            return "grave"
        else:
            return "gravísima"

    def mostrar_info(self) -> str:
        return (
            f"{super().mostrar_info()}\n"
            f"  Velocidad registrada: {self.velocidad_registrada} km/h\n"
            f"  Velocidad límite: {self.velocidad_limite} km/h"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["velocidad_registrada"] = self.velocidad_registrada
        data["velocidad_limite"] = self.velocidad_limite
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "ExcesoVelocidad":
        return cls(
            fecha=data["fecha"],
            monto=data["monto"],
            descripcion=data["descripcion"],
            ubicacion=data["ubicacion"],
            velocidad_registrada=data["velocidad_registrada"],
            velocidad_limite=data["velocidad_limite"],
        )
