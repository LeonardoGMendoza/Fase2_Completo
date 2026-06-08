# 📈 Tech Challenge - Fase 2 (Data Prepare)

Este repositório contém a solução completa de ponta a ponta para a **Fase 2 (Data Prepare)** do Tech Challenge da Pós-Graduação em AI Scientist da FIAP. O projeto foi desenhado utilizando a metodologia CRISP-DM e implementado através de uma Arquitetura Medallion.

## 👥 Membros e Responsabilidades Cobertas
Esta solução de "retaguarda" cobre o escopo completo:
*   **Pipeline PySpark (Leonardo):** Ingestão, limpeza e transformação de dados nas camadas Silver e Gold.
*   **Arquitetura e Documentação (Winny):** Estrutura técnica e documentação do fluxo de dados baseada em boas práticas (CRISP-DM e Medallion).
*   **Infraestrutura e NoSQL (Caio):** Conexão do Spark e persistência das bases analíticas no MongoDB para consumo em baixa latência.
*   **Visualização e Storytelling (Reinaldo):** Dashboard interativo desenvolvido em Streamlit, lendo dados direto do NoSQL.

---

## 🏗️ Arquitetura de Dados

### 1. Metodologia CRISP-DM Adaptada
O desenvolvimento seguiu os princípios iterativos do CRISP-DM:
1.  **Business Understanding:** Compreender o objetivo de negócios (analisar vendas, comportamento do cliente, receita por categoria/estado).
2.  **Data Understanding:** Análise exploratória dos eventos simulados (DynamoDB Streams, CDC/DMS e arquivos locais).
3.  **Data Preparation (Foco da Fase 2):** Processamento massivo usando Apache Spark / Databricks seguindo a Arquitetura Medallion.
4.  **Modeling / Evaluation:** Criação de agregações analíticas que servem de "modelo de dados analítico" na camada Gold.
5.  **Deployment:** Disponibilização dos dados em um banco NoSQL (MongoDB) e criação de um Dashboard (Streamlit).

### 2. Arquitetura Medallion (Data Lakehouse)
O coração da engenharia de dados deste projeto usa o formato **Delta Lake**:
*   🥉 **Bronze (`02_carga_camada_bronze.py`):** Ingestão raw (crua) dos arquivos e simulações transacionais mantendo o formato original (preserva histórico e rastreabilidade).
*   🥈 **Silver (`03_carga_camada_silver.py`):** Limpeza, tipagem correta de dados (cast), deduplicação, padronização de textos e filtro de nulos críticos. Enriquecimento leve (ex: cálculo de `valor_total`).
*   🥇 **Gold (`04_carga_camada_gold.py`):** Tabelas agregadas focadas no negócio. É feito o JOIN entre Vendas e Clientes. São criados agregados por Estado, Categoria, Canal de Vendas, Segmento e Tendência Mensal.

---

## ⚙️ Como Executar o Projeto Localmente

### Pré-requisitos
*   **Python 3.9+** instalado.
*   **Docker e Docker Compose** instalados (para o MongoDB).
*   Ambiente **Apache Spark / Databricks** (pode ser o Databricks Community Edition ou Spark local).

### Passo 1: Subir a Infraestrutura NoSQL (MongoDB)
Para armazenar a camada Gold:
```bash
docker-compose up -d
```
*Isso iniciará o MongoDB na porta 27017 e o Mongo Express (interface web) na porta 8081.*

### Passo 2: Executar o Pipeline PySpark
Se estiver usando um ambiente Spark local ou Databricks, execute os notebooks/scripts na seguinte ordem:
1.  `01_criacao_origens_transacionais.py` (Gera os dados fictícios).
2.  `02_carga_camada_bronze.py` (Grava tabelas na Bronze).
3.  `03_carga_camada_silver.py` (Limpa e tipifica, grava na Silver).
4.  `04_carga_camada_gold.py` (Gera agregações de negócio, grava na Gold).
5.  `05_export_nosql_mongodb.py` (Lê da Gold e insere os documentos nas coleções do MongoDB).

*(Lembre-se de configurar a dependência `mongo-spark-connector` no seu cluster Spark).*

### Passo 3: Executar o Dashboard (Streamlit)
O Dashboard consumirá as informações armazenadas no MongoDB local.

1. Instale as dependências do Python:
```bash
pip install -r requirements.txt
```

2. Inicie a aplicação Streamlit:
```bash
streamlit run app_dashboard.py
```
*O Dashboard abrirá no seu navegador padrão (geralmente em `http://localhost:8501`), mostrando os KPIs e gráficos interativos de receita, vendas por estado, categoria e canais.*

---

## 🚀 Tecnologias Utilizadas
*   **Linguagem:** Python
*   **Processamento Distribuído:** Apache Spark (PySpark)
*   **Armazenamento de Lakehouse:** Delta Lake
*   **Banco de Dados NoSQL:** MongoDB
*   **Containerização:** Docker
*   **Data Visualization:** Streamlit & Plotly
