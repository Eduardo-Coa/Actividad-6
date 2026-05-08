"""Pruebas unitarias de la jerarquía de vehículos."""

import unittest
from modelos import Taxi, Mensajeria, TransportePublico
from modelos.vehiculo import Vehiculo
from tests.helpers import taxi


class TestVehiculo(unittest.TestCase):

    def test_tipo_servicio_distinto_por_subclase(self):
        t = taxi()
        m = Mensajeria("MEN01", "Renault", "Master", 2021, 1500.0, "Servientrega")
        b = TransportePublico("BUS01", "VW", "Volksbus", 2019, "R-12", 40)

        servicios = {t.tipo_servicio(), m.tipo_servicio(), b.tipo_servicio()}
        self.assertEqual(len(servicios), 3)

    def test_vehiculo_no_instanciable(self):
        with self.assertRaises(TypeError):
            Vehiculo("ABC", "Ford", "Focus", 2020)  # type: ignore

    def test_round_trip_vehiculo(self):
        t = taxi()
        t2 = Vehiculo.from_dict(t.to_dict())
        self.assertIsInstance(t2, Taxi)
        self.assertEqual(t2.placa, t.placa)


if __name__ == "__main__":
    unittest.main(verbosity=2)
