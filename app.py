"""Interface do SmartData. Execute: streamlit run app.py"""
from pathlib import Path
from decimal import Decimal

import pandas as pd
import streamlit as st

from funcoes import formatar_cpf, extrair_dominio, calcular_receita, valores_e_frequencias
from importacao import processar_csv, exportar_csv, COLUNAS

BASE = Path(__file__).resolve().parent / "dados" / "matriculas_ficticias.csv"


def brl(valor):
    """Exibe valores em reais com formatação brasileira."""
    return f"R$ {valor:,.2f}".replace(",", "#").replace(".", ",").replace("#", ".")


st.set_page_config(page_title="SmartData | Inteligência educacional", page_icon="📊", layout="wide")
st.markdown("""
<style>
.block-container {max-width: 1200px; padding-top: 2rem; padding-bottom: 3rem;}
[data-testid="stMetric"] {border: 1px solid #dbe5ee; background: #fff; border-radius: 14px; padding: 16px;}
[data-testid="stSidebar"] {background: #11263b;}
[data-testid="stSidebar"] * {color: #eef5fc;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {color: #b8c9da;}
.hero {background: linear-gradient(125deg,#11263b,#174e63); color: #fff; border-radius: 18px; padding: 26px 30px; margin-bottom: 22px;}
.hero h1 {font-size: 2.1rem; margin:0; padding:0; color:#fff;}
.hero p {font-size: 1rem; margin:8px 0 0; color:#d9eaf3;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("SmartData")
    st.caption("PROJETO ACADÊMICO • LUIZA")
    st.markdown("Inteligência de dados educacionais")
    pagina = st.radio("Navegação", ["Painel de dados", "Laboratório Python", "Sobre o projeto"], label_visibility="collapsed")
    st.divider()
    st.markdown("Lógica de Programação com Python")
    st.caption("Treina Recife | Base de demonstração fictícia")


if pagina == "Painel de dados":
    st.markdown('<div class="hero"><h1>Painel de dados</h1><p>Explore matrículas, receitas e frequência de cursos em uma única visão.</p></div>', unsafe_allow_html=True)
    with st.expander("Importar dados ou baixar exemplo", expanded=False):
        st.write("CSV UTF-8 com vírgula ou ponto e vírgula. Use CPFs fictícios com 11 dígitos e preços sem separador de milhar.")
        st.code(";".join(COLUNAS), language="text")
        st.download_button("Baixar CSV de exemplo", BASE.read_bytes(), "matriculas_ficticias.csv", "text/csv")
        arquivo = st.file_uploader("Escolha o arquivo CSV", type=["csv"], help="O arquivo é processado na sessão; não utilize dados pessoais reais.")
    try:
        registros = processar_csv(arquivo.getvalue() if arquivo else BASE.read_bytes())
    except ValueError as erro:
        st.error(str(erro))
        st.info("Corrija o arquivo e tente novamente. Nenhum registro inválido será analisado.")
        st.stop()
    st.caption("Fonte: arquivo importado" if arquivo else "Fonte: base educacional fictícia incluída no projeto")
    df = pd.DataFrame(registros)
    c1, c2 = st.columns(2)
    unidades = c1.multiselect("Unidades", sorted(df["unidade"].unique()), placeholder="Todas as unidades")
    cursos = c2.multiselect("Cursos", sorted(df["curso"].unique()), placeholder="Todos os cursos")
    if unidades:
        df = df[df["unidade"].isin(unidades)]
    if cursos:
        df = df[df["curso"].isin(cursos)]
    if df.empty:
        st.warning("Nenhum registro corresponde aos filtros.")
        st.stop()
    # Cada registro é uma venda; quantidade representa matrículas vendidas.
    receita = sum((Decimal(str(v)) for v in df["receita"]), Decimal("0"))
    quantidade = int(df["quantidade"].sum())
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Matrículas", f"{quantidade:,}".replace(",", "."))
    m2.metric("Receita líquida", brl(receita))
    m3.metric("Cursos", df["curso"].nunique())
    m4.metric("Receita por matrícula", brl(receita / quantidade if quantidade else 0))
    st.subheader("Desempenho")
    a, b = st.columns(2)
    with a:
        st.markdown("**Matrículas por curso**")
        st.bar_chart(df.groupby("curso")["quantidade"].sum().sort_values(ascending=False), color="#147d83")
    with b:
        st.markdown("**Receita por unidade (R$)**")
        st.bar_chart(df.groupby("unidade")["receita"].sum().sort_values(ascending=False), color="#3663a2")
    st.subheader("Frequência dos cursos")
    st.caption("Número de registros por curso, independentemente da quantidade de matrículas.")
    valores, frequencias = valores_e_frequencias(df["curso"].tolist())
    freq = pd.DataFrame({"Curso": valores, "Registros": frequencias}).sort_values("Registros", ascending=False)
    st.bar_chart(freq, x="Curso", y="Registros", color="#147d83")
    with st.expander("Registros tratados e exportação", expanded=True):
        # Exibe CPF e e-mail já tratados; não há dados reais no exemplo.
        st.dataframe(df, hide_index=True, width="stretch", column_config={
            "cpf": "CPF", "email": "E-mail", "dominio": "Domínio", "curso": "Curso", "unidade": "Unidade",
            "quantidade": "Matrículas", "preco_unitario": st.column_config.NumberColumn("Preço unitário (R$)", format="%.2f"),
            "desconto": st.column_config.NumberColumn("Desconto (%)", format="%.2f"),
            "receita": st.column_config.NumberColumn("Receita (R$)", format="%.2f"),
        })
        st.download_button("Exportar registros filtrados", exportar_csv(df.to_dict("records")), "smartdata_resultados.csv", "text/csv")

elif pagina == "Laboratório Python":
    st.markdown('<div class="hero"><h1>Laboratório Python</h1><p>Teste individualmente as quatro funções exigidas no projeto.</p></div>', unsafe_allow_html=True)
    tab1, tab2, tab3, tab4 = st.tabs(["CPF", "Domínio de e-mail", "Receita", "Valores e frequências"])
    with tab1:
        st.subheader("Formatar CPF")
        st.caption("Aplica a máscara; não consulta nem valida a existência do CPF.")
        cpf = st.text_input("CPF (11 dígitos)", "12345678900", max_chars=14)
        try:
            st.success(formatar_cpf(cpf))
        except ValueError as erro:
            st.warning(str(erro))
        st.code("formatar_cpf('12345678900')\n# 123.456.789-00", language="python")
    with tab2:
        st.subheader("Extrair domínio de e-mail")
        email = st.text_input("E-mail", "luiza@example.com")
        try:
            st.success(extrair_dominio(email))
        except ValueError as erro:
            st.warning(str(erro))
        st.code("extrair_dominio('luiza@example.com')\n# example.com", language="python")
    with tab3:
        st.subheader("Simular receita")
        a, b, c = st.columns(3)
        quantidade = a.number_input("Quantidade", min_value=0, max_value=1000000, value=10, step=1)
        preco = b.number_input("Preço unitário (R$)", min_value=0.0, max_value=1000000.0, value=100.0, step=0.01)
        desconto = c.slider("Desconto (%)", 0, 100, 15)
        bruta = calcular_receita(quantidade, preco, 0)
        liquida = calcular_receita(quantidade, preco, desconto)
        a, b, c = st.columns(3)
        a.metric("Receita bruta", brl(bruta))
        b.metric("Desconto", brl(bruta - liquida))
        c.metric("Receita líquida", brl(liquida))
        st.code("calcular_receita(10, 100, 15)\n# Decimal('850.00')", language="python")
    with tab4:
        st.subheader("Encontrar valores únicos e frequências")
        entrada = st.text_area("Valores separados por vírgulas", "Informática, Administração, Informática, Enfermagem, Administração, Informática")
        lista = [item.strip() for item in entrada.split(",") if item.strip()]
        valores, frequencias = valores_e_frequencias(lista)
        a, b = st.columns(2)
        a.markdown("**Lista de valores únicos**")
        a.write(valores)
        b.markdown("**Lista de frequências**")
        b.write(frequencias)
        if valores:
            st.bar_chart(pd.DataFrame({"Valor": valores, "Frequência": frequencias}), x="Valor", y="Frequência", color="#147d83")
        else:
            st.info("Insira pelo menos um valor para visualizar o gráfico.")
        st.code("valores_e_frequencias(['A', 'B', 'A'])\n# (['A', 'B'], [2, 1])", language="python")

else:
    st.markdown('<div class="hero"><h1>Sobre o projeto</h1><p>Da lógica de programação à análise de dados.</p></div>', unsafe_allow_html=True)
    st.subheader("Objetivo")
    st.write("Aplicar funções de Python para organizar dados cadastrais, calcular receitas e contar ocorrências, utilizando um cenário educacional fictício.")
    st.subheader("Como funciona")
    st.markdown("1. As quatro funções recebem dados e devolvem resultados.\n2. O módulo de importação aplica as funções a cada registro CSV.\n3. A interface Streamlit apresenta os resultados e permite testar as funções.")
    st.subheader("Escopo acadêmico")
    st.write("Referência: apresentação Da Base ao Analista de Dados, Treina Recife, página 3 — Lógica de Programação com Python.")
    st.info("Protótipo local para fins didáticos. Não é um sistema institucional, não verifica CPF, não autentica e-mails e não realiza previsões.")
