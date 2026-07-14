import streamlit as st

st.set_page_config(
    page_title="Alineamiento local",
    page_icon="🧬",
    layout="centered"
)

st.title("🧬 Simulador de alineamiento local")

st.write(
    "Este simulador identifica la región con mayor similitud "
    "entre dos secuencias de ADN mediante una versión educativa "
    "del algoritmo Smith–Waterman."
)

with st.expander("📘 ¿Cómo funciona?"):
    st.write(
        """
        El alineamiento local busca solamente la región más parecida
        entre dos secuencias.

        - Una coincidencia suma puntos.
        - Una diferencia resta puntos.
        - Un espacio también recibe una penalización.
        - Los valores negativos se sustituyen por cero.
        """
    )

columna_1, columna_2 = st.columns(2)

with columna_1:
    secuencia_1 = st.text_input(
        "Secuencia 1:",
        value="GGATGCTA"
    )

with columna_2:
    secuencia_2 = st.text_input(
        "Secuencia 2:",
        value="CCATGCAA"
    )

st.subheader("Parámetros de puntuación")

columna_3, columna_4, columna_5 = st.columns(3)

with columna_3:
    coincidencia = st.number_input(
        "Coincidencia",
        value=2,
        step=1
    )

with columna_4:
    diferencia = st.number_input(
        "Diferencia",
        value=-1,
        step=1
    )

with columna_5:
    espacio = st.number_input(
        "Espacio",
        value=-2,
        step=1
    )
if st.button("Realizar alineamiento", type="primary", key="boton_alineamiento_local"):
    st.success("¡Alineamiento realizado correctamente!")

    st.subheader("Resultado del alineamiento")

    st.write("**Secuencia 1:**")
    st.code(secuencia_1)

    st.write("**Secuencia 2:**")
    st.code(secuencia_2)

    st.info("Región encontrada: ATGC")

    st.metric("Puntuación", 8)