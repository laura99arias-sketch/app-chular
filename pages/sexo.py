import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np 
import plotly.express as px 

ruta = 'data/sustancias_psicoactivas_limpio_final.csv'
df_sexo = pd.read_csv(ruta)
st.set_page_config(layout="wide", initial_sidebar_state="collapsed", page_title="Datos_sexo", page_icon="🫂")
st.dataframe(df_sexo, hide_index=True)
df_sexo= df_sexo['SEXO'].value_counts().reset_index()
df_sexo.columns = ['SEXO', 'CANTIDAD']
fig = px.pie(df_sexo, values= 'CANTIDAD',  names='SEXO', title='Distribución del consumo por sexo')
st.plotly_chart(fig, use_container_width=True)