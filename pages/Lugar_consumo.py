import pandas as pd
import streamlit as st
import plotly.graph_objects as go
# Leer datos
df_lugar= pd.read_csv("data/sustancias_psicoactivas_limpio_final.csv")
st.set_page_config(layout="wide", initial_sidebar_state="collapsed", page_title="Lugar de consumo", page_icon="🛖")

# Lista de columnas con respuestas Sí/No
columnas_consumo = [
    'CONSUME EN EL HOGAR',
    'CONSUME EN PARQUES',
    'CONSUME EN LA ESCUELA',
    'CONSUME EN BARES'
    
]
# Limpieza básica: convertir todas las respuestas a minúsculas y limpiar espacios
for col in columnas_consumo:
    df_lugar[col] = df_lugar[col].astype(str).str.lower().str.strip()

# Función para normalizar respuestas y que "si" o "sí" se consideren iguales
def normalizar_respuesta(valor):
    valor = str(valor).strip().lower()
    if valor in ['sí', 'si']:
        return 'sí'
    elif valor == 'no':
        return 'no'
    else:
        return valor  # Por si existe otro valor, lo deja como está
# Aplicar normalización en todas las columnas
for col in columnas_consumo:
    df_lugar[col] = df_lugar[col].apply(normalizar_respuesta)


# Selector de columnas en la app
st.title("Análisis interactivo de consumo")
seleccion = st.multiselect(
    "Selecciona los lugares que quieres visualizar",
    options=columnas_consumo,
    default=columnas_consumo  # por defecto muestra todas
)
if not seleccion:
    st.warning("Por favor selecciona al menos un lugar para mostrar.")
else:
    # Preparar datos para la gráfica
    datos = []
    for respuesta in ['sí', 'no']:
        conteos = []
        for col in seleccion:
            conteo = (df_lugar[col] == respuesta).sum()
            conteos.append(conteo)
        datos.append(go.Bar(
            name=respuesta.capitalize(),
            x=seleccion,
            y=conteos
        ))
    fig = go.Figure(data=datos)
    fig.update_layout(
        barmode='stack',
        title="Cantidad de respuestas Sí y No por lugar de consumo",
        yaxis_title="Cantidad de respuestas",
        xaxis_title="Lugar",
        legend_title="Respuesta"
    )
    st.plotly_chart(fig)
