"""Módulo que define la clase EvaluacionConduccion."""

from .conductor import Conductor
from .trayecto import Trayecto


class EvaluacionConduccion:
    """
    Representa la evaluación del desempeño de un conductor en un periodo dado.

    Recorre los trayectos y sus infracciones para calcular un puntaje,
    aplicando polimorfismo sobre calcular_gravedad() de cada infracción.
    """

    def __init__(
        self,
        conductor: Conductor,
        periodo: str,
        trayectos_evaluados: list[Trayecto],
        fecha_evaluacion: str,
    ) -> None:
        self.conductor = conductor
        self.periodo = periodo
        self.trayectos_evaluados = trayectos_evaluados
        self.fecha_evaluacion = fecha_evaluacion
        self.puntaje: float = 0.0

    def calcular_puntaje(self) -> float:
        """
        Descuenta puntos según la gravedad de cada infracción en los trayectos.

        Usa polimorfismo: llama calcular_gravedad() sin conocer el tipo concreto
        de infracción (ExcesoVelocidad, SemaforoRojo, MalParqueo).
        """
        puntaje = 100
        for trayecto in self.trayectos_evaluados:
            for infraccion in trayecto.infracciones:
                gravedad = infraccion.calcular_gravedad()
                if gravedad == "leve":
                    puntaje -= 5
                elif gravedad == "grave":
                    puntaje -= 15
                elif gravedad == "gravísima":
                    puntaje -= 30
        self.puntaje = max(0, puntaje)
        return self.puntaje

    def obtener_clasificacion(self) -> str:
        """Convierte el puntaje numérico a una etiqueta cualitativa."""
        if self.puntaje >= 90:
            return "Excelente"
        elif self.puntaje >= 70:
            return "Bueno"
        elif self.puntaje >= 50:
            return "Regular"
        else:
            return "Deficiente"

    def generar_reporte(self) -> str:
        """Genera un reporte completo del desempeño del conductor en el periodo."""
        total_infracciones = sum(
            len(t.infracciones) for t in self.trayectos_evaluados
        )
        total_km = sum(t.distancia_km for t in self.trayectos_evaluados)

        lineas = [
            "=" * 50,
            "     REPORTE DE EVALUACION DE CONDUCCION",
            "=" * 50,
            f"Conductor     : {self.conductor.nombre}",
            f"Cedula        : {self.conductor.cedula}",
            f"Periodo       : {self.periodo}",
            f"Fecha         : {self.fecha_evaluacion}",
            "-" * 50,
            f"Trayectos     : {len(self.trayectos_evaluados)}",
            f"Kilometros    : {total_km:.1f} km",
            f"Infracciones  : {total_infracciones}",
            "-" * 50,
            f"Puntaje       : {self.puntaje:.1f} / 100",
            f"Clasificacion : {self.obtener_clasificacion()}",
            "=" * 50,
        ]

        if total_infracciones > 0:
            lineas.append("Detalle de infracciones:")
            for trayecto in self.trayectos_evaluados:
                for inf in trayecto.infracciones:
                    gravedad = inf.calcular_gravedad()
                    lineas.append(
                        f"  [{gravedad.upper()}] {inf.__class__.__name__} "
                        f"— {inf.descripcion} ({trayecto.origen} -> {trayecto.destino})"
                    )
            lineas.append("=" * 50)

        return "\n".join(lineas)

    def to_dict(self) -> dict:
        """Serializa la evaluación a un diccionario apto para JSON."""
        return {
            "conductor": self.conductor.to_dict(),
            "periodo": self.periodo,
            "fecha_evaluacion": self.fecha_evaluacion,
            "puntaje": self.puntaje,
            "trayectos_evaluados": [t.to_dict() for t in self.trayectos_evaluados],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "EvaluacionConduccion":
        """Reconstruye una EvaluacionConduccion desde un diccionario."""
        conductor = Conductor.from_dict(data["conductor"])
        trayectos = [Trayecto.from_dict(t) for t in data["trayectos_evaluados"]]

        evaluacion = cls(
            conductor=conductor,
            periodo=data["periodo"],
            trayectos_evaluados=trayectos,
            fecha_evaluacion=data["fecha_evaluacion"],
        )
        evaluacion.puntaje = data["puntaje"]
        return evaluacion

    def __repr__(self) -> str:
        return (
            f"EvaluacionConduccion(conductor={self.conductor.nombre!r}, "
            f"periodo={self.periodo!r}, puntaje={self.puntaje})"
        )
