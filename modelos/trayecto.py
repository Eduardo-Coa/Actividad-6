"""Módulo que define la clase Trayecto."""

from .conductor import Conductor
from .vehiculo import Vehiculo
from .infraccion import Infraccion


class Trayecto:
    """
    Representa un recorrido realizado por un conductor en un vehículo.

    Actúa como intermediario entre Conductor y Vehiculo, y es el contenedor
    de las infracciones cometidas durante el recorrido (composición).
    """

    def __init__(
        self,
        origen: str,
        destino: str,
        fecha: str,
        distancia_km: float,
        duracion_min: int,
        conductor: Conductor,
        vehiculo: Vehiculo,
    ) -> None:
        self.origen = origen
        self.destino = destino
        self.fecha = fecha
        self.distancia_km = distancia_km
        self.duracion_min = duracion_min
        self.conductor = conductor
        self.vehiculo = vehiculo
        self.infracciones: list[Infraccion] = []

    def agregar_infraccion(self, infraccion: Infraccion) -> None:
        """Añade una infracción ocurrida durante este trayecto."""
        self.infracciones.append(infraccion)

    def calcular_velocidad_promedio(self) -> float:
        """Retorna la velocidad promedio en km/h. Retorna 0 si la duración es cero."""
        if self.duracion_min == 0:
            return 0.0
        return (self.distancia_km / self.duracion_min) * 60

    def mostrar_info(self) -> str:
        """Devuelve una descripción completa del trayecto."""
        lineas = [
            f"Trayecto: {self.origen} -> {self.destino}",
            f"  Fecha: {self.fecha}",
            f"  Distancia: {self.distancia_km} km",
            f"  Duración: {self.duracion_min} min",
            f"  Velocidad promedio: {self.calcular_velocidad_promedio():.1f} km/h",
            f"  Conductor: {self.conductor.nombre} (C.C. {self.conductor.cedula})",
            f"  Vehículo: {self.vehiculo.marca} {self.vehiculo.modelo} — {self.vehiculo.placa}",
        ]
        if self.infracciones:
            lineas.append(f"  Infracciones ({len(self.infracciones)}):")
            for inf in self.infracciones:
                lineas.append(f"    [{inf.calcular_gravedad().upper()}] {inf.__class__.__name__} — {inf.descripcion}")
        else:
            lineas.append("  Infracciones: ninguna")
        return "\n".join(lineas)

    def to_dict(self) -> dict:
        """Serializa el trayecto a un diccionario apto para JSON."""
        return {
            "origen": self.origen,
            "destino": self.destino,
            "fecha": self.fecha,
            "distancia_km": self.distancia_km,
            "duracion_min": self.duracion_min,
            "conductor": self.conductor.to_dict(),
            "vehiculo": self.vehiculo.to_dict(),
            "infracciones": [inf.to_dict() for inf in self.infracciones],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Trayecto":
        """Reconstruye un Trayecto con sus objetos anidados desde un diccionario."""
        conductor = Conductor.from_dict(data["conductor"])
        vehiculo = Vehiculo.from_dict(data["vehiculo"])

        infracciones = [
            Infraccion.from_dict(inf_data)
            for inf_data in data["infracciones"]
        ]

        trayecto = cls(
            origen=data["origen"],
            destino=data["destino"],
            fecha=data["fecha"],
            distancia_km=data["distancia_km"],
            duracion_min=data["duracion_min"],
            conductor=conductor,
            vehiculo=vehiculo,
        )
        trayecto.infracciones = infracciones
        return trayecto

    def __repr__(self) -> str:
        return f"Trayecto(origen={self.origen!r}, destino={self.destino!r}, fecha={self.fecha!r})"
