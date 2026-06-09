# 📊 Tech Challenge - Fase 2 | AI Scientist FIAP

## 🛒 Pipeline de E-commerce e Vendas

### 📝 Contexto de Negócio e Metodologia CRISP-DM

> **TODO: WINNY**
> Descrever detalhadamente as etapas do CRISP-DM aplicadas ao projeto de análise de vendas e E-commerce.

---

### 🏗️ Arquitetura da Solução (Medallion & NoSQL)

Abaixo apresentamos o fluxo arquitetural de dados do nosso projeto, desenhado para escalar análises de E-commerce.

```mermaid
graph TD
    subgraph "Origens Transacionais"
        A[DynamoDB Streams] --> D
        B[AWS DMS / CDC] --> D
        C[Arquivos JSON] --> D
    end

    subgraph "Data Lakehouse (Databricks / PySpark)"
        D[(Camada Bronze)] -- "Ingestão Raw" --> E[(Camada Silver)]
        E -- "Limpeza, Tipagem, Deduplicação" --> F[(Camada Gold)]
        F -- "Agregações de Negócio (Joins)" --> G{Exportação}
    end

    subgraph "Consumo Analítico"
        G --> H[(MongoDB / NoSQL)]
        H -- "Consultas Baixa Latência" --> I[Streamlit Dashboard]
    end

    style D fill:#cd7f32,stroke:#333,stroke-width:2px
    style E fill:#c0c0c0,stroke:#333,stroke-width:2px
    style F fill:#ffd700,stroke:#333,stroke-width:2px
    style H fill:#4DB33D,stroke:#333,stroke-width:2px
    style I fill:#FF4B4B,stroke:#333,stroke-width:2px
```

> **TODO: WINNY**
> Apoiando-se no diagrama acima, descrever o conceito de Data Lakehouse e o funil da Arquitetura Medallion (Bronze, Silver e Gold) utilizada neste projeto. Explicar o porquê de cada camada.

---

### 👥 Divisão Operacional do Squad

* **Engenharia de Dados (PySpark - Silver/Gold):** Leonardo
* **Infraestrutura & Persistência NoSQL:** Caio
* **Governança, Negócio & Documentação:** Winny
* **Business Intelligence & Storytelling (Streamlit):** Reinaldo
