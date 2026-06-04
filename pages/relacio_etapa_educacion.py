import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np 
import plotly.express as px 

ruta = 'data/sustancias_psicoactivas_limpio_final.csv'
df_etapa = pd.read_csv(ruta)
st.set_page_config(layout="wide", initial_sidebar_state="collapsed", page_title="Relación etapa-educación", page_icon="👨‍🏫")

valores_sin_dato = ['sin dato', 'sin datos', 'no aplica', 'n/a', '-', 'desconocido']
df_etapa['EDUCACIÓN'] = df_etapa['EDUCACIÓN'].astype(str).str.lower().str.strip()
df_etapa['ETAPA'] = df_etapa['ETAPA'].astype(str).str.lower().str.strip()
df_etapa = df_etapa[
    (~df_etapa['EDUCACIÓN'].isin(valores_sin_dato)) &
    (~df_etapa['ETAPA'].isin(valores_sin_dato)) &
    (df_etapa['EDUCACIÓN'] != '') &
    (df_etapa['ETAPA'] != '')
]
# Verifica datos
st.write("Ejemplo de datos filtrados:")
##st.write(df_etapa.head())
st.write(f"Cantidad de filas después del filtro: {len(df_etapa)}")
conteo = df_etapa.groupby(['ETAPA', 'EDUCACIÓN']).size().reset_index(name='CANTIDAD')
fig = px.bar(
    conteo, 
    x='ETAPA', 
    y='CANTIDAD', 
    color='EDUCACIÓN', 
    barmode='group',
    text='CANTIDAD',
    title='Distribución de niveles de educación según etapa.'
)
fig.update_layout(yaxis_title='Cantidad')
st.title('Análisis de educación por etapa')
st.plotly_chart(fig)