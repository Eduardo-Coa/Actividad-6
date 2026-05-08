"""Módulo que define la clase GestorArchivos para persistencia en JSON."""

import json
import os

from modelos.conductor import Conductor
from modelos.vehiculo import Vehiculo
from modelos.infraccion import Infraccion
from modelos.trayecto import Trayecto
from modelos.evaluacion import EvaluacionConduccion


class GestorArchivos:
    """
    Maneja la persistencia del sistema en un único archivo JSON.

    """

    def __init__(self, ruta_archivo: str = "datos.json") -> None:
        self.ruta_archivo = ruta_archivo

    def archivo_existe(self) -> bool:
        """Retorna True si el archivo de datos ya existe en disco."""
        return os.path.exists(self.ruta_archivo)

    def guardar_todo(
        self,
        conductores: list[Conductor],
        trayectos: list[Trayecto],
        evaluaciones: list[EvaluacionConduccion],
    ) -> None:
        """Serializa y guarda todos los datos en el archivo JSON."""
        datos = {
            "conductores": [c.to_dict() for c in conductores],
            "trayectos": [t.to_dict() for t in trayectos],
            "evaluaciones": [e.to_dict() for e in evaluaciones],
        }
        with open(self.ruta_archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)

    def cargar_todo(self) -> tuple[list, list, list]:
        """
        Lee el archivo JSON y reconstruye todos los objetos.

        Retorna una tupla (conductores, trayectos, evaluaciones).
        
        """
        with open(self.ruta_archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)

        conductores = [
            Conductor.from_dict(c) for c in datos.get("conductores", [])
        ]
        trayectos = [
            Trayecto.from_dict(t) for t in datos.get("trayectos", [])
        ]
        evaluaciones = [
            EvaluacionConduccion.from_dict(e) for e in datos.get("evaluaciones", [])
        ]

        return conductores, trayectos, evaluaciones
