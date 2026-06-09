# 📑 Premissas de Negócio e Governança do Pipeline — Fase 2

## 1. Contexto do Problema (Pipeline de Vendas e E-commerce)

> **TODO: WINNY**
> Descrever o cenário fictício de e-commerce e os problemas de negócio que estamos resolvendo com esse pipeline de dados.

## 2. Regras de Limpeza e Transformação (Silver Layer)

> **TODO: WINNY**
> Documentar as premissas de limpeza de dados: remoção de nulos críticos, tipos de dados convertidos e regras de deduplicação (usando o trabalho do Leonardo na Silver como base).

## 3. Arquitetura Medallion Aplicada (Mapeamento de Camadas)

* [x] **Bronze (Raw):** Dados de simulações do DynamoDB, DMS/CDC e arquivos locais.
* [x] **Silver (Trusted):** Dados limpos por PySpark.
* [x] **Gold (Refined):** Agregações analíticas prontas.
