import unittest
from itertools import product
from reparto.reparto import repartir
from turnos.turnos import libres
from contribuciones.AndresBarriosProgramacion26 import factorial, fibonacci


class Pruebas(unittest.TestCase):
    def test_reparto(self):
        for pagos in product(range(8), repeat=4):
            final = list(pagos)
            for a, b, monto in repartir(pagos):
                self.assertGreater(monto, 0)
                final[a-1] += monto
                final[b-1] -= monto
            self.assertLessEqual(max(final) - min(final), 1)

    def test_negativo(self):
        self.assertRaises(ValueError, repartir, [-1])

    def test_solapamientos(self):
        self.assertEqual(libres([(600,720),(540,660)]), [(480,540),(720,1080)])

    def test_limites(self):
        self.assertEqual(libres([(0,500),(530,1200)]), [(500,530)])
        self.assertEqual(libres([(0,500),(530,1200)], 31), [])
        self.assertEqual(libres([]), [(480,1080)])
        self.assertRaises(ValueError, libres, [(600,550)])

    def test_recursion(self):
        self.assertEqual([factorial(0), factorial(5), fibonacci(0), fibonacci(10)], [1,120,0,55])
