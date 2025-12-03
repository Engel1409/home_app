
import streamlit as st

st.set_page_config(page_title="Mis Aplicaciones", layout="wide")

st.title("🚀 Centro de Aplicaciones")
st.write("Bienvenido, selecciona la aplicación que deseas abrir:")

# Lista de apps con sus URLs (actualiza con tus enlaces reales)
apps = {
    "Validación Marsh": "https://engel1409-extrae-datos-pdf-app-jtdzw5.streamlit.app",
    "Validación Adventista": "https://calculoaventistagit-wpkvshv6uk3uz3xqhuqt4z.streamlit.app",
    "Firma PDF ": "https://firmador-pdf-9i4vmynbj9gf2ycfjh6hto.streamlit.app/",
    "Filtro Polizas TXT ": "https://filtratxtpolizas-2ujrfglm7h2yiyhu8qxfdt.streamlit.app/"
}

# Mostrar botones en columnas
cols = st.columns(len(apps))
for i, (nombre, url) in enumerate(apps.items()):
    with cols[i]:
        st.markdown(f"### {nombre}")
        st.markdown(f"[Abrir aplicación]({url})", unsafe_allow_html=True)
