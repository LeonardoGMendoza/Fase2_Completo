import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dashboard de Vendas", page_icon="🛒", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #1a1a1a; color: white; }
    h1, h2, h3, p, div { color: white !important; }
    .metric-card { 
        background-color: #333333; 
        border-radius: 10px; 
        padding: 20px; 
        text-align: center; 
        box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.5); 
    }
    .metric-value { font-size: 2em; font-weight: bold; color: #4CAF50; }
    .metric-title { font-size: 1.2em; margin-bottom: 10px; }
    </style>
""", unsafe_allow_html=True)

st.title("🛒 Monitor de Performance - E-commerce e Vendas")
st.markdown("Fase 2: Data Architecture, Pipeline Medallion e Persistência Poliglota NoSQL")

# Dados simulados (pois o banco NoSQL ainda será populado pelo Caio)
dados = {
    "Categoria": ["Eletrônicos", "Roupas", "Casa", "Alimentos", "Eletrônicos", "Roupas"],
    "Estado": ["SP", "RJ", "MG", "SP", "BA", "SC"],
    "Canal": ["Online", "Loja Física", "Online", "Loja Física", "Online", "Online"],
    "Valor Total": [1500.50, 300.00, 850.75, 120.00, 2300.00, 450.00],
    "Quantidade": [2, 3, 1, 5, 1, 2]
}
df = pd.DataFrame(dados)

# Sidebar
st.sidebar.title("Filtros Estratégicos")
st.sidebar.markdown("Use os parâmetros abaixo para simular cenários de vendas:")
filtro_canal = st.sidebar.multiselect("Filtrar por Canal de Venda:", options=df["Canal"].unique(), default=df["Canal"].unique())
filtro_categoria = st.sidebar.multiselect("Filtrar por Categoria:", options=df["Categoria"].unique(), default=df["Categoria"].unique())

df_filtrado = df[(df["Canal"].isin(filtro_canal)) & (df["Categoria"].isin(filtro_categoria))]

# KPIs
receita_total = df_filtrado["Valor Total"].sum()
vendas_totais = df_filtrado["Quantidade"].sum()
ticket_medio = receita_total / vendas_totais if vendas_totais > 0 else 0

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="metric-card"><div class="metric-title">💰 Receita Total</div><div class="metric-value">R$ {receita_total:,.2f}</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><div class="metric-title">📦 Itens Vendidos</div><div class="metric-value">{vendas_totais}</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><div class="metric-title">📈 Ticket Médio</div><div class="metric-value">R$ {ticket_medio:,.2f}</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="metric-card"><div class="metric-title">🗄️ Camada de Persistência</div><div class="metric-value" style="color:yellow; font-size: 1.2em;">Aguardando NoSQL (Caio)</div></div>', unsafe_allow_html=True)

st.divider()

col_chart1, col_chart2 = st.columns(2)
with col_chart1:
    st.subheader("🎯 Receita por Categoria")
    receita_categoria = df_filtrado.groupby("Categoria")["Valor Total"].sum().reset_index()
    st.bar_chart(receita_categoria.set_index("Categoria"))

with col_chart2:
    st.subheader("📍 Receita por Estado")
    receita_estado = df_filtrado.groupby("Estado")["Valor Total"].sum().reset_index()
    st.bar_chart(receita_estado.set_index("Estado"))