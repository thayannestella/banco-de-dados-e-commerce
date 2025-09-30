# Projeto: Análise de Dados de Vendas e Perfil de Clientes 📊

## Visão Geral

Este projeto consiste na criação de um pipeline de dados (data pipeline) que automatiza a ingestão, o tratamento e a visualização de dados de vendas. O objetivo final é gerar um dashboard interativo que proporciona insights claros sobre o desempenho das vendas e o comportamento dos clientes de uma empresa.

## Tecnologias Utilizadas

* **Python:** Linguagem de programação para a automação do fluxo de dados.
    * `psycopg2`: Biblioteca para a conexão e interação com o PostgreSQL.
* **PostgreSQL:** Sistema de gerenciamento de banco de dados relacional para armazenamento dos dados tratados.
* **Power BI:** Ferramenta de Business Intelligence utilizada para a criação do dashboard e visualização dos dados.
* **Visual Studio Code (VS Code):** Ambiente de desenvolvimento integrado (IDE) utilizado para a criação e execução dos scripts.

---

## Estrutura e Fluxo do Projeto

O projeto segue um fluxo **ELT (Extract, Load, Transform)**, onde os dados passam pelas seguintes etapas:

1.  **Extração:** Os dados brutos são extraídos de um arquivo CSV.
2.  **Carga:** Um script Python carrega os dados diretamente para uma tabela no PostgreSQL.
3.  **Transformação e Análise:** As transformações e análises são realizadas no Power BI.

## Como Utilizar

Para replicar este projeto, siga as instruções abaixo:

1.  **Baixe o Conjunto de Dados:**
    * Faça o download do arquivo `dados.csv` através deste link: 
    * [Kaggle](https://www.kaggle.com/datasets/carrie1/ecommerce-data?resource=download)
2.  **Configuração do Ambiente:**
    * Certifique-se de que o **Python** e o **PostgreSQL** estejam instalados em sua máquina.
    * Instale a biblioteca `psycopg2` via pip: `pip install psycopg2-binary`.
3.  **Execução do Script:**
    * Ajuste as informações de conexão no script Python (`mandar_dados.py`) para corresponder às suas credenciais do PostgreSQL.
    * Execute o script para criar a tabela no banco de dados e importar os dados.
4.  **Visualização no Power BI:**
    * Abra o Power BI Desktop e conecte-se à sua base de dados PostgreSQL.
    * Importe a tabela `dados_brutos` e crie as visualizações conforme a documentação do projeto.

---

## Dashboard de Análise

O dashboard final inclui visualizações chave para a tomada de decisão:

* Tendência de vendas e receita ao longo do tempo.
* Ranking dos produtos mais vendidos por quantidade.
* Distribuição geográfica de clientes e receita por país.

## Contato

Para dúvidas ou sugestões, sinta-se à vontade para me contatar.
