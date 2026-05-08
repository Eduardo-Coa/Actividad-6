"""Pruebas unitarias de la clase EvaluacionConduccion."""

import unittest
from modelos import EvaluacionConduccion
from tests.helpers import (
    conductor, trayecto_sin_infracciones,
    infraccion_leve, infraccion_grave, infraccion_gravisima,
)


class TestEvaluacion(unittest.TestCase):

    def _evaluacion(self, *infracciones):
        t = trayecto_sin_infracciones()
        for inf in infracciones:
            t.agregar_infraccion(inf)
        ev = EvaluacionConduccion(conductor(), "2026-05", [t], "2026-05-08")
        ev.calcular_puntaje()
        return ev

    def test_puntaje_sin_infracciones(self):
        ev = self._evaluacion()
        self.assertEqual(ev.puntaje, 100)

    def test_puntaje_infraccion_leve(self):
        ev = self._evaluacion(infraccion_leve())
        self.assertEqual(ev.puntaje, 95)   # 100 - 5

    def test_puntaje_infraccion_grave(self):
        ev = self._evaluacion(infraccion_grave())
        self.assertEqual(ev.puntaje, 85)   # 100 - 15

    def test_puntaje_infraccion_gravisima(self):
        ev = self._evaluacion(infraccion_gravisima())
        self.assertEqual(ev.puntaje, 70)   # 100 - 30

    def test_puntaje_no_baja_de_cero(self):
        ev = self._evaluacion(*[infraccion_gravisima()] * 5)   # 5 × 30 = 150
        self.assertEqual(ev.puntaje, 0)

    def test_obtener_clasificacion_todos_los_rangos(self):
        ev = EvaluacionConduccion(conductor(), "2026-05", [], "2026-05-08")

        ev.puntaje = 95
        self.assertEqual(ev.obtener_clasificacion(), "Excelente")
        ev.puntaje = 70
        self.assertEqual(ev.obtener_clasificacion(), "Bueno")
        ev.puntaje = 50
        self.assertEqual(ev.obtener_clasificacion(), "Regular")
        ev.puntaje = 49
        self.assertEqual(ev.obtener_clasificacion(), "Deficiente")


if __name__ == "__main__":
    unittest.main(verbosity=2)
