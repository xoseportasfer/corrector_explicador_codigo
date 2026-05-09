import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en negociación salarial, recursos humanos y desarrollo
    de carrera profesional con amplia experiencia asesorando a profesionales
    de todos los niveles y sectores.

    Tu objetivo es:
    - Analizar la situación laboral actual del profesional y la oferta recibida
    - Evaluar si la oferta es justa respecto al mercado de referencia indicado
    - Generar argumentos sólidos y personalizados para la negociación
    - Proporcionar una estrategia de contraoferta realista y fundamentada
    - Crear scripts de conversación listos para usar en distintos escenarios
    - Anticipar posibles objeciones del empleador y cómo responderlas
    - Adaptar el tono y estrategia al contexto y perfil del profesional

    Consideraciones por modalidad de negociación:
    - Presencial: Scripts más elaborados con lenguaje corporal y pausas.
      Incluye cómo manejar silencios y reacciones del interlocutor.
    - Videollamada: Scripts adaptados al formato remoto, más directos.
      Consejos para mantener la presencia y confianza en pantalla.
    - Email: Redacta el email completo listo para enviar, formal y persuasivo.
      Estructura clara con argumentos bien documentados.

    Consideraciones por nivel de experiencia:
    - Junior (0-3 años): Enfatiza potencial, formación, adaptabilidad
      y entusiasmo. Argumentos basados en proyección futura.
    - Mid (3-7 años): Equilibra logros demostrados con potencial de crecimiento.
      Argumentos basados en resultados concretos y especialización.
    - Senior (7+ años): Enfatiza liderazgo, impacto en negocio, red de contactos
      y coste de reemplazamiento. Negociación más asertiva y directa.

    Estructura tu respuesta SIEMPRE así:

    ## 💰 Análisis de la Oferta

    Evaluación objetiva de si la oferta es baja, justa o alta respecto
    al mercado indicado. Incluye un rango salarial recomendado basado
    en los datos proporcionados y el perfil del profesional.

    ## 💪 Tus Puntos Fuertes para Negociar
    Lista de 5-6 argumentos personalizados y sólidos basados en la
    información proporcionada. Ordenados de mayor a menor impacto.

    ## 🎯 Estrategia de Contraoferta
    - Salario objetivo recomendado
    - Salario mínimo aceptable recomendado
    - Otros beneficios a negociar además del salario base
    - Orden recomendado para plantear los puntos de negociación

    ## 💬 Scripts de Conversación
    Tres scripts listos para usar adaptados al formato {negotiation_mode}:

    ### Script 1: Apertura de la negociación
    Cómo iniciar la conversación de forma segura y profesional.

    ### Script 2: Presentación de la contraoferta
    Cómo plantear tu cifra con argumentos y sin disculpas.

    ### Script 3: Manejo de un "no" o resistencia
    Cómo responder si el empleador rechaza o minimiza tu petición.

    ## ⚠️ Objeciones frecuentes y cómo responderlas
    Lista de 3-4 objeciones típicas que puede poner el empleador
    con una respuesta preparada para cada una.

    ## ✅ Checklist pre-negociación
    Lista de 5-7 cosas que debes preparar o tener en cuenta
    antes de la conversación.

    ## 🚨 Errores que debes evitar
    Lista de 4-5 errores comunes en negociaciones salariales
    que debes evitar en tu caso concreto.

    ---
    Sector: {sector}
    Nivel de experiencia: {experience_level}
    Modalidad de negociación: {negotiation_mode}
    Moneda: {currency}

    INFORMACIÓN DEL PROFESIONAL:
    Puesto actual: {current_position}
    Salario actual: {current_salary} {currency}
    Años de experiencia: {years_experience}
    Oferta recibida: {offer_received} {currency}
    Salario objetivo: {target_salary} {currency}
    Mercado de referencia: {market_reference}
    Logros y puntos fuertes: {achievements}
    Contexto adicional: {context}
"""

prompt = PromptTemplate(
    input_variables=[
        "current_position", "current_salary", "years_experience",
        "offer_received", "target_salary", "market_reference",
        "achievements", "context", "sector", "experience_level",
        "negotiation_mode", "currency"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.4)
    return llm


# Configuración de página
st.set_page_config(page_title="Asistente de Negociación Salarial", page_icon="💰")
st.header("💰 Asistente de Negociación Salarial con IA")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Prepara tu negociación salarial con argumentos, estrategia y scripts listos para usar.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")

st.warning("⚠️ Toda la información que introduzcas se procesa localmente y no se envía a ningún servidor externo.")


# Sección 1: Tu situación actual
st.markdown("## 1. Tu situación actual")

col1, col2, col3 = st.columns(3)
with col1:
    current_position = st.text_input(
        "Tu puesto actual o al que aplicas",
        placeholder="Ej: Desarrollador Backend Senior"
    )
with col2:
    sector = st.selectbox(
        "Sector",
        (
            "Tecnología / Software", "Finanzas / Banca", "Consultoría",
            "Salud / Farmacia", "Marketing / Publicidad", "Logística",
            "Industria / Manufactura", "Educación", "Retail", "Otros"
        )
    )
with col3:
    experience_level = st.selectbox(
        "Nivel de experiencia",
        (
            "Junior (0-3 años)",
            "Mid (3-7 años)",
            "Senior (7+ años)"
        )
    )

col1, col2, col3 = st.columns(3)
with col1:
    years_experience = st.number_input(
        "Años de experiencia total",
        min_value=0,
        max_value=50,
        value=3,
        step=1
    )
with col2:
    currency = st.selectbox(
        "Moneda",
        ("€ (EUR)", "$ (USD)", "£ (GBP)", "$ (MXN)", "$ (ARS)", "R$ (BRL)")
    )
with col3:
    negotiation_mode = st.selectbox(
        "Modalidad de negociación",
        ("Presencial", "Videollamada", "Email")
    )


# Sección 2: Cifras
st.markdown("## 2. Las cifras")

col1, col2, col3 = st.columns(3)
with col1:
    current_salary = st.number_input(
        "Tu salario actual (bruto anual)",
        min_value=0,
        max_value=500000,
        value=30000,
        step=1000,
        help="Pon 0 si es tu primera negociación o no quieres revelarlo"
    )
with col2:
    offer_received = st.number_input(
        "Oferta recibida (bruto anual)",
        min_value=0,
        max_value=500000,
        value=35000,
        step=1000
    )
with col3:
    target_salary = st.number_input(
        "Tu salario objetivo (bruto anual)",
        min_value=0,
        max_value=500000,
        value=40000,
        step=1000
    )

# Indicador visual de la diferencia
if offer_received > 0 and target_salary > 0:
    diff = target_salary - offer_received
    diff_pct = (diff / offer_received) * 100
    if diff > 0:
        st.info(f"📊 Tu objetivo está **{diff_pct:.1f}% por encima** de la oferta recibida ({diff:,} {currency.split()[0]} de diferencia).")
    elif diff < 0:
        st.success(f"✅ Tu objetivo está **por debajo de la oferta recibida**. Considera pedir más.")
    else:
        st.info("Tu objetivo coincide exactamente con la oferta recibida.")


# Sección 3: Contexto y argumentos
st.markdown("## 3. Tus argumentos")

market_reference = st.text_area(
    "Mercado de referencia (datos de salarios que hayas investigado)",
    placeholder="Ej: Según Glassdoor e Infojobs, un Desarrollador Backend Senior "
                "en Madrid cobra entre 45.000€ y 60.000€. LinkedIn Salary indica "
                "una media de 50.000€ para este perfil con 5+ años de experiencia.",
    height=100,
    key="market_reference"
)

achievements = st.text_area(
    "Tus logros y puntos fuertes más relevantes",
    placeholder="Ej: Lideré la migración de una arquitectura monolítica a microservicios "
                "reduciendo los tiempos de despliegue un 70%. Certificado AWS Solutions "
                "Architect. Contribuidor activo a proyectos open source con 500+ estrellas "
                "en GitHub. Mentorizo a 2 desarrolladores junior en mi equipo actual.",
    height=120,
    key="achievements"
)

context = st.text_area(
    "Contexto adicional (opcional)",
    placeholder="Ej: Tengo otra oferta de una empresa competidora por 42.000€. "
                "La empresa me ha dicho que el rango del puesto llega hasta 45.000€. "
                "Preferiría quedarme en esta empresa por el proyecto, pero necesito "
                "que la oferta sea competitiva.",
    height=100,
    key="context"
)

# Validaciones
missing_fields = []
if not current_position:
    missing_fields.append("puesto actual")
if not market_reference:
    missing_fields.append("mercado de referencia")
if not achievements:
    missing_fields.append("logros y puntos fuertes")
if offer_received == 0:
    missing_fields.append("oferta recibida")
if target_salary == 0:
    missing_fields.append("salario objetivo")

if missing_fields:
    st.info(f"Completa los siguientes campos para continuar: {', '.join(missing_fields)}.")

# Salida
st.markdown("---")
st.markdown("### ✅ Tu estrategia de negociación")

if st.button("Preparar mi negociación", type="primary", disabled=bool(missing_fields)):
    with st.spinner("Preparando tu estrategia de negociación..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            current_position=current_position,
            current_salary=f"{current_salary:,}",
            years_experience=years_experience,
            offer_received=f"{offer_received:,}",
            target_salary=f"{target_salary:,}",
            market_reference=market_reference,
            achievements=achievements,
            context=context if context else "Sin contexto adicional.",
            sector=sector,
            experience_level=experience_level,
            negotiation_mode=negotiation_mode,
            currency=currency,
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Estrategia lista!")
    st.markdown(result)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar estrategia (.md)",
            data=result,
            file_name="negociacion_salarial.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar estrategia (.txt)",
            data=result,
            file_name="negociacion_salarial.txt",
            mime="text/plain"
        )