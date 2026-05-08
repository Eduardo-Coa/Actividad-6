"""Pruebas unitarias de la clase GestorArchivos."""

import os
import unittest
from modelos import Trayecto, EvaluacionConduccion, ExcesoVelocidad, SemaforoRojo
from persistencia import GestorArchivos
from tests.helpers import (
    conductor, taxi, infraccion_leve, infraccion_grave,
)


class TestPersistencia(unittest.TestCase):

    ARCHIVO = "datos_test_unitarios.json"

    def tearDown(self):
        if os.path.exists(self.ARCHIVO):
            os.remove(self.ARCHIVO)

    def test_persistencia_completa(self):
        c = conductor()
        t = Trayecto("Origen", "Destino", "2026-05-08 08:00", 10.0, 20, c, taxi())
        t.agregar_infraccion(infraccion_leve())
        t.agregar_infraccion(infraccion_grave())

        ev = EvaluacionConduccion(c, "2026-05", [t], "2026-05-08")
        ev.calcular_puntaje()

        gestor = GestorArchivos(self.ARCHIVO)
        gestor.guardar_todo([c], [t], [ev])

        self.assertTrue(gestor.archivo_existe())

        conductores2, trayectos2, evaluaciones2 = gestor.cargar_todo()

        self.assertEqual(len(conductores2), 1)
        self.assertEqual(conductores2[0].cedula, c.cedula)

        self.assertEqual(len(trayectos2), 1)
        self.assertEqual(len(trayectos2[0].infracciones), 2)
        self.assertIsInstance(trayectos2[0].infracciones[0], ExcesoVelocidad)
        self.assertIsInstance(trayectos2[0].infracciones[1], SemaforoRojo)

        self.assertEqual(len(evaluaciones2), 1)
        self.assertEqual(evaluaciones2[0].puntaje, ev.puntaje)


if __name__ == "__main__":
    unittest.main(verbosity=2)
