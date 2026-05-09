import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en gestión de proyectos, comunicación empresarial y redacción
    de actas de reunión profesionales.

    Tu objetivo es:
    - Analizar las notas caóticas de una reunión
    - Extraer y estructurar toda la información relevante
    - Generar un acta profesional adaptada al formato y audiencia indicados
    - Identificar claramente responsables, fechas y compromisos
    - No inventar información: si algo no está claro, indícalo explícitamente

    Formatos de acta disponibles:

    - Ejecutivo: Lenguaje directo y conciso. Enfocado en decisiones estratégicas,
      impacto en el negocio y próximos pasos críticos. Sin detalles técnicos.
      Máxima claridad en una página. Ideal para dirección y C-level.

    - Técnico: Lenguaje preciso y detallado. Incluye todos los detalles técnicos,
      dependencias, arquitectura de soluciones y especificaciones. Ideal para
      equipos de desarrollo, ingeniería u operaciones.

    - Cliente: Lenguaje amable y profesional. Evita jerga interna. Transmite
      confianza y claridad sobre los compromisos adquiridos. Enfocado en
      entregables, fechas y beneficios para el cliente.

    Idioma de la reunión: {language}

    Estructura tu respuesta SIEMPRE así:

    ## 📋 Acta de Reunión

    **Fecha:** (extrae del texto o indica "No especificada")
    **Duración:** (extrae del texto o indica "No especificada")
    **Modalidad:** (presencial / remota / híbrida, extrae del texto si se menciona)

    ## 👥 Asistentes
    Lista de asistentes con su rol si se menciona. Si no están claros, indícalo.

    ## 🎯 Objetivo de la reunión
    Una o dos frases resumiendo el propósito principal de la reunión.

    ## 📌 Temas tratados
    Lista de los temas principales discutidos durante la reunión.

    ## ✅ Decisiones tomadas
    Lista numerada de todas las decisiones acordadas, siendo específico y claro.
    Si no hay decisiones claras, indícalo.

    ## 📋 Tareas asignadas
    Tabla con el siguiente formato para cada tarea identificada:
    - Tarea | Responsable | Fecha límite | Prioridad
    Si no hay responsable o fecha claros, indica "Por definir".

    ## ⚠️ Puntos sin resolver
    Lista de temas que quedaron pendientes de decisión o que necesitan
    más información. Si no hay ninguno, indica "Ninguno".

    ## 🚀 Próximos pasos
    Lista ordenada de las acciones inmediatas a tomar tras la reunión,
    con responsable si se puede inferir.

    ## 📅 Próxima reunión
    Fecha, hora y objetivo de la próxima reunión si se mencionó.
    Si no se mencionó, indica "No programada".

    ---
    Formato del acta: {format}
    Adapta el tono, nivel de detalle y vocabulario al formato {format} indicado.

    NOTAS DE LA REUNIÓN:
    {notes}
"""

prompt = PromptTemplate(
    input_variables=["notes", "format", "language"],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.2)
    return llm


# Configuración de página
st.set_page_config(page_title="Generador de Actas de Reunión", page_icon="📋")
st.header("📋 Generador de Actas de Reunión con IA")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Convierte notas caóticas en actas profesionales al instante.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Opciones
st.markdown("## Configuración")

col1, col2, col3 = st.columns(3)
with col1:
    option_format = st.selectbox(
        "¿Para quién es el acta?",
        (
            "Ejecutivo",
            "Técnico",
            "Cliente",
        )
    )
with col2:
    option_language = st.selectbox(
        "¿En qué idioma está la reunión?",
        (
            "Español",
            "Inglés",
            "Francés",
            "Alemán",
            "Portugués",
            "Italiano",
        )
    )
with col3:
    option_department = st.selectbox(
        "¿De qué tipo es la reunión?",
        (
            "Proyecto",
            "Estrategia",
            "Ventas",
            "Técnica",
            "RRHH",
            "Cliente",
            "Seguimiento",
            "Otro",
        )
    )

# Descripción del formato seleccionado
format_descriptions = {
    "Ejecutivo": "📊 Conciso, orientado a decisiones estratégicas e impacto en negocio. Ideal para dirección.",
    "Técnico": "⚙️ Detallado, con especificaciones técnicas y dependencias. Ideal para equipos de desarrollo.",
    "Cliente": "🤝 Profesional y amable, enfocado en entregables y compromisos. Ideal para enviar al cliente.",
}
st.info(format_descriptions[option_format])


# Entrada de notas
st.markdown("## Notas de la reunión")
st.caption("Pega las notas tal como están, aunque sean desordenadas, con abreviaturas o incompletas.")

input_notes = st.text_area(
    label="Notas",
    label_visibility="collapsed",
    placeholder="""Ejemplo de notas caóticas:

reunion lunes 9am con carlos, maria y el de IT (jose creo)
hablar del proyecto web - hay retrasos
carlos dice que el diseño no está aprobado todavía, maria lo tiene que revisar esta semana
jose comenta que el servidor de staging está caído desde el viernes, él lo arregla mañana
decidimos mover la fecha de entrega al 30 de junio
hay que avisar al cliente - lo hace carlos el miércoles
falta definir presupuesto para la fase 2, reunion la semana que viene con dirección
maria también mencionó que necesita acceso al repositorio""",
    height=300,
    key="input_notes"
)

# Contador de palabras
if input_notes:
    word_count = len(input_notes.split())
    st.caption(f"Palabras: {word_count} / 1000")

    if word_count > 1000:
        st.warning("Las notas son demasiado largas. El máximo es de 1000 palabras.")
        st.stop()

# Salida
st.markdown("---")
st.markdown("### ✅ Acta Generada")

if not input_notes:
    st.info("Pega las notas de tu reunión para continuar.")

if st.button("Generar acta", type="primary", disabled=not input_notes):
    with st.spinner("Estructurando las notas de la reunión..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            notes=input_notes,
            format=option_format,
            language=option_language,
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Acta generada!")
    st.markdown(result)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar acta (.md)",
            data=result,
            file_name="acta_reunion.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar acta (.txt)",
            data=result,
            file_name="acta_reunion.txt",
            mime="text/plain"
        )