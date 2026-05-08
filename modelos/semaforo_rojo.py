"""Módulo que define la clase SemaforoRojo."""

from .infraccion import Infraccion


class SemaforoRojo(Infraccion):
    """Infracción por cruzar un semáforo en rojo."""

    def __init__(
        self,
        fecha: str,
        monto: float,
        descripcion: str,
        ubicacion: str,
        tiempo_en_rojo: int,
        con_camara: bool,
    ) -> None:
        super().__init__(fecha, monto, descripcion, ubicacion)
        self.tiempo_en_rojo = tiempo_en_rojo
        self.con_camara = con_camara

    def calcular_gravedad(self) -> str:
        if self.tiempo_en_rojo <= 2:
            return "leve"
        elif self.tiempo_en_rojo <= 5:
            return "grave"
        else:
            return "gravísima"

    def mostrar_info(self) -> str:
        deteccion = "cámara" if self.con_camara else "agente de tránsito"
        return (
            f"{super().mostrar_info()}\n"
            f"  Tiempo en rojo: {self.tiempo_en_rojo} segundos\n"
            f"  Detectada por: {deteccion}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["tiempo_en_rojo"] = self.tiempo_en_rojo
        data["con_camara"] = self.con_camara
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "SemaforoRojo":
        return cls(
            fecha=data["fecha"],
            monto=data["monto"],
            descripcion=data["descripcion"],
            ubicacion=data["ubicacion"],
            tiempo_en_rojo=data["tiempo_en_rojo"],
            con_camara=data["con_camara"],
        )
