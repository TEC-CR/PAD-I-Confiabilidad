import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from scipy.stats import weibull_min, shapiro, norm


def run():

    st.title("2. Análisis con Distribución Weibull")

    st.write("Ingrese datos manualmente o cargue archivo CSV/Excel.")

    # ---------------------------------
    # Entrada manual
    # ---------------------------------
    datos_texto = st.text_area(
        "Ingrese los tiempos a falla separados por coma:",
        placeholder="Ejemplo: 120, 150, 180, 210, 240"
    )

    # ---------------------------------
    # Cargar archivo
    # ---------------------------------
    archivo = st.file_uploader(
        "O cargue archivo CSV o Excel",
        type=["csv", "xlsx"],
        key="weibull_file"
    )

    datos = None

    # Leer archivo
    if archivo is not None:

        try:
            if archivo.name.endswith(".csv"):
                df = pd.read_csv(archivo)
            else:
                df = pd.read_excel(archivo)

            # Selección de columna
            columna = st.selectbox(
                "Seleccione la columna a analizar",
                df.columns
            )

            datos = pd.to_numeric(df[columna], errors="coerce")
            datos = datos.dropna()
            datos = np.array(datos)

        except Exception as e:
            st.error(f"Error leyendo archivo: {e}")

    # Leer entrada manual
    elif datos_texto:

        try:
            datos = np.array([float(x.strip()) for x in datos_texto.split(",")])
        except:
            st.error("Formato incorrecto. Use números separados por coma.")

    # ---------------------------------
    # Análisis
    # ---------------------------------
    if datos is not None and len(datos) > 2:

        st.subheader("Estadística básica")

        media = np.mean(datos)
        desviacion = np.std(datos, ddof=1)

        st.write(f"n = {len(datos)}")
        st.write(f"Media = {media:.4f}")
        st.write(f"Desviación estándar = {desviacion:.4f}")

        # ---------------------------------
        # Ajuste Weibull
        # ---------------------------------

        st.subheader("Ajuste Weibull (MLE)")

        shape, loc, scale = weibull_min.fit(datos, floc=0)

        beta = shape
        eta = scale

        st.write(f"β (shape) = {beta:.4f}")
        st.write(f"η (scale) = {eta:.4f}")

        # ---------------------------------
        # Prueba de normalidad
        # ---------------------------------

        st.subheader("Prueba de Normalidad (Shapiro-Wilk)")

        stat, p_value = shapiro(datos)

        st.write(f"Estadístico W = {stat:.4f}")
        st.write(f"p-value = {p_value:.4f}")

        if p_value > 0.05:
            st.success("Los datos pueden considerarse normales")
        else:
            st.warning("Los datos NO siguen distribución normal")

        # ---------------------------------
        # Histograma + Ajustes
        # ---------------------------------

        st.subheader("Histograma y ajuste")

        x = np.linspace(min(datos), max(datos), 300)

        pdf_weibull = weibull_min.pdf(x, beta, loc=0, scale=eta)
        pdf_normal = norm.pdf(x, media, desviacion)

        fig, ax = plt.subplots()

        ax.hist(datos, bins="auto", density=True, alpha=0.6)
        ax.plot(x, pdf_weibull, linewidth=2, label="Weibull")
        ax.plot(x, pdf_normal, linewidth=2, linestyle="--", label="Normal")

        ax.set_xlabel("Tiempo")
        ax.set_ylabel("Densidad")
        ax.set_title("Comparación Weibull vs Normal")
        ax.legend()

        st.pyplot(fig)

        # ---------------------------------
        # Función de Confiabilidad
        # ---------------------------------

        st.subheader("Función de Confiabilidad Weibull")

        t = st.slider(
            "Seleccione tiempo t",
            float(min(datos)),
            float(max(datos)),
            float(media)
        )

        R_t = np.exp(-(t / eta) ** beta)

        st.write(f"R(t={t:.2f}) = {R_t:.4f}")

    elif datos is not None and len(datos) <= 2:
        st.warning("Se requieren al menos 3 datos para el análisis.")
