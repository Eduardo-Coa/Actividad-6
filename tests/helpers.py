"""Funciones auxiliares compartidas entre los módulos de prueba."""

from modelos import (
    Conductor, Taxi,
    ExcesoVelocidad, SemaforoRojo, MalParqueo,
    Trayecto, EvaluacionConduccion,
)


def conductor():
    return Conductor("1098765432", "Carlos Perez", "3001234567", "C1")

def taxi():
    return Taxi("TAX001", "Chevrolet", "Spark", 2022, "Movil 245", "Taxis Libres")

def trayecto_sin_infracciones():
    return Trayecto("Calle 80", "Aeropuerto", "2026-05-08 07:30",
                    18.5, 35, conductor(), taxi())

def infraccion_leve():
    return ExcesoVelocidad("2026-05-08 08:00", 300000, "Exceso leve", "Av. 68", 65, 60)

def infraccion_grave():
    return SemaforoRojo("2026-05-08 09:00", 450000, "Semaforo", "Calle 26", 4, True)

def infraccion_gravisima():
    return MalParqueo("2026-05-08 10:00", 600000, "Mal parqueo", "Calle 10",
                      "frente a hidrante", True, 5)
