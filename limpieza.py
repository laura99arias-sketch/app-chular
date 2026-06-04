from turtle import st
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np  
import os
ruta = 'data/sustancias_psicoactivas_limpio.xlsx'
df = pd.read_excel(ruta)
st.dataframe(df, hide_index=True)
df.to_csv('data/sustancias_psicoactivas_limpio_final.csv', index=False)
print(df.isnull().sum())



##df.dropna(axis='columns')

##df.dropna(axis='rows')

##st.title('Consumo de Sustancias Psicoactivas ')
##st.header('Análisis de datos sobre el consumo de sustancias psicoactivas en Cundinamarca')




##df.rename(columns=
  ##        {'NOMBRELOCALIDADRESIDENCIA': 'LOCALIDAD', 'TIPOASEGURAMIENTO': 'REGIMEN', 'SITIOHABITUALCONSUMO_VIVIENDA': 'CONSUME EN EL HOGAR',
   ##        'SITIOHABITUALCONSUMO_EST_EDUCATIVO' : 'CONSUME EN LA ESCUELA', 'ANO' : 'AÑO', 'SITIOHABITUALCONSUMO_PARQUE' : 'CONSUME EN PARQUES',
   ##        'SITIOHABITUALCONSUMO_BARES_TABERNAS' : 'CONSUME EN BARES', 'NIVELEDUCATIVO' : 'EDUCACIÓN', 'CURSO_DE_VIDA' : 'ETAPA',
    ##       'COMOACUDIOTRATAMIENTO' : 'ACUDIO A TRATAMIENTO', 'ORIENTSEXUAL': 'ORIENTACIÓN', 'ESTADOCIVIL' : 'ESTADO CIVIL'
     ##      }, inplace=True)   
##df.drop(['MESNOTIFICACION','SITIOHABITUALCONSUMO_CASA_AMIGOS','TRIMESTRE', 'SITIOHABITUALCONSUMO_VIA_PUBLICA',
##         'PERTENENCIAETNICA', 'PAISNACIONALIDAD', 'NOMBREUPZ','CASOS'], axis=1, inplace=True)

##st.dataframe(df)
##df.dropna(inplace=True)
##st.dataframe(df, hide_index=True)
##df.to_excel('data/sustancias_psicoactivas_limpio.xlsx', index=False)
##print(df.isnull().sum())



# Verifica datos
st.write("Ejemplo de datos filtrados:")
st.write(df_etapa.head())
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


##df.to_excel('data/sustancias_psicoactivas_limpio.xlsx', index=False)
##st.text(df.info)
##año_medio = df['SEXO'].mean()
## para datos no numericos
## df_location = df['SEXO'].value_counts().reset_index()

##df_ano = df['ANO'].value_counts().reset_index()

##st.divisor "para dividir la interfa visual"

