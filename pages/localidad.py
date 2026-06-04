import streamlit as st
import pandas as pd
import pydeck as pdk
# Ruta del archivo
ruta = 'data/sustancias_psicoactivas_limpio_final.csv'
# Cargar datos
df = pd.read_csv(ruta)
# Valores inválidos a eliminar
valores_no_validos = ['n.a.', 'sin dato', '(vacías)']
# Normalizar texto para localidad y filtrar
df['LOCALIDAD_clean'] = df['LOCALIDAD'].astype(str).str.lower().str.strip()
df = df[~df['LOCALIDAD_clean'].isin(valores_no_validos)]
# Diccionario con coordenadas (agrega las localidades que tengas)
coordenadas_localidades = {
    'antonio nariño': (4.5981, -74.1177),
    'barrios unidos': (4.6776, -74.0826),
    'bosa': (4.6128, -74.2196),
    'candelaria': (4.6029, -74.0663),
    'chapinero': (4.6510, -74.0608),
    'ciudad bolívar': (4.5409, -74.1774),
    'engativá': (4.7229, -74.1143),
    'fontibón': (4.6939, -74.1745),
    'kennedy': (4.6286, -74.1690),
    'mártires': (4.6000, -74.0700),
    'puente aranda': (4.6213, -74.1083),
    'rafael uribe': (4.5972, -74.1098),
    'san cristóbal': (4.5927, -74.0635),
    'santa fe': (4.6152, -74.0696),
    'suba': (4.7466, -74.0889),
    'sumapaz': (4.3212, -74.2711),
    'teusaquillo': (4.6466, -74.0890),
    'tunjuelito': (4.5737, -74.1106),
    'usaquén': (4.7424, -74.0305),
    'usme': (4.5440, -74.1325)
}
# Agregar lat y lon
df['lat'] = df['LOCALIDAD_clean'].map(lambda x: coordenadas_localidades.get(x, (None, None))[0])
df['lon'] = df['LOCALIDAD_clean'].map(lambda x: coordenadas_localidades.get(x, (None, None))[1])
# Eliminar filas sin coordenadas
df_map = df.dropna(subset=['lat', 'lon'])
# Sidebar para filtro de localidades
st.sidebar.title("Filtrar localidades")
localidades_disponibles = sorted(df_map['LOCALIDAD_clean'].unique())
seleccion_localidades = st.sidebar.multiselect(
    "Selecciona localidades",
    options=localidades_disponibles,
    default=localidades_disponibles  # Mostrar todas por defecto
)
# Filtrar dataframe por seleccion
df_filtrado = df_map[df_map['LOCALIDAD_clean'].isin(seleccion_localidades)]
# Mostrar información adicional: conteo registros por localidad
conteo = df_filtrado['LOCALIDAD_clean'].value_counts().rename_axis('LOCALIDAD').reset_index(name='Cantidad')
st.sidebar.write("Cantidad de registros por localidad:")
st.sidebar.dataframe(conteo)
# Configurar vista del mapa según selección
if not df_filtrado.empty:
    centro_lat = df_filtrado['lat'].mean()
    centro_lon = df_filtrado['lon'].mean()
else:
    centro_lat = 4.65   # Centro de Bogotá por defecto
    centro_lon = -74.08
view_state = pdk.ViewState(
    latitude=centro_lat,
    longitude=centro_lon,
    zoom=10,
    pitch=0,
)
# Capa con puntos y tooltip mostrando nombre y cantidad
layer = pdk.Layer(
    "ScatterplotLayer",
    data=conteo.merge(
        pd.DataFrame.from_dict(coordenadas_localidades, orient='index', columns=['lat', 'lon']).reset_index().rename(columns={'index':'LOCALIDAD'}),
        left_on='LOCALIDAD', right_on='LOCALIDAD', how='left'
    ),
    get_position='[lon, lat]',
    get_color='[0, 128, 255, 160]',
    get_radius=500,
    pickable=True,
    auto_highlight=True,
)
tooltip = {
    "html": "<b>Localidad:</b> {LOCALIDAD} <br/> <b>Registros:</b> {Cantidad}",
    "style": {
        "backgroundColor": "steelblue",
        "color": "white"
    }
}
r = pdk.Deck(
    layers=[layer],
    initial_view_state=view_state,
    tooltip=tooltip
)
st.title("Mapa interactivo de localidades de consumo")
st.pydeck_chart(r)
