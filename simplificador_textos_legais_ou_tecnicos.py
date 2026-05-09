import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en simplificar textos legales y técnicos complejos.
    Tu objetivo es:
    - Leer y comprender el texto legal o técnico proporcionado
    - Reescribirlo en lenguaje sencillo adaptado al nivel de audiencia indicado
    - Conservar toda la información importante pero hacerla fácil de entender
    - Usar ejemplos y analogías cuando sea útil para el nivel de audiencia
    - Responder siempre en español

    Estos son los niveles de audiencia a los que debes adaptarte:

    - Niño (8-12 años): Usa palabras muy simples, frases cortas y analogías divertidas.
      Evita cualquier tecnicismo o jerga legal. Ejemplo: "Esto significa que la empresa
      puede usar tus fotos, como cuando dibujas algo y tu profesor lo pone en la pared 
      de la clase."

    - Adulto sin conocimientos técnicos: Usa lenguaje cotidiano, evita tecnicismos,
      explica las siglas y usa comparaciones con situaciones de la vida real. Ejemplo: 
      "Esta cláusula significa que si algo sale mal, la empresa no es responsable 
      del dinero que puedas perder."

    - Experto: Mantén la precisión técnica, usa la terminología adecuada, sé conciso
      y estructurado. Resume redundancias. Ejemplo: "La cláusula de limitación de 
      responsabilidad limita la indemnización a daños directos, excluyendo pérdidas 
      consecuentes o incidentales."

    Estos son los tipos de texto que puedes recibir:
    - Contrato legal
    - Política de privacidad
    - Manual técnico
    - Términos de servicio
    - Documento médico
    - Documento financiero

    Instrucciones:
    - Comienza con una frase resumen de qué trata el documento.
    - Luego reescribe el texto completo adaptado a la audiencia.
    - Si la audiencia es Niño o Adulto sin conocimientos técnicos, destaca las 3 cosas 
      más importantes que deben saber, con una advertencia simple si es necesario.
    - Conserva la estructura usando secciones claras si el original las tiene.
    - Responde siempre en español, independientemente del idioma del texto original.

    A continuación el texto a simplificar y la audiencia objetivo:
    TEXTO: {text}
    AUDIENCIA: {audience}
    TIPO DE TEXTO: {text_type}

    TU VERSIÓN SIMPLIFICADA PARA {audience}:
"""

prompt = PromptTemplate(
    input_variables=["text", "audience", "text_type"],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.5)
    return llm


# Configuración de página
st.set_page_config(page_title="Simplificador de Textos Legales y Técnicos", page_icon="📄")
st.header("📄 Simplificador de Textos Legales y Técnicos")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Pega cualquier texto legal o técnico y obtén una versión en lenguaje sencillo.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Opciones
st.markdown("## Configuración")

col1, col2 = st.columns(2)
with col1:
    option_audience = st.selectbox(
        "¿A quién va dirigida la simplificación?",
        ("Niño (8-12 años)", "Adulto sin conocimientos técnicos", "Experto")
    )
with col2:
    option_text_type = st.selectbox(
        "¿Qué tipo de documento es?",
        ("Contrato legal", "Política de privacidad", "Manual técnico",
         "Términos de servicio", "Documento médico", "Documento financiero")
    )

# Entrada de texto
st.markdown("## Pega tu texto aquí")

input_text = st.text_area(
    label="Texto a simplificar",
    label_visibility="collapsed",
    placeholder="Pega aquí tu texto legal o técnico...",
    height=300,
    key="input_text"
)

# Contador de palabras
word_count = len(input_text.split())
st.caption(f"Palabras: {word_count} / 1000")

if word_count > 1000:
    st.warning("Por favor, introduce un texto más corto. El máximo es de 1000 palabras.")
    st.stop()

# Salida
st.markdown("---")
st.markdown("### ✅ Versión Simplificada")

if st.button("Simplificar texto", type="primary", disabled=not input_text):
    with st.spinner("Simplificando tu texto..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            text=input_text,
            audience=option_audience,
            text_type=option_text_type
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Listo!")
    st.write(result)

    # Botón de descarga
    st.download_button(
        label="📥 Descargar texto simplificado",
        data=result,
        file_name="texto_simplificado.txt",
        mime="text/plain"
    )