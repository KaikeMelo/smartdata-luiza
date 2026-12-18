import unittest
from decimal import Decimal
from funcoes import formatar_cpf, extrair_dominio, calcular_receita, valores_e_frequencias


class TestFuncoes(unittest.TestCase):
    def test_cpf_numerico(self):
        self.assertEqual(formatar_cpf(12345678900), "123.456.789-00")

    def test_cpf_zero_esquerda(self):
        self.assertEqual(formatar_cpf("01234567890"), "012.345.678-90")
        self.assertEqual(formatar_cpf(1234567890), "012.345.678-90")

    def test_cpf_formatado(self):
        self.assertEqual(formatar_cpf("123.456.789-00"), "123.456.789-00")

    def test_cpf_invalido(self):
        for x in ("123", "abcdefghijkl", "1234567890a", -12345678900, True):
            with self.subTest(x=x), self.assertRaises(ValueError):
                formatar_cpf(x)

    def test_dominio(self):
        self.assertEqual(extrair_dominio("contato@example.com"), "example.com")

    def test_dominio_invalido(self):
        for x in ("semarroba", "@example.com", "x@", "x@@example.com", "x@ex ample.com"):
            with self.subTest(x=x), self.assertRaises(ValueError):
                extrair_dominio(x)

    def test_receita(self):
        self.assertEqual(calcular_receita(10, 100, 15), Decimal("850.00"))

    def test_receita_limites(self):
        self.assertEqual(calcular_receita(0, 100, 10), Decimal("0.00"))
        self.assertEqual(calcular_receita(10, 100, 100), Decimal("0.00"))
        self.assertEqual(calcular_receita(1, "10,05", 50), Decimal("5.03"))

    def test_receita_invalida(self):
        for args in ((-1, 10, 5), (1.5, 10, 5), (1, -1, 5), (1, 10, 101), (1, 10, -1), (1, "NaN", 3), (1, "abc", 3)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                calcular_receita(*args)

    def test_frequencias(self):
        self.assertEqual(valores_e_frequencias(["B", "A", "B", "C", "A", "B"]), (["B", "A", "C"], [3, 2, 1]))
        self.assertEqual(valores_e_frequencias([5, 2, 5]), ([5, 2], [2, 1]))

    def test_lista_vazia(self):
        self.assertEqual(valores_e_frequencias([]), ([], []))
