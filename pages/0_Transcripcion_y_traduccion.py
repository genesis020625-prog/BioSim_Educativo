import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="BioSim Educativo",
    page_icon="🧬",
    layout="centered"
)

# Código genético: cada codón de ARN corresponde a un aminoácido
CODIGO_GENETICO = {
    "UUU": "Fenilalanina", "UUC": "Fenilalanina",
    "UUA": "Leucina", "UUG": "Leucina",
    "UCU": "Serina", "UCC": "Serina",
    "UCA": "Serina", "UCG": "Serina",
    "UAU": "Tirosina", "UAC": "Tirosina",
    "UAA": "STOP", "UAG": "STOP",
    "UGU": "Cisteína", "UGC": "Cisteína",
    "UGA": "STOP", "UGG": "Triptófano",

    "CUU": "Leucina", "CUC": "Leucina",
    "CUA": "Leucina", "CUG": "Leucina",
    "CCU": "Prolina", "CCC": "Prolina",
    "CCA": "Prolina", "CCG": "Prolina",
    "CAU": "Histidina", "CAC": "Histidina",
    "CAA": "Glutamina", "CAG": "Glutamina",
    "CGU": "Arginina", "CGC": "Arginina",
    "CGA": "Arginina", "CGG": "Arginina",

    "AUU": "Isoleucina", "AUC": "Isoleucina",
    "AUA": "Isoleucina", "AUG": "Metionina (inicio)",
    "ACU": "Treonina", "ACC": "Treonina",
    "ACA": "Treonina", "ACG": "Treonina",
    "AAU": "Asparagina", "AAC": "Asparagina",
    "AAA": "Lisina", "AAG": "Lisina",
    "AGU": "Serina", "AGC": "Serina",
    "AGA": "Arginina", "AGG": "Arginina",

    "GUU": "Valina", "GUC": "Valina",
    "GUA": "Valina", "GUG": "Valina",
    "GCU": "Alanina", "GCC": "Alanina",
    "GCA": "Alanina", "GCG": "Alanina",
    "GAU": "Ácido aspártico", "GAC": "Ácido aspártico",
    "GAA": "Ácido glutámico", "GAG": "Ácido glutámico",
    "GGU": "Glicina", "GGC": "Glicina",
    "GGA": "Glicina", "GGG": "Glicina"
}


def limpiar_secuencia(secuencia):
    """Elimina espacios y convierte la secuencia en mayúsculas."""
    return "".join(secuencia.upper().split())


def validar_adn(adn):
    """Comprueba que la secuencia contenga solamente A, T, C y G."""
    return len(adn) > 0 and all(base in "ATCG" for base in adn)


def transcribir(adn):
    """Convierte ADN codificante en ARN mensajero."""
    return adn.replace("T", "U")


def dividir_en_codones(arn):
    """Divide el ARN en grupos completos de tres nucleótidos."""
    codones = []

    for posicion in range(0, len(arn), 3):
        codon = arn[posicion:posicion + 3]

        if len(codon) == 3:
            codones.append(codon)

    return codones


def traducir(codones):
    """Traduce los codones hasta encontrar un codón STOP."""
    resultados = []

    for codon in codones:
        aminoacido = CODIGO_GENETICO.get(codon, "Desconocido")
        resultados.append((codon, aminoacido))

        if aminoacido == "STOP":
            break

    return resultados


# Título e introducción
st.title("🧬 BioSim Educativo")
st.header("Simulador de transcripción y traducción")

st.write(
    "Introduce una secuencia de ADN para observar cómo se convierte "
    "en ARN mensajero, codones y aminoácidos."
)

# Ayuda guiada
with st.expander("📘 ¿Cómo utilizar el simulador?"):
    st.write(
        """
        1. Introduce una secuencia formada únicamente por A, T, C y G.
        2. Pulsa el botón **Procesar secuencia**.
        3. Observa la transcripción de ADN a ARN.
        4. Revisa los codones y sus aminoácidos correspondientes.
        """
    )

# Entrada del usuario
entrada = st.text_area(
    "Ingrese una secuencia de ADN:",
    value="ATGGCTTTTTAA",
    placeholder="Ejemplo: ATGGCTTTTTAA",
    height=100
)

# Botón principal
if st.button("Procesar secuencia", type="primary"):

    adn = limpiar_secuencia(entrada)

    if not adn:
        st.error("Debes introducir una secuencia de ADN.")

    elif not validar_adn(adn):
        st.error(
            "La secuencia contiene caracteres incorrectos. "
            "Utiliza solamente A, T, C y G."
        )

    elif len(adn) < 3:
        st.error("La secuencia debe contener al menos tres nucleótidos.")

    else:
        arn = transcribir(adn)
        codones = dividir_en_codones(arn)
        traduccion = traducir(codones)

        codones_traducidos = [resultado[0] for resultado in traduccion]
        aminoacidos = [resultado[1] for resultado in traduccion]

        st.success("La secuencia fue procesada correctamente.")

        st.subheader("Paso 1. Secuencia de ADN")
        st.code(adn)

        st.subheader("Paso 2. ARN mensajero")
        st.code(arn)

        st.info(
            "Durante la transcripción, la timina (T) del ADN "
            "es sustituida por uracilo (U) en el ARN."
        )

        st.subheader("Paso 3. Codones")
        st.write(" | ".join(codones_traducidos))

        st.info(
            "Un codón es un grupo de tres nucleótidos del ARN mensajero."
        )

        st.subheader("Paso 4. Traducción a aminoácidos")

        for numero, (codon, aminoacido) in enumerate(
            traduccion,
            start=1
        ):
            st.write(
                f"**Codón {numero}:** `{codon}` → {aminoacido}"
            )

        st.subheader("Proteína resultante")
        st.success(" → ".join(aminoacidos))

        if arn.startswith("AUG"):
            st.info(
                "La secuencia comienza con AUG, codón de inicio "
                "que codifica para metionina."
            )
        else:
            st.warning(
                "La secuencia no comienza con AUG. En este simulador "
                "la lectura se realizó desde la primera base."
            )

        if "STOP" in aminoacidos:
            st.info(
                "Se encontró un codón de parada. "
                "La traducción terminó en ese punto."
            )
        else:
            st.warning(
                "No se encontró un codón de parada "
                "(UAA, UAG o UGA)."
            )

        if len(adn) % 3 != 0:
            sobrantes = len(adn) % 3

            st.warning(
                f"Quedaron {sobrantes} nucleótido(s) sin traducir "
                "porque no completan un codón."
            )

# Autoevaluación
st.divider()
st.subheader("🎯 Autoevaluación")

respuesta = st.radio(
    "¿Cuántos nucleótidos forman un codón?",
    ["Uno", "Dos", "Tres", "Cuatro"],
    index=None
)

if st.button("Comprobar respuesta"):
    if respuesta is None:
        st.warning("Selecciona una respuesta.")

    elif respuesta == "Tres":
        st.success(
            "¡Correcto! Un codón está formado por tres nucleótidos."
        )

    else:
        st.error(
            "Respuesta incorrecta. Revisa el paso de formación de codones."
        )

st.caption(
    "BioSim Educativo — Simulación simplificada con fines didácticos."
)


