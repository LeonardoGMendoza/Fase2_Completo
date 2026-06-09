# Databricks notebook source
# MAGIC %md
# MAGIC # 05 — Exportação NoSQL para MongoDB
# MAGIC
# MAGIC **Tech Challenge — Fase 2 | Arquitetura Medallion**
# MAGIC
# MAGIC **Responsável Original:** Caio
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## O que este notebook faz
# MAGIC
# MAGIC Este script lê as tabelas analíticas geradas na camada **Gold** e as grava em coleções no **MongoDB**.
# MAGIC Esta etapa representa a disponibilidade dos dados processados para aplicações externas de forma escalável e com baixa latência (NoSQL).
# MAGIC
# MAGIC *Pré-requisito:* Ter rodado `04_carga_camada_gold.py` e configurar as credenciais do MongoDB no cluster Spark.

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Configurações de Conexão com MongoDB

# COMMAND ----------
from pyspark.sql import functions as F

# Configuração da URI de conexão (substitua com suas credenciais ou string do Atlas)
# Para um MongoDB rodando local via Docker na porta padrão sem senha:
mongo_uri = "mongodb://127.0.0.1:27017/tech_challenge_fase2"

print(f"🔗 Preparando exportação para MongoDB: {mongo_uri}")

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Mapeamento das tabelas Gold para as coleções do MongoDB

# COMMAND ----------
tabelas_para_exportar = {
    # Tabela Gold (Delta) : Coleção no MongoDB
    "gold.tc_fato_vendas_enriquecida": "fato_vendas_detalhada",
    "gold.tc_agg_vendas_por_categoria": "vendas_categoria",
    "gold.tc_agg_vendas_por_estado": "vendas_estado",
    "gold.tc_agg_vendas_por_canal": "vendas_canal",
    "gold.tc_agg_vendas_por_segmento": "vendas_segmento",
    "gold.tc_agg_tendencia_mensal": "tendencia_mensal"
}

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Leitura e Gravação

# COMMAND ----------
for tabela, colecao in tabelas_para_exportar.items():
    print(f"Lendo dados de {tabela}...")
    
    try:
        # Lê a tabela Gold
        df = spark.read.table(tabela)
        
        # Converte tipos de data/timestamp para string ou cast específico se necessário,
        # O conector do MongoDB lida bem com tipos Spark nativos.
        
        print(f"Gravando {df.count()} registros na coleção '{colecao}'...")
        
        # Grava no MongoDB
        (
            df.write
            .format("mongo")
            .mode("overwrite")
            .option("uri", mongo_uri)
            .option("collection", colecao)
            .save()
        )
        print(f"✅ Coleção '{colecao}' exportada com sucesso!\n")
    except Exception as e:
        print(f"❌ Erro ao exportar {tabela}: {e}")

# COMMAND ----------
# MAGIC %md
# MAGIC ## Conclusão
# MAGIC
# MAGIC O pipeline de Engenharia de Dados está finalizado e os dados já podem ser consumidos via MongoDB.
