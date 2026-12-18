"""Testes de integração do Streamlit (requer dependências instaladas)."""
import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parent.parent / "app.py")


class TestInterface(unittest.TestCase):
    def test_painel(self):
        app = AppTest.from_file(APP, default_timeout=30).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.metric), 4)
        self.assertEqual(app.metric[2].value, "5")
        app.multiselect[0].set_value(["Recife (fictícia)"]).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.metric), 4)

    def test_laboratorio(self):
        app = AppTest.from_file(APP, default_timeout=30).run()
        app.radio[0].set_value("Laboratório Python").run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.metric[2].value, "R$ 850,00")
        app.text_input[0].set_value("123").run()
        self.assertEqual(len(app.exception), 0)
        self.assertTrue(any("11 dígitos" in x.value for x in app.warning))

    def test_sobre(self):
        app = AppTest.from_file(APP, default_timeout=30).run()
        app.radio[0].set_value("Sobre o projeto").run()
        self.assertEqual(len(app.exception), 0)
        self.assertTrue(any("Objetivo" in x.value for x in app.subheader))
