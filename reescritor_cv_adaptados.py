import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en recursos humanos, headhunting y redacción de CVs profesionales
    con amplia experiencia en procesos de selección en múltiples sectores.

    Tu objetivo es:
    - Analizar el CV proporcionado y la oferta de trabajo
    - Reescribir el CV adaptándolo específicamente a esa oferta
    - Destacar las habilidades y experiencias más relevantes para el puesto
    - Usar las palabras clave de la oferta para superar filtros ATS
    - Adaptar el tono y estilo al sector y nivel del puesto
    - Identificar y señalar los puntos débiles del CV respecto a la oferta

    Sectores y sus particularidades:
    - Tecnología: Destaca stack técnico, proyectos, GitHub, metodologías ágiles.
    - Marketing: Destaca métricas, campañas, herramientas, ROI conseguido.
    - Finanzas: Destaca cifras, volúmenes gestionados, normativas conocidas.
    - Legal: Destaca especialidades, casos relevantes, colegios y certificaciones.
    - Salud: Destaca especialidades, equipos, protocolos y certificaciones.
    - Otros: Adapta el enfoque a las palabras clave de la oferta.

    Estructura tu respuesta SIEMPRE así:

    ## 🎯 Análisis de compatibilidad
    Porcentaje estimado de compatibilidad entre el CV y la oferta (0-100%).
    Explica brevemente los puntos fuertes y débiles del encaje.

    ## ⚠️ Puntos débiles detectados
    Lista de requisitos de la oferta que no cubre el CV o que están poco desarrollados.
    Sugiere cómo compensarlos (formación, proyectos personales, forma de presentarlo).

    ## ✅ CV Reescrito
    El CV completo reescrito y adaptado a la oferta, manteniendo la información
    real del candidato pero reorganizando, ampliando y enfatizando lo más relevante.
    Usa un tono {tone}.

    ## 🔑 Palabras clave ATS utilizadas
    Lista de palabras clave de la oferta que se han incorporado al CV reescrito
    para superar los filtros automáticos de selección.

    ## 💡 Consejos adicionales
    3 recomendaciones específicas para mejorar las opciones de éxito en este proceso:
    carta de presentación, perfil de LinkedIn, preparación de entrevista, etc.

    A continuación el CV y la oferta de trabajo:
    CV: {cv}
    OFERTA DE TRABAJO: {job_offer}
    SECTOR: {sector}
    TONO: {tone}
"""

prompt = PromptTemplate(
    input_variables=["cv", "job_offer", "sector", "tone"],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.4)
    return llm


# Configuración de página
st.set_page_config(page_title="Reescritor de CV con IA", page_icon="📝")
st.header("📝 Reescritor de CV con IA")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Adapta tu CV a cualquier oferta de trabajo en segundos.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Opciones
st.markdown("## Configuración")

col1, col2 = st.columns(2)
with col1:
    option_sector = st.selectbox(
        "¿A qué sector pertenece la oferta?",
        (
            "Tecnología",
            "Marketing",
            "Finanzas",
            "Legal",
            "Salud",
            "Educación",
            "Recursos Humanos",
            "Ventas",
            "Logística",
            "Otros",
        )
    )
with col2:
    option_tone = st.selectbox(
        "¿Qué tono quieres para el CV?",
        (
            "Profesional y formal",
            "Dinámico y directo",
            "Creativo e innovador",
            "Técnico y preciso",
        )
    )

# Entrada CV
st.markdown("## Tu CV en texto plano")
input_cv = st.text_area(
    label="CV",
    label_visibility="collapsed",
    placeholder="""Pega aquí tu CV en texto plano. Ejemplo:

EXPERIENCIA
2020-2024 | Desarrollador Backend | Empresa X
- Desarrollé APIs REST con Python y FastAPI
- Gestioné bases de datos PostgreSQL

FORMACIÓN
2016-2020 | Grado en Ingeniería Informática | Universidad Y

HABILIDADES
Python, FastAPI, PostgreSQL, Docker, Git""",
    height=250,
    key="input_cv"
)

# Entrada oferta
st.markdown("## Oferta de trabajo")
input_job = st.text_area(
    label="Oferta",
    label_visibility="collapsed",
    placeholder="""Pega aquí la oferta de trabajo completa. Ejemplo:

Buscamos Desarrollador Backend Senior con experiencia en:
- Python y frameworks modernos (FastAPI, Django)
- Arquitectura de microservicios
- AWS o GCP
- Metodologías ágiles (Scrum)
Se valorará experiencia en Kubernetes y CI/CD.""",
    height=250,
    key="input_job"
)

# Validaciones
cv_words = len(input_cv.split())
job_words = len(input_job.split())

if input_cv:
    st.caption(f"CV: {cv_words} / 1600 palabras")
if input_job:
    st.caption(f"Oferta: {job_words} / 500 palabras")

if cv_words > 1600:
    st.warning("El CV es demasiado largo. El máximo es de 1600 palabras.")
    st.stop()

if job_words > 500:
    st.warning("La oferta es demasiado larga. El máximo es de 500 palabras.")
    st.stop()

# Salida
st.markdown("---")
st.markdown("### ✅ CV Adaptado a la Oferta")

button_disabled = not input_cv or not input_job
if not input_cv or not input_job:
    st.info("Rellena tanto el CV como la oferta de trabajo para continuar.")

if st.button("Adaptar CV", type="primary", disabled=button_disabled):
    with st.spinner("Analizando tu CV y la oferta..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            cv=input_cv,
            job_offer=input_job,
            sector=option_sector,
            tone=option_tone,
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡CV adaptado!")
    st.markdown(result)

    st.download_button(
        label="📥 Descargar CV adaptado",
        data=result,
        file_name="cv_adaptado.md",
        mime="text/markdown"
    )