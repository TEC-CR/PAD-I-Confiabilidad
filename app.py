import streamlit as st
from streamlit_option_menu import option_menu

# IMPORTAR MÓDULOS
from modules import descriptiva
from modules import distribuciones
from modules import Weibull

# --------------------------------------------------
# CONFIGURACIÓN (SOLO UNA VEZ)
# --------------------------------------------------
st.set_page_config(
    page_title="PAD-I | Plataforma de Análisis de Datos",
    page_icon="assets/logo.png",
    layout="wide"
)

# --------------------------------------------------
# ENCABEZADO
# --------------------------------------------------
col1, col2 = st.columns([1,5])

with col1:
    st.image("assets/logo.png", width=120)

with col2:
    st.title("Plataforma de Análisis de Datos y Confiabilidad (PAD-I)")
    st.caption("Ingeniería | Estadística | Ciencia de Datos")

st.divider()

# --------------------------------------------------
# MENÚ HORIZONTAL
# --------------------------------------------------
selected = option_menu(
    menu_title=None,
    options=[
        "Inicio",
        "Estadistica",
        "Weibull",
        "Distribuciones",
       
    ],
    icons=[
        "house",
        "bar-chart",
        "activity",
        "graph-up",
        "layers",
        "shuffle"
    ],
    orientation="horizontal"
)

# --------------------------------------------------
# NAVEGACIÓN
# --------------------------------------------------
if selected == "Inicio":

    st.header("Bienvenido")
    st.write("""
    Esta plataforma permite:

    - Estadística descriptiva
    - Análisis Weibull
    - Comparación de distribuciones
    - Simulación
    """)

elif selected == "Estadistica":
    descriptiva.run()

elif selected == "Weibull":
    Weibull.run()

elif selected == "Distribuciones":
    distribuciones.run()

