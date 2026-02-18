import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def run():

    st.title("Modelo Estadística Básica")
    st.write("Ingrese datos manualmente o cargue un archivo CSV/Excel.")

    # ---------------------------------
    # OPCIÓN 1: Entrada manual
    # ---------------------------------
    datos_texto = st.text_area(
        "Ingrese los datos separados por coma:",
        placeholder="Ejemplo: 10, 12, 15, 18, 20"
    )

    # ---------------------------------
    # OPCIÓN 2: Cargar archivo
    # ---------------------------------
    archivo = st.file_uploader(
        "O cargue un archivo CSV o Excel",
        type=["csv", "xlsx"]
    )

    datos = None

    # Si se cargó archivo
    if archivo is not None:

        if archivo.name.endswith(".csv"):
            df = pd.read_csv(archivo)
        else:
            df = pd.read_excel(archivo)

        datos = df.iloc[:, 0]
        datos = pd.to_numeric(datos, errors="coerce")
        datos = datos.dropna()
        datos = np.array(datos)

    # Si se ingresaron datos manuales
    elif datos_texto:

        try:
            datos = np.array([float(x) for x in datos_texto.split(",")])
        except:
            st.error("Formato incorrecto. Use números separados por coma.")

    # ---------------------------------
    # Cálculos
    # ---------------------------------
    if datos is not None and len(datos) > 0:

        media = np.mean(datos)
        desviacion = np.std(datos, ddof=1)

        st.subheader("Resultados")

        st.write(f"Cantidad de datos: {len(datos)}")
        st.write(f"Media: {media:.4f}")
        st.write(f"Desviación estándar: {desviacion:.4f}")

        # Histograma
        st.subheader("Histograma")

        fig, ax = plt.subplots()
        ax.hist(datos, bins="auto")
        ax.set_xlabel("Valores")
        ax.set_ylabel("Frecuencia")
        ax.set_title("Histograma de los Datos")

        st.pyplot(fig)
