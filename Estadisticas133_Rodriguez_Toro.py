import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

st.title("Visualización de Datos de Cuadro Estadistico de LLamadas 133 año 2012 con Streamlit")


API_URL = "https://datos.gob.cl/dataset/12450"

@st.cache_data # Caching 
def load_data():
    """Obtiene datos de la API y los carga en un DataFrame de Pandas."""
    try:
        response = requests.get(API_URL) # Realiza la petición HTTP
        response.raise_for_status() # Lanza una excepción si la respuesta es un error HTTP
        data = response.json() # Convierte la respuesta a formato JSON
        records = data['result']['records']
        df = pd.DataFrame(records) # Crea un DataFrame con los registros
        return df
    except requests.exceptions.RequestException as e:
        st.error(f"Error al conectar con la API: {e}")
        return pd.DataFrame()

# Botón para cargar los datos
if st.button('Cargar Datos de Comunas'):
    df = load_data()

    if not df.empty:
        st.success(f"Datos cargados exitosamente. Total de registros: {len(df)}")
        
        # Muestra el DataFrame en la aplicación
        st.subheader("Vista previa de los datos")
        st.dataframe(df.head())

        # Visualización simple con Matplotlib y Streamlit
        st.subheader("Gráfico de muestra: Distribución por provincia")
        
        # Asegúrate de que la columna 'provincia' exista en tu resource_id, si no, adáptalo.
        # df['provincia'].value_counts()
        
        fig, ax = plt.subplots()
        # Ejemplo: Usar una columna que probablemente exista como 'region_id' para el ejemplo
        if 'region_id' in df.columns:
             df['region_id'].value_counts().plot(kind='bar', ax=ax)
             ax.set_title("Conteo de registros por ID de Región")
             ax.set_xlabel("ID Región")
             ax.set_ylabel("Frecuencia")
             st.pyplot(fig) # Muestra el gráfico en Streamlit
        else:
            st.info("No se pudo generar el gráfico. Adapta el código a tus columnas de datos.")

    else:
        st.warning("No se pudieron cargar los datos o el DataFrame está vacío.")

