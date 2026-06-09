"""
SQUAD: Testes Automatizados de Qualidade (QA/MLOps)
OBJETIVO: Validar as regras de negócio da Camada Silver para o Tech Challenge Fase 2 (E-commerce)
"""

import pytest

# Simulação das funções de transformação da Camada Silver
def calcular_valor_total(quantidade, preco_unitario):
    if quantidade is None or preco_unitario is None:
        return 0.0
    return round(quantidade * preco_unitario, 2)

def classificar_canal_venda(origem):
    if str(origem).startswith("Loja"):
        return "Loja Física"
    return "Online"

def test_deve_calcular_valor_total_corretamente():
    # Cenário: Compra de 3 itens a R$ 150.50 cada
    resultado = calcular_valor_total(3, 150.50)
    assert resultado == 451.50

def test_deve_retornar_zero_para_valores_nulos():
    # Cenário: Tratar dados faltantes/corrompidos da Bronze
    assert calcular_valor_total(None, 100.0) == 0.0
    assert calcular_valor_total(2, None) == 0.0

def test_deve_classificar_canal_loja_fisica():
    # Cenário: Origem começa com "Loja" (Ex: Loja-SP, Loja-RJ)
    assert classificar_canal_venda("Loja-SP") == "Loja Física"
    assert classificar_canal_venda("Loja-BH") == "Loja Física"

def test_deve_classificar_canal_online_padrao():
    # Cenário: Qualquer outra origem que não seja Loja (Ex: Site, App, Marketplace)
    assert classificar_canal_venda("Site-Web") == "Online"
    assert classificar_canal_venda("App-Mobile") == "Online"