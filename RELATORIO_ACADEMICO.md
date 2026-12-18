# SmartData
## Sistema de Inteligência de Dados Educacionais

**Disciplina:** Lógica de Programação com Python  
**Estudante:** Luiza — completar nome antes da entrega  
**Referência da atividade:** Treina Recife — Da Base ao Analista de Dados, página 3  
**Natureza:** projeto acadêmico / protótipo

## 1. Introdução

O tratamento de dados cadastrais e comerciais faz parte da rotina de organizações educacionais. Informações despadronizadas dificultam a identificação de clientes, a consolidação de matrículas e o acompanhamento de receitas. O SmartData propõe demonstrar como funções simples de programação podem organizar informações e apoiar a análise de dados.

## 2. Problema

Como transformar registros educacionais fictícios em informações padronizadas e indicadores de receita, utilizando os fundamentos da lógica de programação em Python?

## 3. Objetivos

**Geral:** desenvolver uma aplicação Python para tratamento, cálculo e análise de registros de matrículas.

**Específicos:**
- Formatar um CPF no padrão 999.999.999-99.
- Extrair o domínio de um endereço de e-mail.
- Calcular receita a partir da quantidade, do preço unitário e do desconto.
- Retornar duas listas alinhadas, uma de valores únicos e outra de frequências.
- Demonstrar as funções em uma interface que permita testar exemplos e analisar arquivos CSV.

## 4. Metodologia

A solução separa a lógica de negócio em um módulo de funções, a leitura de arquivos em outro módulo e a apresentação em uma interface Streamlit. Foi adotada uma base artificial de 36 registros, sem dados de alunos reais. A cada registro o sistema aplica as funções cadastrais e financeiras; para analisar os cursos, utiliza a função de frequência.

| Requisito | Função implementada | Exemplo de entrada | Saída esperada |
|---|---|---|---|
| 1 — CPF | formatar_cpf | 12345678900 | 123.456.789-00 |
| 2 — Domínio | extrair_dominio | aluno@example.com | example.com |
| 3 — Receita | calcular_receita | 10, 100, 15 | R$ 850,00 |
| 4 — Frequência | valores_e_frequencias | [A, B, A] | [A, B] e [2, 1] |

A receita líquida é calculada pela fórmula:

**Receita = quantidade × preço unitário × (1 − desconto/100)**

A contagem de valores utiliza um dicionário: a chave representa o valor e o conteúdo associado representa o número de ocorrências.

## 5. Aplicação e indicadores

A interface oferece um laboratório para testar cada função e um painel de dados com quantidade total de matrículas, receita líquida, quantidade de cursos distintos e receita por matrícula. Os gráficos exibem matrículas por curso, receita por unidade e frequência de registros de cada curso.

O usuário pode importar uma base própria no formato CSV, filtrar informações e exportar os registros tratados.

## 6. Testes e validação

Os testes automatizados verificam resultados esperados, CPF com zero inicial, erros de formato, e-mails inválidos, limites de desconto, arredondamento financeiro, lista vazia, leitura e exportação CSV e funcionamento das três páginas da interface. Consulte o arquivo de resultados dos testes para os resultados registrados.

## 7. Conclusão

O projeto demonstra o uso de funções, tipos de dados, operações aritméticas, condicionais, laços de repetição, dicionários, tratamento de exceções e leitura de arquivos. A aplicação visual ilustra como essas habilidades podem ser usadas em uma situação prática do setor educacional.

O protótipo não verifica a validade fiscal do CPF, a existência de endereços de e-mail nem integra dados de instituições. A finalidade é exclusivamente didática.

## 8. Referência

TREINA RECIFE. *Da Base ao Analista de Dados*. Apresentação da formação: disciplina Lógica de Programação com Python, página 3. Material disponibilizado para a atividade.
