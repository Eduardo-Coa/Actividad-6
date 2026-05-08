"""Programa principal — Sistema de Monitoreo de Comportamiento de Conductores."""

import sys
sys.stdout.reconfigure(encoding="utf-8")

from modelos import (
    Conductor, Taxi, Mensajeria, TransportePublico,
    ExcesoVelocidad, SemaforoRojo, MalParqueo,
    Trayecto, EvaluacionConduccion,
)
from persistencia import GestorArchivos

# ---------------------------------------------------------------------------
# Datos de prueba
# ---------------------------------------------------------------------------

def cargar_datos():
    # Conductores
    eduardo  = Conductor("1098000001", "Eduardo Coa",     "3001111111", "C1")
    diunis   = Conductor("1098000002", "Diunis Pérez",    "3002222222", "C2")
    alejandro= Conductor("1098000003", "Alejandro Ortiz", "3003333333", "C1")
    pepito   = Conductor("1098000004", "Pepito Pérez",    "3004444444", "C3")

    # Vehículos
    taxi1 = Taxi("TAX001", "Chevrolet", "Spark",    2022, "Móvil 101", "Taxis Libres")
    taxi2 = Taxi("TAX002", "Renault",   "Logan",    2021, "Móvil 202", "Taxis Verdes")
    mens1 = Mensajeria("MEN001", "Renault", "Master",    2020, 1500.0, "Servientrega")
    bus1  = TransportePublico("BUS001", "Volkswagen", "Volksbus", 2019, "R-12", 40)

    # Trayectos de Eduardo — conductor sin infracciones graves
    t_edu1 = Trayecto("Calle 80", "Aeropuerto El Dorado", "2026-05-01 07:30", 18.5, 35, eduardo, taxi1)
    t_edu1.agregar_infraccion(
        ExcesoVelocidad("2026-05-01 07:45", 300000, "Leve exceso de velocidad", "Av. 68", 65, 60)
    )
    t_edu2 = Trayecto("Chapinero", "Centro", "2026-05-03 14:00", 8.0, 20, eduardo, taxi1)
    t_edu3 = Trayecto("Usaquén", "Suba", "2026-05-05 09:00", 12.0, 28, eduardo, taxi1)

    # Trayectos de Diunis — conductor con varias infracciones
    t_diu1 = Trayecto("Bosa", "Kennedy", "2026-05-02 08:00", 14.0, 30, diunis, bus1)
    t_diu1.agregar_infraccion(
        SemaforoRojo("2026-05-02 08:20", 450000, "Cruce en rojo", "Calle 38", 6, True)
    )
    t_diu1.agregar_infraccion(
        ExcesoVelocidad("2026-05-02 08:35", 600000, "Exceso grave", "Autopista Sur", 100, 60)
    )
    t_diu2 = Trayecto("Kennedy", "Fontibón", "2026-05-04 16:00", 10.0, 25, diunis, bus1)
    t_diu2.agregar_infraccion(
        MalParqueo("2026-05-04 16:40", 300000, "Parqueo indebido", "Calle 13", "doble fila", False, 20)
    )

    # Trayectos de Alejandro — conductor con infracción gravísima
    t_ale1 = Trayecto("Suba", "Centro", "2026-05-01 11:00", 22.0, 50, alejandro, mens1)
    t_ale1.agregar_infraccion(
        MalParqueo("2026-05-01 11:45", 700000, "Bloqueó rampa", "Carrera 7 # 10",
                   "rampa de discapacitados", True, 15)
    )
    t_ale2 = Trayecto("Centro", "Teusaquillo", "2026-05-06 08:30", 6.0, 15, alejandro, mens1)
    t_ale2.agregar_infraccion(
        SemaforoRojo("2026-05-06 08:40", 450000, "Pasó semáforo", "Av. El Dorado", 3, False)
    )

    # Trayectos de Pepito — conductor ejemplar, sin infracciones
    t_pep1 = Trayecto("Engativá", "Aeropuerto", "2026-05-02 06:00", 9.0, 20, pepito, taxi2)
    t_pep2 = Trayecto("Chapinero", "Usaquén",   "2026-05-04 10:00", 7.5, 18, pepito, taxi2)
    t_pep3 = Trayecto("Suba",      "Paloquemao", "2026-05-06 14:00", 16.0, 35, pepito, taxi2)

    conductores  = [eduardo, diunis, alejandro, pepito]
    trayectos    = [t_edu1, t_edu2, t_edu3, t_diu1, t_diu2, t_ale1, t_ale2, t_pep1, t_pep2, t_pep3]

    # Generar evaluaciones
    evaluaciones = []
    for conductor in conductores:
        trays = [t for t in trayectos if t.conductor.cedula == conductor.cedula]
        ev = EvaluacionConduccion(conductor, "2026-05", trays, "2026-05-08")
        ev.calcular_puntaje()
        evaluaciones.append(ev)

    return conductores, trayectos, evaluaciones

# ---------------------------------------------------------------------------
# Menú
# ---------------------------------------------------------------------------

def mostrar_menu(conductores):
    print("\n" + "=" * 50)
    print("   SISTEMA DE MONITOREO DE CONDUCTORES")
    print("=" * 50)
    print("  Selecciona un conductor para ver su reporte:\n")
    for i, c in enumerate(conductores, 1):
        print(f"  {i}. {c.nombre}")
    print("\n  0. Salir")
    print("=" * 50)

def seleccionar_conductor(conductores):
    while True:
        try:
            opcion = int(input("Opción: ").strip())
            if opcion == 0:
                return None
            if 1 <= opcion <= len(conductores):
                return conductores[opcion - 1]
            print(f"  Ingresa un número entre 0 y {len(conductores)}.")
        except ValueError:
            print("  Ingresa un número válido.")

def main():
    print("\nCargando datos del sistema...")
    conductores, trayectos, evaluaciones = cargar_datos()
    print(f"  {len(conductores)} conductores | {len(trayectos)} trayectos | {len(evaluaciones)} evaluaciones\n")

    while True:
        mostrar_menu(conductores)
        conductor = seleccionar_conductor(conductores)

        if conductor is None:
            break

        # Buscar la evaluación del conductor seleccionado
        ev = next((e for e in evaluaciones if e.conductor.cedula == conductor.cedula), None)
        if ev:
            print("\n" + ev.generar_reporte())
        else:
            print("  No hay evaluación disponible para este conductor.")

        input("\nPresiona Enter para continuar...")

    # Guardar al salir
    gestor = GestorArchivos("datos.json")
    gestor.guardar_todo(conductores, trayectos, evaluaciones)
    print(f"\n  Evaluaciones guardadas en 'datos.json'.")
    print("  Hasta luego.")


if __name__ == "__main__":
    main()

