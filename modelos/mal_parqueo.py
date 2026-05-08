"""Módulo que define la clase MalParqueo."""

from .infraccion import Infraccion


class MalParqueo(Infraccion):
    """Infracción por estacionar en un lugar prohibido o inadecuado."""

    ZONAS_GRAVISIMAS = {"frente a hidrante", "paradero de bus", "rampa de discapacitados"}
    ZONAS_GRAVES = {"zona amarilla", "sobre andén", "doble fila"}

    def __init__(
        self,
        fecha: str,
        monto: float,
        descripcion: str,
        ubicacion: str,
        tipo_zona: str,
        vehiculo_inmovilizado: bool,
        tiempo_estacionado: float,
    ) -> None:
        super().__init__(fecha, monto, descripcion, ubicacion)
        self.tipo_zona = tipo_zona
        self.vehiculo_inmovilizado = vehiculo_inmovilizado
        self.tiempo_estacionado = tiempo_estacionado

    def calcular_gravedad(self) -> str:
        if self.tipo_zona in self.ZONAS_GRAVISIMAS:
            gravedad = "gravísima"
        elif self.tipo_zona in self.ZONAS_GRAVES:
            gravedad = "grave"
        else:
            gravedad = "leve"

        if self.vehiculo_inmovilizado and gravedad == "leve":
            gravedad = "grave"

        if self.tiempo_estacionado > 60 and gravedad == "leve":
            gravedad = "grave"

        return gravedad

    def mostrar_info(self) -> str:
        inmovilizado = "Sí" if self.vehiculo_inmovilizado else "No"
        return (
            f"{super().mostrar_info()}\n"
            f"  Tipo de zona: {self.tipo_zona}\n"
            f"  Tiempo estacionado: {self.tiempo_estacionado} minutos\n"
            f"  Vehículo inmovilizado: {inmovilizado}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["tipo_zona"] = self.tipo_zona
        data["vehiculo_inmovilizado"] = self.vehiculo_inmovilizado
        data["tiempo_estacionado"] = self.tiempo_estacionado
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "MalParqueo":
        return cls(
            fecha=data["fecha"],
            monto=data["monto"],
            descripcion=data["descripcion"],
            ubicacion=data["ubicacion"],
            tipo_zona=data["tipo_zona"],
            vehiculo_inmovilizado=data["vehiculo_inmovilizado"],
            tiempo_estacionado=data["tiempo_estacionado"],
        )
