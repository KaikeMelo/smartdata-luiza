import unittest
from pathlib import Path
from importacao import processar_csv, exportar_csv


class TestImportacao(unittest.TestCase):
    def test_base(self):
        pasta = Path(__file__).resolve().parent.parent
        registros = processar_csv((pasta / "dados/matriculas_ficticias.csv").read_bytes())
        self.assertEqual(len(registros), 36)
        self.assertEqual(registros[0]["cpf"], "000.000.000-01")
        self.assertGreater(sum(r["receita"] for r in registros), 0)

    def test_saida_e_reimportacao(self):
        dados = b"cpf,email,curso,unidade,quantidade,preco_unitario,desconto\n01234567890,a@example.com,TI,Recife,10,100,15\n"
        registros = processar_csv(dados)
        self.assertEqual(registros[0]["receita"], 850.00)
        self.assertEqual(registros[0]["dominio"], "example.com")
        self.assertEqual(processar_csv(exportar_csv(registros)), registros)

    def test_csv_invalido(self):
        for dados in (b"", b"cpf,email\n111,a@b", b"cpf,email,curso,unidade,quantidade,preco_unitario,desconto\n123,a@b,TI,Recife,1,10,0"):
            with self.subTest(dados=dados), self.assertRaises(ValueError):
                processar_csv(dados)
