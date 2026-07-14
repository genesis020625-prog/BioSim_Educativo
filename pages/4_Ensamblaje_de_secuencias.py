import streamlit as st

st.set_page_config(
    page_title="Ensamblaje de secuencias",
    page_icon="🧩",
    layout="centered"
)


def limpiar_secuencia(secuencia):
    """Elimina espacios y convierte la secuencia a mayúsculas."""
    return "".join(secuencia.upper().split())


def validar_adn(secuencia):
    """Comprueba que la secuencia solo contenga A, T, C y G."""
    return bool(secuencia) and all(
        base in "ATCG" for base in secuencia
    )


def calcular_superposicion(secuencia_1, secuencia_2):
    """
    Busca la mayor superposición entre el final de la primera
    secuencia y el inicio de la segunda.
    """

    longitud_maxima = min(
        len(secuencia_1),
        len(secuencia_2)
    )

    for longitud in range(
        longitud_maxima,
        0,
        -1
    ):
        final_primera = secuencia_1[-longitud:]
        inicio_segunda = secuencia_2[:longitud]

        if final_primera == inicio_segunda:
            return longitud

    return 0


def unir_secuencias(secuencia_1, secuencia_2):
    """
    Une dos secuencias utilizando la mayor región
    de superposición encontrada.
    """

    superposicion_directa = calcular_superposicion(
        secuencia_1,
        secuencia_2
    )

    superposicion_inversa = calcular_superposicion(
        secuencia_2,
        secuencia_1
    )

    if superposicion_directa >= superposicion_inversa:
        secuencia_unida = (
            secuencia_1
            + secuencia_2[superposicion_directa:]
        )

        return (
            secuencia_unida,
            superposicion_directa,
            secuencia_1,
            secuencia_2
        )

    secuencia_unida = (
        secuencia_2
        + secuencia_1[superposicion_inversa:]
    )

    return (
        secuencia_unida,
        superposicion_inversa,
        secuencia_2,
        secuencia_1
    )


def ensamblar_fragmentos(fragmentos):
    """
    Une progresivamente los fragmentos que presentan
    la mayor superposición.
    """

    fragmentos_restantes = fragmentos.copy()
    pasos = []

    while len(fragmentos_restantes) > 1:

        mejor_superposicion = -1
        mejor_resultado = None
        mejor_indice_1 = 0
        mejor_indice_2 = 1

        for i in range(len(fragmentos_restantes)):
            for j in range(i + 1, len(fragmentos_restantes)):

                resultado = unir_secuencias(
                    fragmentos_restantes[i],
                    fragmentos_restantes[j]
                )

                secuencia_unida = resultado[0]
                superposicion = resultado[1]

                if superposicion > mejor_superposicion:
                    mejor_superposicion = superposicion
                    mejor_resultado = resultado
                    mejor_indice_1 = i
                    mejor_indice_2 = j

        secuencia_unida = mejor_resultado[0]
        primera_ordenada = mejor_resultado[2]
        segunda_ordenada = mejor_resultado[3]

        pasos.append(
            {
                "fragmento_1": primera_ordenada,
                "fragmento_2": segunda_ordenada,
                "superposicion": mejor_superposicion,
                "resultado": secuencia_unida
            }
        )

        nuevos_fragmentos = []

        for indice, fragmento in enumerate(
            fragmentos_restantes
        ):
            if indice not in (
                mejor_indice_1,
                mejor_indice_2
            ):
                nuevos_fragmentos.append(fragmento)

        nuevos_fragmentos.append(secuencia_unida)
        fragmentos_restantes = nuevos_fragmentos

    return fragmentos_restantes[0], pasos


st.title("🧩 Simulador de ensamblaje de secuencias")

st.write(
    "Este simulador reconstruye una secuencia de ADN más larga "
    "a partir de pequeños fragmentos, buscando las regiones "
    "en las que se superponen."
)

with st.expander("📘 ¿Cómo funciona?"):
    st.write(
        """
        Durante la secuenciación, el ADN puede obtenerse en pequeños
        fragmentos llamados **reads**.

        El ensamblaje busca regiones iguales entre el final de un
        fragmento y el inicio de otro.

        Al unir los fragmentos superpuestos se forma una secuencia
        más larga denominada **contig**.
        """
    )

st.subheader("Fragmentos de ADN")

columna_1, columna_2 = st.columns(2)

with columna_1:
    fragmento_1 = st.text_input(
        "Fragmento 1:",
        value="ATGCA"
    )

    fragmento_3 = st.text_input(
        "Fragmento 3:",
        value="ATTGA"
    )

with columna_2:
    fragmento_2 = st.text_input(
        "Fragmento 2:",
        value="GCATT"
    )

    fragmento_4 = st.text_input(
        "Fragmento 4:",
        value="TGACC"
    )

if st.button(
    "Ensamblar secuencias",
    type="primary",
    key="boton_ensamblaje"
):

    fragmentos = [
        limpiar_secuencia(fragmento_1),
        limpiar_secuencia(fragmento_2),
        limpiar_secuencia(fragmento_3),
        limpiar_secuencia(fragmento_4)
    ]

    fragmentos_validos = True

    for numero, fragmento in enumerate(
        fragmentos,
        start=1
    ):
        if not validar_adn(fragmento):
            st.error(
                f"El fragmento {numero} debe contener "
                "únicamente A, T, C y G."
            )

            fragmentos_validos = False

    if fragmentos_validos:

        contig, pasos = ensamblar_fragmentos(
            fragmentos
        )

        st.success(
            "¡Los fragmentos fueron ensamblados correctamente!"
        )

        st.subheader("Fragmentos originales")

        for numero, fragmento in enumerate(
            fragmentos,
            start=1
        ):
            st.write(
                f"**Fragmento {numero}:**"
            )

            st.code(fragmento)

        st.subheader("Proceso de ensamblaje")

        for numero, paso in enumerate(
            pasos,
            start=1
        ):
            st.write(
                f"### Unión {numero}"
            )

            st.write(
                f"**Primer fragmento:** "
                f"`{paso['fragmento_1']}`"
            )

            st.write(
                f"**Segundo fragmento:** "
                f"`{paso['fragmento_2']}`"
            )

            st.write(
                f"**Bases superpuestas:** "
                f"{paso['superposicion']}"
            )

            if paso["superposicion"] == 0:
                st.warning(
                    "Estos fragmentos no presentan una "
                    "superposición directa. Se unieron "
                    "de manera consecutiva."
                )

            st.write(
                "**Secuencia obtenida:**"
            )

            st.code(
                paso["resultado"]
            )

        st.subheader("Contig final")

        st.success(contig)

        resultado_1, resultado_2 = st.columns(2)

        with resultado_1:
            st.metric(
                "Fragmentos utilizados",
                len(fragmentos)
            )

        with resultado_2:
            st.metric(
                "Longitud del contig",
                len(contig)
            )

        st.info(
            "Un contig es una secuencia continua formada "
            "al unir varios fragmentos de ADN que presentan "
            "regiones superpuestas."
        )

st.divider()

st.subheader("🎯 Autoevaluación")

respuesta = st.radio(
    "¿Qué es un contig?",
    [
        "Una proteína",
        "Una secuencia formada al unir fragmentos",
        "Una base nitrogenada",
        "Un cromosoma completo"
    ],
    index=None
)

if st.button(
    "Comprobar respuesta",
    key="comprobar_ensamblaje"
):

    if respuesta is None:
        st.warning(
            "Selecciona una respuesta."
        )

    elif respuesta == (
        "Una secuencia formada al unir fragmentos"
    ):
        st.success(
            "¡Correcto! Un contig se forma al unir "
            "fragmentos que presentan regiones superpuestas."
        )

    else:
        st.error(
            "Respuesta incorrecta. Revisa la explicación inicial."
        )

st.caption(
    "BioSim Educativo — Simulación simplificada "
    "con fines didácticos."
)