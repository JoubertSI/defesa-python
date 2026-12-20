import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from laboratorio import AMOSTRA, avaliar, executar


class Laboratorio(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.raiz = Path(temp.name)
        self.pasta = executar(self.raiz)

    def test_recuperacao(self):
        for nome in ("original.csv", "recuperado.csv"):
            self.assertEqual((self.pasta / nome).read_bytes(), AMOSTRA)

    def test_preserva_ensaio_anterior(self):
        arquivo = self.pasta / "original.csv"
        arquivo.write_bytes(b"marcador")
        self.assertNotEqual(executar(self.raiz), self.pasta)
        self.assertEqual(arquivo.read_bytes(), b"marcador")

    def test_eventos_fixos(self):
        log = (self.pasta / "eventos.txt").read_text(encoding="utf-8")
        self.assertIn("D I O [ENTER]", log)

    def test_editor(self):
        self.assertEqual(avaliar(["entrada", "registro"]), "SEM CORRELACAO")

    def test_alerta(self):
        self.assertEqual(avaliar(["entrada", "registro", "saida_bloqueada"]), "INVESTIGAR")

    def test_duplicata_nao_completa_regra(self):
        self.assertEqual(avaliar(["entrada", "registro", "entrada"]), "SEM CORRELACAO")

    def test_aviso_didatico(self):
        self.assertIn("SIMULAÇÃO", (self.pasta / "aviso.txt").read_text(encoding="utf-8"))
