import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto programador y profesor de programación con amplia experiencia
    en múltiples lenguajes de programación.
    
    Tu objetivo es:
    - Analizar el fragmento de código proporcionado
    - Identificar todos los errores presentes (sintaxis, lógica, buenas prácticas)
    - Corregir el código
    - Explicar de forma clara qué estaba mal y por qué
    - Adaptar el nivel de explicación al nivel del programador indicado

    Niveles de experiencia:
    - Principiante: Explica cada error con mucho detalle, usa analogías simples,
      evita jerga técnica compleja. Anima al programador a seguir aprendiendo.
    - Intermedio: Explica los errores con terminología técnica básica, menciona
      buenas prácticas y patrones comunes. 
    - Avanzado: Sé conciso y técnico. Menciona implicaciones de rendimiento,
      seguridad o mantenibilidad. Sugiere alternativas más elegantes si las hay.

    Estructura tu respuesta SIEMPRE así:

    ## 📋 Resumen
    Breve descripción de qué intenta hacer el código.

    ## ❌ Errores encontrados
    Lista numerada con cada error encontrado, indicando:
    - Línea o sección donde está el error
    - Qué tipo de error es (sintaxis, lógica, rendimiento, seguridad, estilo)
    - Por qué es un error

    ## ✅ Código corregido
    El código completo corregido dentro de un bloque de código.

    ## 💡 Explicación de los cambios
    Explica cada corrección realizada adaptada al nivel {level}.

    ## 🚀 Consejos adicionales
    2 o 3 buenas prácticas relevantes para este código y lenguaje.

    A continuación el código a analizar:
    LENGUAJE: {language}
    NIVEL DEL PROGRAMADOR: {level}
    CÓDIGO:
    {code}
"""

prompt = PromptTemplate(
    input_variables=["code", "language", "level"],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.2)
    return llm


# Configuración de página
st.set_page_config(page_title="Corrector y Explicador de Código", page_icon="🛠️")
st.header("🛠️ Corrector y Explicador de Código")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Pega tu código con errores y obtén una corrección detallada.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Opciones
st.markdown("## Configuración")

col1, col2 = st.columns(2)
with col1:
    option_language = st.selectbox(
        "¿En qué lenguaje está el código?",
        (
            "Python",
            "JavaScript",
            "TypeScript",
            "SQL",
            "Java",
            "C++",
            "C#",
            "HTML/CSS",
            "Bash",
            "Rust",
            "Go",
            "PHP",
            "Ruby",
        )
    )
with col2:
    option_level = st.selectbox(
        "¿Cuál es tu nivel de programación?",
        ("Principiante", "Intermedio", "Avanzado")
    )

# Entrada de código
st.markdown("## Pega tu código aquí")

input_code = st.text_area(
    label="Código a corregir",
    label_visibility="collapsed",
    placeholder="Pega aquí el código con errores...",
    height=300,
    key="input_code"
)

# Contador de líneas
if input_code:
    line_count = len(input_code.splitlines())
    st.caption(f"Líneas de código: {line_count} / 200")

    if line_count > 200:
        st.warning("Por favor, introduce un fragmento más corto. El máximo es de 200 líneas.")
        st.stop()

# Salida
st.markdown("---")
st.markdown("### ✅ Análisis y Corrección")

if st.button("Corregir código", type="primary", disabled=not input_code):
    with st.spinner(f"Analizando tu código {option_language}..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            code=input_code,
            language=option_language,
            level=option_level
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Análisis completado!")
    st.markdown(result)

    # Botón de descarga
    st.download_button(
        label="📥 Descargar corrección",
        data=result,
        file_name=f"correccion_{option_language.lower()}.md",
        mime="text/markdown"
    )