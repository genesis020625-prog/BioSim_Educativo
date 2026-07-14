import streamlit as st

st.set_page_config(
    page_title="BioSim Educativo",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 BioSim Educativo")

st.write(
    "Plataforma educativa de bioinformática compuesta por cinco "
    "simuladores interactivos."
)

st.info(
    "Utiliza el menú lateral izquierdo para seleccionar "
    "el simulador que deseas explorar."
)

st.subheader("Simuladores disponibles")

columna_1, columna_2 = st.columns(2)

with columna_1:
    st.markdown(
        """
        ### 🧬 Transcripción y traducción
        Convierte una secuencia de ADN en ARN mensajero, codones
        y aminoácidos.

        ### 🧪 Mutaciones del ADN
        Permite aplicar sustituciones, inserciones y deleciones.
        """
    )

with columna_2:
    st.markdown(
        """
        ### 🌐 Alineamiento global
        Compara dos secuencias completas mediante Needleman–Wunsch.

        ### 🔎 Alineamiento local
        Identifica la región con mayor similitud mediante
        Smith–Waterman.

        ### 🧩 Ensamblaje de secuencias
        Une fragmentos superpuestos para formar un contig.
        """
    )

st.divider()

st.success(
    "Selecciona una página en el menú lateral para comenzar."
)

st.caption(
    "BioSim Educativo — Simuladores de bioinformática "
    "con fines didácticos."
)