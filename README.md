# Visão Geral do Projeto

O projeto abrange um ciclo completo de análise de dados, incluindo a simulação de um dataset de vendas, limpeza e tratamento dos dados, análise exploratória com visualizações, consultas em SQL e, por fim, a elaboração de um relatório com insights e ações estratégicas recomendadas.

O objetivo é demonstrar habilidades em programação (Python), manipulação de dados (Pandas), visualização de dados (Matplotlib/Seaborn), SQL e a capacidade de traduzir dados em inteligência de negócio.

---

## Estrutura do Repositório

O projeto está organizado da seguinte forma para garantir clareza e fácil navegação:

```
Teste_Analytics_ViníciusMouraDeOliveira/
|
|-- analysis_data/
|   |-- data_raw.csv         # Dataset bruto "oficial" usado no relatório.
|   |-- data_clean.csv       # Dataset limpo "oficial" usado no relatório.
|
|-- data/                    # Pasta para receber novos datasets gerados pelo script 01.
|
|-- report/
|   |-- visualizations/
|   |-- relatorio_insights.md
|
|-- scripts/
|   |-- 01_data_simulation_and_cleaning.py
|   |-- 02_exploratory_data_analysis.py
|
|-- sql/
|   |-- consultas_sql.sql
|
|-- .gitignore
|-- README.md                  # Este arquivo
|-- requirements.txt           # Dependências do projeto

```

---

## Tecnologias Utilizadas

* **Linguagem:** Python 3.13.7
* **Bibliotecas Principais:**
    * Pandas: Para manipulação e análise de dados.
    * NumPy: Para operações numéricas.
    * Matplotlib & Seaborn: Para criação de visualizações.
* **Outras:** SQL

---

## Como Executar o Projeto

Para executar este projeto localmente, siga os passos abaixo.

### Passos para Execução

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/seu-usuario/Teste_Analytics_ViniciusMouraDeOliveira.git
    cd Teste_Analytics_ViniciusMouraDeOliveira
    ```
    *(Lembre-se de substituir pela URL real do seu repositório)*

2.  **Crie e ative um ambiente virtual (Recomendado):**
    ```bash
    # Para Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

    ```bash
    # Para macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    O arquivo `requirements.txt` contém todas as bibliotecas necessárias.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute os scripts na ordem correta:**
    Os scripts devem ser executados sequencialmente para garantir que os arquivos de dados sejam gerados antes da análise.

    * **Primeiro, execute o script de simulação e limpeza:**
        ```bash
        python scripts/01_data_simulation_and_cleaning.py
        ```
        *Este script irá gerar os arquivos `data_raw.csv` e `data_clean.csv` na pasta `data/`.*

    * **Depois, execute o script de análise exploratória:**
        ```bash
        python scripts/02_exploratory_data_analysis.py
        ```
        *Este script irá gerar os gráficos `.png` na pasta `report/visualizations/`.*

## Resultado Esperado

Após a execução dos scripts, todas as pastas (`data`, `report/visualizations`) estarão populadas com os arquivos gerados, e os resultados das análises serão exibidos no terminal.

## Observação sobre a Reprodutibilidade

**Importante:** O script `01_data_simulation_and_cleaning.py` utiliza geração de dados aleatórios. Isso significa que **a cada execução, os datasets, os valores numéricos das análises e os gráficos gerados serão ligeiramente diferentes.** Os insights e o relatório presentes neste repositório são baseados em uma única execução (com os datasets e gráficos presentes na pasta analysis_data)

---

## Premissas e Suposições

1.  **Consulta SQL de Junho:** A tarefa solicitava a identificação dos produtos menos vendidos em **junho de 2024**. Como o dataset simulado continha dados apenas de **janeiro a dezembro de 2023**, a consulta foi adaptada para analisar o mês de **junho de 2023**, alinhando-se aos dados disponíveis.
2.  **Tratamento de Dados Faltantes:** Para os registros com a coluna `Quantidade` faltando, optei por preenchê-los com a **média** de todas as quantidades. Em seguida, os valores foram arredondados para o inteiro mais próximo para manter a consistência dos dados (visto que a quantidade de um produto deve ser um número inteiro). Essa abordagem foi escolhida para preservar o máximo de registros no dataset.

---

## Autor

* **Vinícius Moura de Oliveira**
* **Email:** vinicius.m2602@gmail.com
* **LinkedIn:** www.linkedin.com/in/viniciusmouradeoliveira