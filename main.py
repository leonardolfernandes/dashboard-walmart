import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from graficos import grafico_lojas, grafico_feriado, grafico_ano, grafico_mes

st.set_page_config(
    page_title="Dashboard Walmart",
    page_icon="📊",
    layout="wide"
)

def formatar_valor(valor):
    if valor >= 1_000_000_000:
        return f"{valor / 1_000_000_000:.2f} bi"
    elif valor >= 1_000_000:
        return f"{valor / 1_000_000:.2f} mi"
    else:
        return f"{valor:.2f}"

st.markdown("""
    <style>
        /* Nome dos indicadores */
        [data-testid="stMetricLabel"] p {
            font-size: 20px !important;
            color: #000000 !important;
        }

        /* Valor dos indicadores */
        [data-testid="stMetricValue"]  {
            font-size: 30px !important;
            font-weight: 700 !important;
            color: #000000 !important;
        }

        /* Cards dos indicadores */
        [data-testid="stMetric"]  {
            background-color: #F0F8FF;
            border: 1px solid #e5e7eb;
            padding: 20px;
        }
    </style>
""", unsafe_allow_html=True)

# [data-testid="stMetricLabel"] seleciona o componente que contém o titulo da metrica
# p seleciona o elemento de texto dentro desse componente
# font-size: 20px define o tamanho da fonte.
# !important dá prioridade à regra CSS, caso exista outra regra concorrente.

def main():

    df = pd.read_csv(
    "Walmart_Sales.csv"
    )

    st.title(
        "📊 Dashboard de Vendas - Walmart"
    )

    st.write(
        "Análise visual das vendas das lojas Walmart"
    )

    # Indicadores
    faturamento_total = (
        df["Weekly_Sales"].sum()
    )

    media_vendas = (
        df["Weekly_Sales"].mean()
    )

    maior_venda = (
        df["Weekly_Sales"].max()
    )

    quantidade_lojas = (
        df["Store"].nunique()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "💰Faturamento Total",
        f"US$ {formatar_valor(faturamento_total)}"
    )

    col2.metric(
        "📈Média de Vendas",
        f"US$ {formatar_valor(media_vendas)}"
    )

    col3.metric(
        "🏆Maior Venda",
        f"US$ {formatar_valor(maior_venda)}"
    )

    col4.metric(
        "🏪Quantidade de Lojas",
        quantidade_lojas
    )

    st.markdown("---")
    
    # print(df)

    # quanats linhas e colunas tem
    # print(df.shape)

    # quais são as colunas
    # print(df.columns)

    # print(['Weekly Sales'])

    st.subheader(
        "Análise de Vendas"
    )

    col_g1, col_g2 = st.columns(2)

    with col_g1:
        grafico_lojas(df)
    with col_g2:
        grafico_feriado(df)

    st.write("")

    col_g3, col_g4 = st.columns(2)

    with col_g3:
        grafico_ano(df)
    with col_g4:
        grafico_mes(df)

if(__name__ == "__main__"):
    main()