"""Pruebas unitarias de la clase Conductor."""

import unittest
from modelos import Conductor
from tests.helpers import conductor


class TestConductor(unittest.TestCase):

    def test_crear_conductor(self):
        c = conductor()
        self.assertEqual(c.cedula, "1098765432")
        self.assertEqual(c.nombre, "Carlos Perez")
        self.assertEqual(c.telefono, "3001234567")
        self.assertEqual(c.categoria_licencia, "C1")

    def test_conductor_to_dict_y_from_dict(self):
        c = conductor()
        d = c.to_dict()
        c2 = Conductor.from_dict(d)
        self.assertEqual(c2.cedula, c.cedula)
        self.assertEqual(c2.nombre, c.nombre)
        self.assertEqual(c2.telefono, c.telefono)
        self.assertEqual(c2.categoria_licencia, c.categoria_licencia)


if __name__ == "__main__":
    unittest.main(verbosity=2)
