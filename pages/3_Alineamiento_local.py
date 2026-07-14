import streamlit as st

st.set_page_config(
    page_title="Alineamiento local",
    page_icon="🧬",
    layout="centered"
)

st.title("🧬 Simulador de alineamiento local")

st.write(
    "Este simulador identifica la región con mayor similitud "
    "entre dos secuencias de ADN utilizando una versión educativa "
    "del algoritmo Smith–Waterman."
)

with st.expander("📘 ¿Cómo funciona?"):
    st.write(
        """
        El alineamiento local busca únicamente la región más parecida
        entre dos secuencias.

        • Una coincidencia suma puntos.
        • Una diferencia resta puntos.
        • Un espacio recibe una penalización.
        • Los valores negativos se sustituyen por cero.
        """
    )

col1, col2 = st.columns(2)

with col1:
    secuencia1 = st.text_input(
        "Secuencia 1",
        value="GGATGCTA"
    )

with col2:
    secuencia2 = st.text_input(
        "Secuencia 2",
        value="CCATGCAA"
    )

st.subheader("Parámetros")

c1, c2, c3 = st.columns(3)

with c1:
    match = st.number_input(
        "Coincidencia",
        value=2
    )

with c2:
    mismatch = st.number_input(
        "Diferencia",
        value=-1
    )

with c3:
    gap = st.number_input(
        "Espacio",
        value=-2
    )

if st.button(
    "Realizar alineamiento",
    type="primary"
):
    st.success("✅ El botón funciona correctamente.")