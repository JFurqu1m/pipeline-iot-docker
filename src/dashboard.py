import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

USUARIO = "postgres"
SENHA = "postgres"
HOST = "localhost"
PORTA = "5432"
BANCO = "iot_db"

engine = create_engine(
    f"postgresql+psycopg2://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{BANCO}"
)

st.set_page_config(
    page_title="Dashboard IoT - Temperaturas",
    layout="wide"
)

st.title("Dashboard de Temperaturas IoT")
st.write("Análise das leituras de temperatura coletadas por dispositivos IoT.")

def carregar_dados(view_name):
    return pd.read_sql(f"SELECT * FROM {view_name}", engine)

st.header("Média de Temperatura por Ambiente")
df_media = carregar_dados("avg_temp_por_dispositivo")
fig1 = px.bar(
    df_media,
    x="room_id",
    y="media_temperatura",
    title="Média de Temperatura por Ambiente"
)
st.plotly_chart(fig1, use_container_width=True)

st.header("Quantidade de Leituras por Hora")
df_hora = carregar_dados("leituras_por_hora")
fig2 = px.line(
    df_hora,
    x="hora",
    y="quantidade_leituras",
    markers=True,
    title="Leituras por Hora do Dia"
)
st.plotly_chart(fig2, use_container_width=True)

st.header("Temperatura Máxima e Mínima por Dia")
df_dia = carregar_dados("temp_max_min_por_dia")
fig3 = px.line(
    df_dia,
    x="data",
    y=["temperatura_maxima", "temperatura_minima"],
    markers=True,
    title="Temperaturas Máximas e Mínimas por Dia"
)
st.plotly_chart(fig3, use_container_width=True)

st.success("Dashboard carregado com sucesso.")