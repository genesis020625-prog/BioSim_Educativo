import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Alineamiento global",
    page_icon="🧬",
    layout="centered"
)


def limpiar_secuencia(secuencia):
    """Elimina espacios y convierte la secuencia a mayúsculas."""
    return "".join(secuencia.upper().split())


def validar_adn(secuencia):
    """Comprueba que solo existan las bases A, T, C y G."""
    return bool(secuencia) and all(
        base in "ATCG" for base in secuencia
    )


def needleman_wunsch(
    secuencia_1,
    secuencia_2,
    coincidencia,
    diferencia,
    espacio
):
    """Alineamiento global educativo Needleman-Wunsch."""

    filas = len(secuencia_1) + 1
    columnas = len(secuencia_2) + 1

    matriz = [
        [0] * columnas
        for _ in range(filas)
    ]

    # Inicializar primera columna
    for i in range(1, filas):
        matriz[i][0] = matriz[i - 1][0] + espacio

    # Inicializar primera fila
    for j in range(1, columnas):
        matriz[0][j] = matriz[0][j - 1] + espacio

    # Llenar la matriz
    for i in range(1, filas):
        for j in range(1, columnas):

            if secuencia_1[i - 1] == secuencia_2[j - 1]:
                diagonal = (
                    matriz[i - 1][j - 1] + coincidencia
                )
            else:
                diagonal = (
                    matriz[i - 1][j - 1] + diferencia
                )

            arriba = matriz[i - 1][j] + espacio
            izquierda = matriz[i][j - 1] + espacio

            matriz[i][j] = max(
                diagonal,
                arriba,
                izquierda
            )

    # Reconstruir el alineamiento
    alineada_1 = []
    alineada_2 = []

    i = len(secuencia_1)
    j = len(secuencia_2)

    while i > 0 or j > 0:

        if i > 0 and j > 0:

            valor = (
                coincidencia
                if secuencia_1[i - 1] == secuencia_2[j - 1]
                else diferencia
            )

            diagonal = matriz[i - 1][j - 1] + valor

            if matriz[i][j] == diagonal:
                alineada_1.append(secuencia_1[i - 1])
                alineada_2.append(secuencia_2[j - 1])

                i -= 1
                j -= 1
                continue

        if (
            i > 0
            and matriz[i][j] == matriz[i - 1][j] + espacio
        ):
            alineada_1.append(secuencia_1[i - 1])
            alineada_2.append("-")
            i -= 1

        else:
            alineada_1.append("-")
            alineada_2.append(secuencia_2[j - 1])
            j -= 1

    alineada_1.reverse()
    alineada_2.reverse()

    return (
        matriz,
        "".join(alineada_1),
        "".join(alineada_2)
    )


st.title("🧬 Simulador de alineamiento global")

st.write(
    "Compara dos secuencias completas de ADN mediante una "
    "versión educativa del algoritmo Needleman–Wunsch."
)

with st.expander("📘 ¿Cómo funciona?"):
    st.write(
        """
        El algoritmo construye una matriz de puntuación y compara las
        secuencias desde el inicio hasta el final.

        - Una coincidencia suma puntos.
        - Una diferencia resta puntos.
        - Un espacio también recibe una penalización.
        """
    )

columna_1, columna_2 = st.columns(2)

with columna_1:
    entrada_1 = st.text_input(
        "Secuencia 1:",
        value="ATGCTA"
    )

with columna_2:
    entrada_2 = st.text_input(
        "Secuencia 2:",
        value="ATGATA"
    )

st.subheader("Parámetros de puntuación")

columna_3, columna_4, columna_5 = st.columns(3)

with columna_3:
    coincidencia = st.number_input(
        "Coincidencia",
        value=1,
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
        value=-1,
        step=1
    )

if st.button("Realizar alineamiento", type="primary"):

    secuencia_1 = limpiar_secuencia(entrada_1)
    secuencia_2 = limpiar_secuencia(entrada_2)

    if not validar_adn(secuencia_1):
        st.error(
            "La secuencia 1 solo puede contener A, T, C y G."
        )

    elif not validar_adn(secuencia_2):
        st.error(
            "La secuencia 2 solo puede contener A, T, C y G."
        )

    else:
        matriz, alineada_1, alineada_2 = needleman_wunsch(
            secuencia_1,
            secuencia_2,
            coincidencia,
            diferencia,
            espacio
        )

        comparacion = []
        total_coincidencias = 0
        total_diferencias = 0
        total_espacios = 0

        for base_1, base_2 in zip(
            alineada_1,
            alineada_2
        ):
            if base_1 == base_2:
                comparacion.append("|")
                total_coincidencias += 1

            elif base_1 == "-" or base_2 == "-":
                comparacion.append(" ")
                total_espacios += 1

            else:
                comparacion.append(".")
                total_diferencias += 1

        linea_comparacion = "".join(comparacion)
        longitud = len(alineada_1)

        identidad = (
            total_coincidencias / longitud * 100
            if longitud > 0
            else 0
        )

        st.success(
            "El alineamiento fue realizado correctamente."
        )

        st.subheader("Resultado del alineamiento")

        st.code(
            f"{alineada_1}\n"
            f"{linea_comparacion}\n"
            f"{alineada_2}"
        )

        st.caption(
            "| = coincidencia, . = diferencia y - = espacio."
        )

        st.subheader("Resultados numéricos")

        resultado_1, resultado_2 = st.columns(2)

        with resultado_1:
            st.metric(
                "Puntuación final",
                matriz[-1][-1]
            )

            st.metric(
                "Coincidencias",
                total_coincidencias
            )

        with resultado_2:
            st.metric(
                "Identidad",
                f"{identidad:.1f}%"
            )

            st.metric(
                "Diferencias",
                total_diferencias
            )

        st.write(
            f"**Espacios introducidos:** {total_espacios}"
        )

        st.subheader("Matriz de puntuación")

        # Los números hacen únicos los encabezados.
        etiquetas_filas = [
            "0:-"
        ] + [
            f"{indice}:{base}"
            for indice, base in enumerate(
                secuencia_1,
                start=1
            )
        ]

        etiquetas_columnas = [
            "0:-"
        ] + [
            f"{indice}:{base}"
            for indice, base in enumerate(
                secuencia_2,
                start=1
            )
        ]

        tabla_matriz = pd.DataFrame(
            matriz,
            index=etiquetas_filas,
            columns=etiquetas_columnas
        )

        st.dataframe(
            tabla_matriz,
            use_container_width=True
        )

        st.info(
            "Los números indican la posición de cada base. "
            "Por eso las columnas permanecen únicas aunque "
            "una letra se repita."
        )

st.divider()
st.subheader("🎯 Autoevaluación")

respuesta = st.radio(
    "¿Qué compara un alineamiento global?",
    [
        "Solo una región pequeña",
        "Las secuencias completas",
        "Solo el inicio",
        "Solo el final"
    ],
    index=None
)

if st.button("Comprobar respuesta"):

    if respuesta is None:
        st.warning("Selecciona una respuesta.")

    elif respuesta == "Las secuencias completas":
        st.success(
            "¡Correcto! El alineamiento global compara "
            "las secuencias desde el inicio hasta el final."
        )

    else:
        st.error(
            "Respuesta incorrecta. Revisa la explicación."
        )

st.caption(
    "BioSim Educativo — Simulación simplificada con fines didácticos."
)
