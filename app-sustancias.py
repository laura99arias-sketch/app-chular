import streamlit as st
with st.sidebar:
    st.markdown("---")
    st.header("Desarrollo del proyecto")
    st.write("Laura Arías")
    st.write("Jesús Uribe")

pg = st.navigation([
    st.Page("pages/portada.py", title="Portada", icon="🏠", default=True),
    st.Page("pages/sexo.py", title="Análisis por sexo", icon="👤"),
    st.Page("pages/Lugar_consumo.py", title="Análisis por lugar de consumo", icon="📍"),
    st.Page("pages/relacio_etapa_educacion.py", title="Relación entre etapa de vida y nivel educativo", icon="👨‍🏫"), 
    st.Page("pages/Consumo_anio.py", title="Análisis del consumo por año", icon="📅"),
    st.Page("pages/localidad.py", title="Mapa de Localidades", icon="🗺️")



])
pg.run()

