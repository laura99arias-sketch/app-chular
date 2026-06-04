import pandas as pd
import streamlit as st
import plotly.express as px
# Leer archivo CSV
df_consumo = pd.read_csv('data/sustancias_psicoactivas_limpio_final.csv')
st.set_page_config(layout="wide", initial_sidebar_state="collapsed", page_title="Consumo Año", page_icon="💊")

# Eliminar filas sin dato en la columna 'AÑO' (por si hay)
#df = df_consumo.dropna(subset=['AÑO'])
# Agrupar y contar registros por año
conteo_año = df_consumo.groupby('AÑO').size().reset_index(name='cantidad')
# Ordenar por año para que quede cronológico (por si acaso está desordenado)
conteo_año = conteo_año.sort_values('AÑO')
# Crear gráfico de líneas para mostrar evolución del conteo por año
fig = px.line(conteo_año,
              x='AÑO',
              y='cantidad',
              markers=True,
              title='Evolución del consumo por año')
fig.update_layout(
    xaxis_title='Año',
    yaxis_title='Cantidad de registros',
    yaxis=dict(tickformat=',')
)
# Mostrar en Streamlit
st.title("Crecimiento del consumo por años")
st.plotly_chart(fig)