# SmartData — Inteligência de Dados Educacionais

Projeto acadêmico para Luiza | Lógica de Programação com Python | Treina Recife

Sistema local que transforma dados fictícios de matrículas em informações gerenciais. Cumpre as quatro funções propostas na página 3 da apresentação "Da Base ao Analista de Dados". O painel é uma aplicação adicional das funções, não uma exigência do professor.

## 1. Como executar no Windows

1. Extraia **todo o ZIP** para uma pasta (não execute dentro do ZIP).
2. Instale o Python 3.11 ou 3.12, se ainda não tiver. Na instalação, marque a opção de adicionar Python ao PATH.
3. Abra a pasta extraída e clique duas vezes em `INICIAR_WINDOWS.bat`.
4. Na primeira execução, mantenha a internet disponível para instalar as dependências. O sistema abrirá uma aba do navegador. Se não abrir automaticamente, acesse http://localhost:8501.
5. Deixe a janela do terminal aberta enquanto usa o sistema. Para encerrar, pressione Ctrl+C.

### Alternativa manual (Windows, PowerShell)

Abra o terminal dentro da pasta:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Caso o comando `py` não exista, use `python` no primeiro comando.

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Não é necessário banco de dados, conta, API ou chave. Após instalar as dependências, o processamento é local.

## 2. Demonstração rápida

- **Painel de dados:** abra a base incluída. Veja matrículas, receita líquida, cursos e receita por matrícula. Filtre por unidade e curso; confira os gráficos e exporte o resultado.
- **Laboratório Python:** teste as quatro funções com os exemplos e com valores diferentes. Cada aba mostra a chamada Python correspondente.
- **Sobre o projeto:** consulte a finalidade, a referência acadêmica e as limitações.

## 3. Estrutura dos arquivos

| Arquivo | Finalidade |
|---|---|
| app.py | Interface em Streamlit e painel com Pandas. |
| funcoes.py | Quatro funções principais, independentes da interface. |
| importacao.py | Leitura, validação, tratamento e exportação CSV. |
| dados/matriculas_ficticias.csv | 36 registros artificiais de venda de matrículas. |
| tests/ | Testes unitários e de integração da interface. |
| .streamlit/config.toml | Tema visual e configuração local. |
| requirements.txt | Dependências da aplicação. |
| INICIAR_WINDOWS.bat | Atalho para instalar dependências e abrir o sistema. |
| RELATORIO_ACADEMICO.md | Relatório editável: problema, objetivos, metodologia e resultados esperados. |
| ROTEIRO_DE_APRESENTACAO.md | Guia de defesa e explicação da lógica. |
| RESULTADO_DOS_TESTES.txt | Registro dos testes realizados no desenvolvimento. |

## 4. Importação própria

Use o CSV de exemplo como modelo. Os campos são obrigatórios:

```csv
cpf;email;curso;unidade;quantidade;preco_unitario;desconto
01234567890;aluno01@example.com;Informática;Recife (fictícia);10;100;15
```

- Codificação UTF-8 (com ou sem BOM); delimitador ponto e vírgula ou vírgula.
- CPF: texto com 11 dígitos ou já formatado. Preserve zeros à esquerda ao editar. A máscara não verifica validade fiscal.
- E-mail: texto com uma única arroba e ambas as partes preenchidas.
- Quantidade: inteiro não negativo; preço: número não negativo; desconto: porcentagem de 0 a 100.
- Preços decimais: use ponto ou vírgula (separador de campos ponto e vírgula, ou valores entre aspas).
- Não inclua moeda, símbolos ou separadores de milhar no preço.
- Curso e unidade: textos não vazios.
- Uma linha inválida impede a análise do arquivo completo e indica o problema; corrija antes de reenviar.
- A exportação usa ponto e vírgula e vírgula decimal. Pode ser reimportada (com as mesmas colunas essenciais).

**Privacidade:** os registros fornecidos são fictícios. Utilize dados artificiais para apresentar. Não publique arquivos contendo CPFs e e-mails reais.

## 5. Testar o projeto

Com a instalação concluída, abra o terminal dentro da pasta e execute:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Em macOS/Linux, substitua o executável por `.venv/bin/python`. Os testes de lógica e importação não exigem dependências externas; os testes de interface precisam do Streamlit instalado.

## 6. Limites

O sistema é um protótipo didático local: não possui login, integração institucional, banco persistente ou previsão com IA. Os valores monetários são arredondados a centavos na função de receita. O CSV passa por tratamento e não substitui uma auditoria financeira. A contagem de ocorrências respeita maiúsculas/minúsculas e a ordem de primeira ocorrência. A frequência conta registros, enquanto matrículas somam quantidades.
