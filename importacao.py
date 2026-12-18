"""Importação e exportação CSV, isoladas da interface para facilitar testes."""
import csv
import io

from funcoes import calcular_receita, extrair_dominio, formatar_cpf, _numero

COLUNAS = ["cpf", "email", "curso", "unidade", "quantidade", "preco_unitario", "desconto"]


def processar_csv(conteudo):
    """Recebe bytes UTF-8, valida todas as linhas e devolve registros tratados."""
    try:
        texto = conteudo.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ValueError("Salve o CSV com codificação UTF-8.") from None
    if not texto.strip():
        raise ValueError("O arquivo está vazio.")
    # Detecta o separador pelo cabeçalho (vírgula ou ponto e vírgula).
    cabecalho = texto.splitlines()[0]
    separador = ";" if ";" in cabecalho else ","
    leitor = csv.DictReader(io.StringIO(texto), delimiter=separador, strict=True)
    if leitor.fieldnames is None:
        raise ValueError("Cabeçalho não encontrado.")
    leitor.fieldnames = [campo.strip().lower() for campo in leitor.fieldnames]
    if len(set(leitor.fieldnames)) != len(leitor.fieldnames):
        raise ValueError("O cabeçalho contém colunas repetidas.")
    faltantes = [c for c in COLUNAS if c not in leitor.fieldnames]
    if faltantes:
        raise ValueError("Colunas obrigatórias ausentes: " + ", ".join(faltantes))
    registros = []
    try:
        for linha in leitor:
            try:
                if None in linha or any(linha[c] is None for c in COLUNAS):
                    raise ValueError("Número de campos diferente do cabeçalho.")
                if not linha["curso"].strip() or not linha["unidade"].strip():
                    raise ValueError("Curso e unidade são obrigatórios.")
                receita = calcular_receita(linha["quantidade"], linha["preco_unitario"], linha["desconto"])
                registros.append({
                    "cpf": formatar_cpf(linha["cpf"]),
                    "email": linha["email"].strip(),
                    "dominio": extrair_dominio(linha["email"]),
                    "curso": linha["curso"].strip(),
                    "unidade": linha["unidade"].strip(),
                    "quantidade": int(_numero(linha["quantidade"])),
                    "preco_unitario": float(_numero(linha["preco_unitario"])),
                    "desconto": float(_numero(linha["desconto"])),
                    "receita": float(receita),
                })
            except ValueError as erro:
                raise ValueError(f"Linha {leitor.line_num}: {erro}") from None
    except csv.Error as erro:
        raise ValueError(f"CSV inválido na linha {leitor.line_num}: {erro}") from None
    if not registros:
        raise ValueError("O CSV precisa conter pelo menos um registro.")
    return registros


def exportar_csv(registros):
    """Gera CSV tratado; neutraliza fórmulas em campos de texto para planilhas."""
    saida = io.StringIO()
    campos = ["cpf", "email", "dominio", "curso", "unidade", "quantidade", "preco_unitario", "desconto", "receita"]
    gravador = csv.DictWriter(saida, fieldnames=campos, delimiter=";")
    gravador.writeheader()
    for registro in registros:
        linha = {}
        for campo in campos:
            valor = registro[campo]
            if campo in ("preco_unitario", "desconto", "receita"):
                valor = f"{valor:.2f}".replace(".", ",")
            elif isinstance(valor, str) and valor.lstrip().startswith(("=", "+", "-", "@")):
                valor = "'" + valor
            linha[campo] = valor
        gravador.writerow(linha)
    return saida.getvalue().encode("utf-8-sig")
