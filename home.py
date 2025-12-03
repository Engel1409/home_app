
import streamlit as st

st.set_page_config(page_title="Mis Aplicaciones", layout="wide")

st.title("🚀 Centro de Aplicaciones")
st.write("Bienvenido, selecciona la aplicación que deseas abrir:")

# Lista de apps con sus URLs (actualiza con tus enlaces reales)
apps = {
    "Validación de Documentos": "https://tu-app-validacion.streamlit.app",
    "Análisis de Datos": "https://tu-app-analisis.streamlit.app",
    "Dashboard Financiero": "https://tu-app-finanzas.streamlit.app"
}

# Mostrar botones en columnas
cols = st.columns(len(apps))
for i, (nombre, url) in enumerate(apps.items()):
    with cols[i]:
        st.markdown(f"### {nombre}")
        st.markdown(f"[Abrir aplicación]({url})", unsafe_allow_html=True)
