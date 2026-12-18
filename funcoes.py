"""As quatro funções solicitadas no projeto de Lógica de Programação."""
import re
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def formatar_cpf(cpf):
    """Formata um CPF numérico. Não verifica os dígitos verificadores."""
    texto = str(cpf).strip()
    # Um inteiro não guarda zeros à esquerda; recuperamos os 11 dígitos.
    if isinstance(cpf, int) and not isinstance(cpf, bool) and cpf >= 0:
        texto = texto.zfill(11)
    if re.fullmatch(r"[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}", texto):
        texto = texto.replace(".", "").replace("-", "")
    if not re.fullmatch(r"[0-9]{11}", texto):
        raise ValueError("Informe um CPF com 11 dígitos.")
    return f"{texto[:3]}.{texto[3:6]}.{texto[6:9]}-{texto[9:]}"


def extrair_dominio(email):
    """Devolve a parte depois do @, se o endereço tiver formato básico."""
    email = str(email).strip()
    partes = email.split("@")
    if len(partes) != 2 or not partes[0] or not partes[1] or any(c.isspace() for c in email):
        raise ValueError("Informe um e-mail com usuário e domínio.")
    return partes[1]


def _numero(valor):
    """Converte número ou texto decimal simples, com ponto ou vírgula."""
    try:
        numero = Decimal(str(valor).strip().replace(",", "."))
    except (InvalidOperation, ValueError):
        raise ValueError("Informe um número válido, sem separador de milhar.") from None
    if not numero.is_finite():
        raise ValueError("Informe um número finito.")
    return numero


def calcular_receita(quantidade, preco_unitario, desconto):
    """Calcula receita líquida; desconto informado em porcentagem (0 a 100)."""
    q, p, d = map(_numero, (quantidade, preco_unitario, desconto))
    if q < 0 or q != q.to_integral_value():
        raise ValueError("A quantidade deve ser um inteiro não negativo.")
    if p < 0 or not 0 <= d <= 100:
        raise ValueError("Preço não negativo e desconto entre 0 e 100%.")
    # Receita = quantidade × preço × (1 − desconto / 100)
    receita = q * p * (1 - d / 100)
    try:
        return receita.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation:
        raise ValueError("Valor fora do limite de cálculo.") from None


def valores_e_frequencias(lista):
    """Retorna duas listas alinhadas, na ordem da primeira ocorrência."""
    contagem = {}
    for valor in lista:
        # Se a chave ainda não existir, começamos com zero.
        contagem[valor] = contagem.get(valor, 0) + 1
    return list(contagem.keys()), list(contagem.values())
