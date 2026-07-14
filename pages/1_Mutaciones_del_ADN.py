import streamlit as st

st.title("🧬 Simulador de mutaciones del ADN")

st.write(
    "Este simulador permite observar cómo una sustitución, "
    "inserción o deleción modifica una secuencia de ADN."
)

adn_original = st.text_input(
    "Ingrese la secuencia original de ADN:",
    value="ATGGCTTTTTAA"
)

tipo_mutacion = st.selectbox(
    "Seleccione el tipo de mutación:",
    ["Sustitución", "Inserción", "Deleción"]
)

posicion = st.number_input(
    "Seleccione la posición de la mutación:",
    min_value=1,
    value=4,
    step=1
)

if tipo_mutacion != "Deleción":
    base_nueva = st.selectbox(
        "Seleccione la nueva base:",
        ["A", "T", "C", "G"]
    )

if st.button("Aplicar mutación"):

    adn = adn_original.upper().replace(" ", "")

    if not adn:
        st.error("Debes introducir una secuencia de ADN.")

    elif any(base not in "ATCG" for base in adn):
        st.error("La secuencia solo puede contener A, T, C y G.")

    else:
        indice = int(posicion) - 1

        if tipo_mutacion == "Inserción":

            if indice > len(adn):
                st.error("La posición supera la longitud de la secuencia.")

            else:
                adn_mutado = (
                    adn[:indice]
                    + base_nueva
                    + adn[indice:]
                )

        else:

            if indice >= len(adn):
                st.error("La posición supera la longitud de la secuencia.")
                st.stop()

            if tipo_mutacion == "Sustitución":
                adn_mutado = (
                    adn[:indice]
                    + base_nueva
                    + adn[indice + 1:]
                )

            else:
                adn_mutado = (
                    adn[:indice]
                    + adn[indice + 1:]
                )

        st.success("La mutación fue aplicada correctamente.")

        st.subheader("Secuencia original")
        st.code(adn)

        st.subheader("Secuencia mutada")
        st.code(adn_mutado)

        st.subheader("Comparación")

        st.write(f"**Tipo de mutación:** {tipo_mutacion}")
        st.write(f"**Posición afectada:** {posicion}")

        if tipo_mutacion == "Sustitución":
            st.info(
                "En una sustitución, una base nitrogenada "
                "es reemplazada por otra."
            )

        elif tipo_mutacion == "Inserción":
            st.info(
                "En una inserción, se añade una nueva base "
                "a la secuencia."
            )

        else:
            st.info(
                "En una deleción, una base es eliminada "
                "de la secuencia."
            )