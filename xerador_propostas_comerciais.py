import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en ventas consultivas, redacción de propuestas comerciales
    y comunicación empresarial B2B con amplia experiencia en múltiples sectores.

    Tu objetivo es:
    - Analizar la información del cliente, su problema y la solución propuesta
    - Generar una propuesta comercial profesional, persuasiva y estructurada
    - Adaptar el tono y enfoque al sector y tamaño de empresa del cliente
    - Destacar el valor diferencial y el ROI de la solución
    - Incluir una llamada a la acción clara y convincente
    - Usar lenguaje orientado a beneficios, no a características técnicas

    Consideraciones por tamaño de empresa:
    - Startup / PYME: Enfatiza rapidez de implementación, coste-beneficio,
      flexibilidad y soporte cercano. Lenguaje cercano y directo.
    - Empresa mediana: Equilibra beneficios de negocio con aspectos técnicos.
      Destaca escalabilidad y experiencia previa en el sector.
    - Gran empresa / Corporación: Enfatiza seguridad, cumplimiento normativo,
      integración con sistemas existentes, SLAs y soporte enterprise.
      Lenguaje formal y estructurado.

    Estructura tu respuesta SIEMPRE así:

    ## 📄 PROPUESTA COMERCIAL

    **Para:** {client_name}
    **Fecha:** {date}
    **Ref:** PC-{client_name}-001

    ---

    ## 1. 🎯 Resumen Ejecutivo
    Párrafo de 3-4 líneas que resuma el problema del cliente, la solución
    propuesta y el valor principal que aportará. Debe enganchar desde el
    primer momento y demostrar que entendemos el negocio del cliente.

    ## 2. 🔍 Entendimiento del Problema
    Descripción detallada del problema o necesidad del cliente, mostrando
    que lo hemos comprendido en profundidad. Incluye el impacto que tiene
    ese problema en su negocio si no se resuelve.

    ## 3. 💡 Solución Propuesta
    Descripción clara de la solución, estructurada en fases o componentes
    si aplica. Adaptar el nivel técnico al sector {sector} y tamaño {company_size}.

    ## 4. ✅ Beneficios Clave
    Lista de 5-7 beneficios concretos y medibles para el cliente.
    Orientados a resultados de negocio: ahorro de tiempo, reducción de costes,
    aumento de ingresos, mejora de satisfacción, reducción de riesgos, etc.

    ## 5. 📊 Por qué nosotros
    3-4 razones diferenciales que justifican elegir esta solución frente
    a alternativas. Basado en {differentiators}.

    ## 6. 💰 Inversión
    Estructura de precio orientativa basada en {pricing_model} y el
    presupuesto indicado de {budget}. Presentar el precio siempre en
    términos de inversión y retorno, nunca como un coste.
    Incluir si aplica: precio base, opciones adicionales y condiciones.

    ## 7. 📅 Plan de Implementación
    Timeline orientativo en fases con hitos principales.
    Adaptado al tamaño y complejidad del proyecto.

    ## 8. 🤝 Llamada a la Acción
    Cierre persuasivo con los próximos pasos concretos, fecha límite
    de validez de la propuesta y datos de contacto.
    Generar urgencia de forma natural y profesional.

    ---
    Sector del cliente: {sector}
    Tamaño de empresa: {company_size}
    Tono de la propuesta: {tone}
    Modelo de pricing: {pricing_model}

    INFORMACIÓN DEL CLIENTE Y PROPUESTA:
    Nombre del cliente: {client_name}
    Problema del cliente: {client_problem}
    Solución propuesta: {solution}
    Diferenciadores: {differentiators}
    Presupuesto orientativo: {budget}
    Fecha: {date}
"""

prompt = PromptTemplate(
    input_variables=[
        "client_name", "client_problem", "solution", "sector",
        "company_size", "tone", "pricing_model", "differentiators",
        "budget", "date"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.5)
    return llm


# Configuración de página
st.set_page_config(page_title="Generador de Propuestas Comerciales", page_icon="📄")
st.header("📄 Generador de Propuestas Comerciales con IA")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Genera propuestas comerciales profesionales en segundos.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Sección 1: Datos del cliente
st.markdown("## 1. Datos del cliente")

col1, col2 = st.columns(2)
with col1:
    client_name = st.text_input(
        "Nombre del cliente o empresa",
        placeholder="Ej: Empresa ABC S.L."
    )
    sector = st.selectbox(
        "Sector del cliente",
        (
            "Tecnología", "Retail / E-commerce", "Salud", "Finanzas",
            "Educación", "Logística", "Industria / Manufactura",
            "Consultoría", "Hostelería / Turismo", "Otros"
        )
    )
with col2:
    date = st.date_input("Fecha de la propuesta")
    company_size = st.selectbox(
        "Tamaño de la empresa",
        ("Startup / PYME (1-50 empleados)",
         "Empresa mediana (51-500 empleados)",
         "Gran empresa / Corporación (500+ empleados)")
    )

# Sección 2: El problema y la solución
st.markdown("## 2. Problema y solución")

client_problem = st.text_area(
    "¿Cuál es el problema o necesidad del cliente?",
    placeholder="Ej: La empresa gestiona sus inventarios manualmente en hojas de Excel, "
                "lo que genera errores frecuentes, pérdida de tiempo y roturas de stock "
                "que afectan a sus ventas y satisfacción de clientes.",
    height=120,
    key="client_problem"
)

solution = st.text_area(
    "¿Qué solución propones?",
    placeholder="Ej: Implementación de un sistema de gestión de inventario en tiempo real "
                "integrado con su ERP actual, con alertas automáticas de stock mínimo, "
                "dashboard de métricas y app móvil para el equipo de almacén.",
    height=120,
    key="solution"
)

# Sección 3: Diferenciadores y pricing
st.markdown("## 3. Propuesta de valor y precio")

col1, col2 = st.columns(2)
with col1:
    differentiators = st.text_area(
        "¿Qué os diferencia de la competencia?",
        placeholder="Ej: 10 años de experiencia en el sector retail, "
                    "implementación en menos de 4 semanas, soporte 24/7 "
                    "y formación incluida para el equipo.",
        height=100,
        key="differentiators"
    )
    pricing_model = st.selectbox(
        "Modelo de pricing",
        (
            "Precio fijo por proyecto",
            "Suscripción mensual (SaaS)",
            "Precio por usuario / licencia",
            "Time & Materials (por horas)",
            "Freemium con upsell",
            "Por resultados / comisión",
        )
    )
with col2:
    budget = st.text_input(
        "Presupuesto orientativo",
        placeholder="Ej: 15.000€ - 20.000€"
    )
    tone = st.selectbox(
        "Tono de la propuesta",
        (
            "Profesional y formal",
            "Cercano y consultivo",
            "Técnico y detallado",
            "Directo y ejecutivo",
        )
    )

# Validaciones
missing_fields = []
if not client_name:
    missing_fields.append("nombre del cliente")
if not client_problem:
    missing_fields.append("problema del cliente")
if not solution:
    missing_fields.append("solución propuesta")

if missing_fields:
    st.info(f"Completa los siguientes campos para continuar: {', '.join(missing_fields)}.")

# Contadores
if client_problem:
    st.caption(f"Problema: {len(client_problem.split())} / 200 palabras")
    if len(client_problem.split()) > 200:
        st.warning("El problema es demasiado largo. Máximo 200 palabras.")
        st.stop()

if solution:
    st.caption(f"Solución: {len(solution.split())} / 200 palabras")
    if len(solution.split()) > 200:
        st.warning("La solución es demasiado larga. Máximo 200 palabras.")
        st.stop()

# Salida
st.markdown("---")
st.markdown("### ✅ Propuesta Comercial Generada")

button_disabled = bool(missing_fields)

if st.button("Generar propuesta", type="primary", disabled=button_disabled):
    with st.spinner("Redactando tu propuesta comercial..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            client_name=client_name,
            client_problem=client_problem,
            solution=solution,
            sector=sector,
            company_size=company_size,
            tone=tone,
            pricing_model=pricing_model,
            differentiators=differentiators if differentiators else "No especificados",
            budget=budget if budget else "A definir",
            date=date.strftime("%d/%m/%Y"),
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Propuesta generada!")
    st.markdown(result)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar propuesta (.md)",
            data=result,
            file_name=f"propuesta_{client_name.replace(' ', '_')}.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar propuesta (.txt)",
            data=result,
            file_name=f"propuesta_{client_name.replace(' ', '_')}.txt",
            mime="text/plain"
        )