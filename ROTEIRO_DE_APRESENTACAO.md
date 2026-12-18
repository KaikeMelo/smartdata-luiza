# Roteiro de apresentação — SmartData

Sugestão de duração: 5 a 7 minutos. Adapte com suas próprias palavras e pratique antes de apresentar.

## 1. Apresentação (30 segundos)

"Meu projeto se chama SmartData. A ideia é demonstrar como quatro funções de Python podem tratar dados e calcular indicadores em um contexto educacional fictício. O sistema não usa dados reais."

## 2. Demonstração das quatro funções (2 minutos)

Abra Laboratório Python, explique a entrada e o retorno de cada função:

- CPF: digite 01234567890. Explique que as fatias de texto separam os dígitos e inserem pontos e hífen; um inteiro pode perder o zero inicial e a função recupera a largura de 11 dígitos. Formatar não é validar o CPF.
- E-mail: digite luiza@example.com. A operação split("@") separa o usuário do domínio e devolve a segunda parte.
- Receita: mantenha quantidade 10, preço 100 e desconto 15%. A receita bruta é R$ 1.000,00 e a líquida é R$ 850,00. A função usa Decimal para arredondar a centavos.
- Frequências: digite Informática, Administração, Informática. O retorno são duas listas: ["Informática", "Administração"] e [2, 1]. O dicionário registra quantas vezes aparece cada valor.

## 3. Caso prático (2 minutos)

Volte ao painel. Mostre os indicadores, filtre uma unidade, retire o filtro, apresente os gráficos e baixe o CSV de resultados. Explique a diferença entre o número de registros e a quantidade de matrículas (um registro pode conter várias matrículas).

## 4. Explique a arquitetura (1 minuto)

- funcoes.py: resolve a atividade sem depender do navegador.
- importacao.py: lê e valida os registros, chama as funções e exporta CSV.
- app.py: orquestra as funções, filtros, gráficos e interface do Streamlit.
- tests: verifica resultados e entradas inválidas de forma automatizada.

## 5. Conclusão (30 segundos)

"O projeto transforma funções isoladas em uma solução prática. Aprendi a trabalhar com strings, números, listas, dicionários e funções. Como evolução futura, poderíamos armazenar dados em banco, mas o escopo desta atividade é Python."

## Possíveis perguntas do professor

**Por que separar as funções da interface?** Para permitir reutilização e testes sem abrir o navegador.

**O que acontece ao informar um CPF incompleto?** Um ValueError é gerado e tratado pela interface. Para textos, são necessários 11 dígitos; a função aceita números inteiros e recupera zeros iniciais.

**Por que utilizar um dicionário para contar frequências?** Cada chave fica associada a uma contagem, tornando possível retornar as duas listas na mesma ordem.

**O desconto é um número de 0 a 1?** Não. A entrada é a porcentagem entre 0 e 100 e é dividida por 100 para o cálculo.

**Por que não usar float para o cálculo financeiro principal?** Decimal permite arredondamento explícito a centavos, evitando algumas imprecisões binárias. Para gráficos a interface converte os valores em números.

**O painel usa dados reais do Grau?** Não. Todos os registros da base de demonstração são artificiais.

**E se o arquivo vier incorreto?** A importação informa a linha problemática (ou a coluna faltante) e não gera indicadores parciais do arquivo inválido.

### Exercício antes da entrega

Abra funcoes.py e explique em voz alta cada função. Altere os dados de entrada, preveja o resultado e compare com o laboratório. Execute os testes; revise o relatório com os dados de identificação e critérios de entrega indicados pelo professor. Não apresente o código sem conseguir explicar as operações.
