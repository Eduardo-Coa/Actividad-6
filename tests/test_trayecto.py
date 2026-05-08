"""Pruebas unitarias de la clase Trayecto."""

import unittest
from modelos import Trayecto, ExcesoVelocidad, SemaforoRojo
from tests.helpers import (
    conductor, taxi,
    trayecto_sin_infracciones, infraccion_leve, infraccion_grave,
)


class TestTrayecto(unittest.TestCase):

    def test_calcular_velocidad_promedio(self):
        t = trayecto_sin_infracciones()   # 18.5 km en 35 min
        self.assertAlmostEqual(t.calcular_velocidad_promedio(), 31.71, places=1)

    def test_velocidad_promedio_duracion_cero(self):
        t = Trayecto("A", "B", "2026-05-08", 10.0, 0, conductor(), taxi())
        self.assertEqual(t.calcular_velocidad_promedio(), 0.0)

    def test_composicion_trayecto_infraccion(self):
        t = trayecto_sin_infracciones()
        self.assertEqual(len(t.infracciones), 0)
        t.agregar_infraccion(infraccion_leve())
        t.agregar_infraccion(infraccion_grave())
        self.assertEqual(len(t.infracciones), 2)

    def test_round_trip_trayecto(self):
        t = trayecto_sin_infracciones()
        t.agregar_infraccion(infraccion_leve())
        d = t.to_dict()
        t2 = Trayecto.from_dict(d)
        self.assertEqual(t2.origen, t.origen)
        self.assertEqual(t2.destino, t.destino)
        self.assertEqual(len(t2.infracciones), 1)
        self.assertIsInstance(t2.infracciones[0], ExcesoVelocidad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
