import unittest
import tempfile
from pathlib import Path
from banco import Banco, BaseDatos

class PruebasBanco(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ruta=Path(self.tmp.name)/'prueba.sqlite3'
        self.banco=Banco(BaseDatos(self.ruta))

    def test_secuencia_examen(self):
        n=self.banco.abrir('Ana López')
        self.assertEqual(self.banco.consultar(n)[0][2],0)
        self.assertEqual(self.banco.depositar(n,'1000.00'),100000)
        self.assertEqual(self.banco.retirar(n,'350.00'),65000)
        antes=self.banco.consultar(n)
        for metodo,importe in [(self.banco.retirar,'700'),(self.banco.depositar,'10.999'),(self.banco.depositar,'0'),(self.banco.depositar,'-1')]:
            with self.assertRaises(ValueError): metodo(n,importe)
            self.assertEqual(self.banco.consultar(n),antes)
        self.banco=Banco(BaseDatos(self.ruta))
        self.assertEqual(self.banco.consultar(n),antes)
        self.assertEqual(self.banco.retirar(n,'650'),0)
        self.assertEqual(len(self.banco.consultar(n)[1]),3)

    def test_validaciones(self):
        with self.assertRaises(ValueError): self.banco.abrir('Ana')
        with self.assertRaises(ValueError): self.banco.depositar('999','10')
        a=self.banco.abrir('Ana López'); b=self.banco.abrir('Luis Pérez')
        self.assertNotEqual(a,b)
        for importe in ['abc','NaN','1e3','1.001','-5','0.00']:
            with self.assertRaises(ValueError): self.banco.depositar(a,importe)
        self.assertEqual(self.banco.consultar(a)[1],[])

if __name__=='__main__': unittest.main()
