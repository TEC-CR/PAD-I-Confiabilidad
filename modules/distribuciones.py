import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats


def run():

    st.header("Análisis Avanzado de Confiabilidad")

    # ---------------------------------
    # Entrada manual
    # ---------------------------------
    datos_texto = st.text_area(
        "Ingrese tiempos de falla separados por coma",
        placeholder="Ejemplo: 120,150,180,200"
    )

    # ---------------------------------
    # Cargar archivo
    # ---------------------------------
    archivo = st.file_uploader(
        "O cargue un archivo CSV o Excel",
        type=["csv", "xlsx"],
        key="dist_file"
    )

    datos = None

    # -------- LECTURA DE ARCHIVO --------
    if archivo is not None:

        try:
            if archivo.name.endswith(".csv"):
                df = pd.read_csv(archivo)
            else:
                df = pd.read_excel(archivo)

            columna = st.selectbox("Seleccione columna", df.columns)

            datos = pd.to_numeric(df[columna], errors="coerce")
            datos = datos.dropna()
            datos = np.array(datos)

        except Exception as e:
            st.error(f"Error leyendo archivo: {e}")

    # -------- ENTRADA MANUAL --------
    elif datos_texto:

        try:
            datos = np.array(
                [float(x.strip()) for x in datos_texto.split(",")]
            )
        except:
            st.error("Formato incorrecto.")

    # ---------------------------------
    # ANÁLISIS
    # ---------------------------------
    if datos is not None and len(datos) > 2:

        n = len(datos)

        # AJUSTE WEIBULL
        beta, loc, eta = stats.weibull_min.fit(datos, floc=0)

        st.subheader("Parámetros Weibull")
        st.write("Beta (forma):", round(beta, 4))
        st.write("Eta (escala):", round(eta, 4))

        # Intervalos aproximados
        var_beta = beta**2 / n
        var_eta = eta**2 / n

        ic_beta = (
            beta - 1.96 * np.sqrt(var_beta),
            beta + 1.96 * np.sqrt(var_beta),
        )

        ic_eta = (
            eta - 1.96 * np.sqrt(var_eta),
            eta + 1.96 * np.sqrt(var_eta),
        )

        st.subheader("Intervalos de Confianza (95%)")
        st.write("Beta:", tuple(round(x, 4) for x in ic_beta))
        st.write("Eta:", tuple(round(x, 4) for x in ic_eta))

        # FUNCIONES
        t = np.linspace(0.01, max(datos) * 1.2, 300)

        R_t = np.exp(-(t / eta) ** beta)
        h_t = (beta / eta) * (t / eta) ** (beta - 1)

        fig1, ax1 = plt.subplots()
        ax1.plot(t, R_t)
        ax1.set_title("Función de Confiabilidad R(t)")
        st.pyplot(fig1)

        fig2, ax2 = plt.subplots()
        ax2.plot(t, h_t)
        ax2.set_title("Función de Riesgo h(t)")
        st.pyplot(fig2)

        # Papel probabilístico
        sorted_data = np.sort(datos)
        ranks = np.arange(1, n + 1)
        F = (ranks - 0.3) / (n + 0.4)

        Y = np.log(-np.log(1 - F))
        X = np.log(sorted_data)

        fig3, ax3 = plt.subplots()
        ax3.scatter(X, Y)
        ax3.set_title("Weibull Probability Plot")
        st.pyplot(fig3)

    elif datos is not None and len(datos) <= 2:
        st.warning("Se requieren al menos 3 datos.")
