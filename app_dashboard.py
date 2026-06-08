import streamlit as st
import pandas as pd
import plotly.express as px
from pymongo import MongoClient

# Configuração da página
st.set_page_config(page_title="Dashboard de Vendas", page_icon="📈", layout="wide")

st.title("📈 Tech Challenge Fase 2 - Dashboard Analítico")
st.markdown("Visão consolidada das vendas processadas na Camada Gold e disponibilizadas no MongoDB.")

# Função para conectar ao MongoDB e carregar dados
@st.cache_data(ttl=600)
def load_data(collection_name):
    try:
        # Tenta conectar ao MongoDB local
        client = MongoClient("mongodb://127.0.0.1:27017/", serverSelectionTimeoutMS=2000)
        db = client["tech_challenge_fase2"]
        collection = db[collection_name]
        data = list(collection.find({}, {"_id": 0}))
        if data:
            return pd.DataFrame(data)
        else:
            return pd.DataFrame()
    except Exception as e:
        st.error(f"Erro ao conectar no MongoDB: {e}")
        return pd.DataFrame()

# Tentar carregar as coleções principais
df_tendencia = load_data("tendencia_mensal")
df_categoria = load_data("vendas_categoria")
df_canal = load_data("vendas_canal")
df_estado = load_data("vendas_estado")

if df_tendencia.empty or df_categoria.empty:
    st.warning("⚠️ Os dados do MongoDB não foram encontrados. Certifique-se de subir o banco e executar o script 05_export_nosql_mongodb.py.")
    st.stop()

# KPIs Superiores
st.markdown("### 📊 Visão Geral")
col1, col2, col3, col4 = st.columns(4)

total_receita = df_categoria['receita_total'].sum()
total_vendas = df_categoria['total_vendas'].sum()
ticket_medio_geral = total_receita / total_vendas if total_vendas > 0 else 0
total_clientes = df_categoria['clientes_distintos'].sum()

col1.metric("Receita Total", f"R$ {total_receita:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
col2.metric("Total de Vendas", f"{total_vendas:,}")
col3.metric("Ticket Médio", f"R$ {ticket_medio_geral:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
col4.metric("Clientes Distintos", f"{total_clientes:,}")

st.markdown("---")

# Linha 1 de Gráficos
col_a, col_b = st.columns(2)

with col_a:
    st.markdown("#### Receita Mensal")
    # Formata a coluna ano_mes se necessário
    fig_tendencia = px.line(df_tendencia, x='ano_mes', y='receita_total', markers=True, 
                            title="Evolução de Receita por Mês",
                            labels={'ano_mes': 'Mês', 'receita_total': 'Receita (R$)'})
    st.plotly_chart(fig_tendencia, use_container_width=True)

with col_b:
    st.markdown("#### Receita por Categoria")
    fig_cat = px.bar(df_categoria.sort_values('receita_total', ascending=True), 
                     x='receita_total', y='categoria', orientation='h',
                     title="Performance por Categoria",
                     labels={'receita_total': 'Receita (R$)', 'categoria': 'Categoria'},
                     color='receita_total', color_continuous_scale='Blues')
    st.plotly_chart(fig_cat, use_container_width=True)

st.markdown("---")

# Linha 2 de Gráficos
col_c, col_d = st.columns(2)

with col_c:
    st.markdown("#### Receita por Canal")
    fig_canal = px.pie(df_canal, values='receita_total', names='canal', hole=0.4,
                       title="Distribuição de Vendas: Loja Física vs Online",
                       color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig_canal, use_container_width=True)

with col_d:
    st.markdown("#### Vendas por Estado")
    fig_estado = px.treemap(df_estado, path=['estado_venda'], values='receita_total',
                            title="Proporção de Receita por Estado",
                            color='receita_total', color_continuous_scale='Greens')
    st.plotly_chart(fig_estado, use_container_width=True)

st.caption("Dashboard desenvolvido para a Fase 2 do Tech Challenge.")
