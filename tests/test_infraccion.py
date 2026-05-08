"""Pruebas unitarias de la jerarquía de infracciones."""

import unittest
from modelos import ExcesoVelocidad, SemaforoRojo, MalParqueo
from modelos.infraccion import Infraccion


class TestInfraccion(unittest.TestCase):

    def test_gravedad_exceso_velocidad(self):
        leve      = ExcesoVelocidad("f", 0, "d", "u", 65, 60)    # 8%
        grave     = ExcesoVelocidad("f", 0, "d", "u", 80, 60)    # 33%
        gravisima = ExcesoVelocidad("f", 0, "d", "u", 130, 60)   # 117%
        self.assertEqual(leve.calcular_gravedad(), "leve")
        self.assertEqual(grave.calcular_gravedad(), "grave")
        self.assertEqual(gravisima.calcular_gravedad(), "gravísima")

    def test_gravedad_semaforo_rojo(self):
        leve      = SemaforoRojo("f", 0, "d", "u", 2, True)
        grave     = SemaforoRojo("f", 0, "d", "u", 4, False)
        gravisima = SemaforoRojo("f", 0, "d", "u", 8, True)
        self.assertEqual(leve.calcular_gravedad(), "leve")
        self.assertEqual(grave.calcular_gravedad(), "grave")
        self.assertEqual(gravisima.calcular_gravedad(), "gravísima")

    def test_gravedad_mal_parqueo(self):
        leve      = MalParqueo("f", 0, "d", "u", "zona residencial", False, 10)
        grave     = MalParqueo("f", 0, "d", "u", "doble fila", False, 10)
        gravisima = MalParqueo("f", 0, "d", "u", "frente a hidrante", False, 5)
        self.assertEqual(leve.calcular_gravedad(), "leve")
        self.assertEqual(grave.calcular_gravedad(), "grave")
        self.assertEqual(gravisima.calcular_gravedad(), "gravísima")

    def test_mal_parqueo_sube_gravedad_por_inmovilizacion(self):
        inf = MalParqueo("f", 0, "d", "u", "zona residencial", True, 10)
        self.assertEqual(inf.calcular_gravedad(), "grave")

    def test_infraccion_abstracta_no_instanciable(self):
        with self.assertRaises(TypeError):
            Infraccion("f", 0, "d", "u")  # type: ignore


if __name__ == "__main__":
    unittest.main(verbosity=2)
