#importamos las librerias necesarias para el proyecto

import  streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import numpy as np  


st.set_page_config(layout="wide", initial_sidebar_state="collapsed", page_title="Inicio", page_icon="⏳")

st.image('img/Banner.png', use_container_width=True)
st.title("¿Cómo está el panorama de drogas en los municipios de Cundinamarca?")

st.write("""
*Esta muestra busca enfocar el consumo de sustancias y mostrar qué variables y factores han influido en su aumento durante la última década.**         
""")

st.markdown("""
### Temas principales a analizar:
- <span style="color:red;">🔴</span> **Consumo por sexo**
- <span style="color:red;">🔴</span> **Lugar donde se consume**
- <span style="color:red;">🔴</span> **Relación entre etapa de vida y nivel educativo**
- <span style="color:red;">🔴</span> **Análisis del consumo por año**
- <span style="color:red;">🔴</span> **Mapa de Localidades**
""", unsafe_allow_html=True)
st.divider()

st.subheader("¿Por que es importante este análisis?")

st.warning("Analizar los datos es fundamental para entender las tendencias y tomar decisiones informadas.")

st.write("Los datos nos permiten:")
st.write("Usa el **menú lateral** para navegar entre los análisis:")
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.markdown("**Análisis por sexo**")
    st.caption("Gráfico donde se muestra que sexo presenta mayor consumo de sustancias psicoactivas")
with col2:
    st.markdown("**Análisis por lugar de consumo**")
    st.caption("Gráfico de barras de cantidad de registros por lugar donde se consume sustancias psicoactivas")
with col3:
    st.markdown("**Relación entre etapa de vida y nivel educativo**")
    st.caption("Gráfico de barras donde se compara la cantidad de registros por etapa de vida y nivel educativo")
with col4:
    st.markdown("**Consumo por años **")
    st.caption("Gráfico de líneas para mostrar la evolución del consumo de sustancias psicoactivas por año")
with col5:
    st.markdown("**Mapa de Localidades**")
    st.caption("Mapa de calor para mostrar el consumo de sustancias psicoactivas por localidad")
st.divider()

st.markdown("- Identificar localidades con mayor consumo")
st.markdown("- Planificar programas de prevención y tratamiento")
st.markdown("- Apoyar las poblaciones más vulnerables")

st.markdown(
    """
    <div style="text-align: center; margin-top: 40px; font-weight: bold; font-size: 18px;">
        Proyecto Bootcamp Análisis de datos Expolrador - Talento Tech - 2026
    </div>
    """,
    unsafe_allow_html=True
)