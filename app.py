import streamlit as st
import pandas as pd
import plotly.express as px

# --- CONFIGURACIÓN E IDENTIDAD ---
st.set_page_config(page_title="INFORMACIÓN ISUCT - CACES 2026", layout="wide")

st.title("🏛️ Dashboard Estratégico de Acreditación - ISUCT")
st.divider()
st.markdown(f"**Rector:** Mgtr. Rodrigo Veintimilla")
st.info("**Misión:** El Instituto Superior Tecnológico Central Técnico es una institución de Educación Superior Pública enfocada al saber hacer, que aporta a la sociedad con profesionales investigación. competentes y éticos con una formación integral para impulsar a los sectores económicos y sociales de manera sostenible, mediante la articulación de la docencia, vinculación e investigación.")
st.info("**Visión:** El Instituto Superior Tecnológico Central Técnico será reconocido como pionero en la Educación Superior Pública a nivel Tecnológico, Tecnológico Universitario y cuarto nivel Tecnológico, por su excelencia académica e investigativa a través del desarrollo de relaciones nacionales e internacionales y la vinculación con la sociedad.")
st.info("""
    Estas políticas rigen el actuar del ISUCT para asegurar la excelencia académica:
    * **a)** Política de Integración de Funciones Sustantivas.
    * **b)** Política de Calidad en la Docencia.
    * **c)** Política de Investigación Aplicada.
    * **d)** Política de Vinculación con la Sociedad.
    * **e)** Política de Evaluación y Mejora Continua.
    * **f)** Política de Formación Docente e Investigadora.
    * **g)** Política de Participación Estudiantil.
    * **h)** Política de Comunicación y Difusión.
    * **i)** Política de Responsabilidad Social.
    """)

# --- SECCIÓN: OBJETIVOS ESTRATÉGICOS INTERACTIVOS ---
st.divider()
st.header("🎯 Objetivos Estratégicos PEDI 2025-2029")
st.write("Selecciona un objetivo para ver su detalle institucional.")

# Creamos tres pestañas para navegar entre los objetivos
tab1, tab2, tab3 = st.tabs(["Gestión (OE1)", "Investigación (OE2)", "Docencia (OE3)"])

with tab1:
    col1_img, col1_txt = st.columns([1, 4])
    with col1_img:
        # Asegúrate de tener la imagen descargada como 'oe1_ga.png'
        st.image("oe1_ga.png", width=120) 
    with col1_txt:
        st.subheader("OE1_ISTCT_GA: Gestión Administrativa")
        st.markdown("""
        **Fortalecer la gestión administrativa** del ISTCT mediante la optimización de procesos internos para contribuir a la mejora continua.
        """)
        st.success("Prioridad: Eficiencia operativa y transparencia.")

with tab2:
    col2_img, col2_txt = st.columns([1, 4])
    with col2_img:
        # Asegúrate de tener la imagen descargada como 'oe2_in_vi.png'
        st.image("oe2_in_vi.png", width=120) 
    with col2_txt:
        st.subheader("OE2_ISTCT_IN_VI: Investigación y Vinculación")
        st.markdown("""
        **Incrementar proyectos de investigación** con transferencia de conocimientos mediante la articulación con la vinculación para satisfacer al sector productivo.
        """)
        st.warning("Indicador Clave: Transferencia de tecnología y convenios.")

with tab3:
    col3_img, col3_txt = st.columns([1, 4])
    with col3_img:
        # Asegúrate de tener la imagen descargada como 'oe3_do.png'
        st.image("oe3_do.png", width=120) 
    with col3_txt:
        st.subheader("OE3_ISTCT_DO: Formación Integral")
        st.markdown("""
        **Potenciar la formación integral** de los estudiantes mediante la aplicación y evaluación del **Modelo Educativo Pedagógico**.
        """)
        st.info("Meta: Profesionales altamente calificados y competitivos.")

# --- BUSCADOR DE NORMATIVAS (NUEVA SECCIÓN) ---
st.divider()
st.header("🔍 Buscador de Normativas Institucionales")
st.write("Consulta las resoluciones del Órgano Colegiado Superior (OCS) que garantizan la legalidad institucional.")

# Datos de reglamentos extraídos del documento
datos_normas = {
    "Documento": [
        "Código de Ética", "Estatuto ISUCT", "Reglamento de Titulación", 
        "Reglamento de Régimen Académico", "Reglamento Disciplinario", 
        "Aseguramiento de la Calidad", "Vinculación con la Sociedad"
    ],
    "Resolución / Fecha": [
        "ROCS-ISUCT-SO-005-NO.016-2024 (16-May-2024)", 
        "ROCS-ISUCT-SE-008-No.005-2025 (09-Abr-2025)",
        "ROCS-ISUCT-SO-006-NO.003-2021 (21-Sep-2021)",
        "ROCS-ISUCT-SE-006-NO.007-2025 (25-Mar-2025)",
        "ROCS-ISUCT-SO-009-NO.003-2024 (17-Sep-2024)",
        "ROCS-ISUCT-SE-012-NO.002-2025 (12-Jun-2025)",
        "ROCS-SO-003-NO.008-2021 (08-Jun-2021)"
    ]
}
df_normas = pd.DataFrame(datos_normas)

# Barra de búsqueda funcional
busqueda = st.text_input("Escribe el nombre del reglamento (ej: Ética, Estatuto):")
if busqueda:
    resultado = df_normas[df_normas['Documento'].str.contains(busqueda, case=False)]
    st.table(resultado)
else:
    st.table(df_normas)



# --- MÓDULO 1: INDICADORES CLAVE (KPIs) ---
st.divider()
st.header("1. Indicadores de Gestión Institucional")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Estudiantes (2025-II)", "2,901", "Crecimiento activo") # [cite: 39]
with col2:
    st.metric("Cámaras de Seguridad", "127") # [cite: 34]
with col3:
    st.metric("Total Carreras (2026-I)", "20") # [cite: 37]
with col4:
    st.metric("Convenios de Prácticas", "219") # [cite: 81]



# --- MÓDULO 2: EVOLUCIÓN ACADÉMICA ---
st.divider()
st.header("2. Evolución de la Oferta Académica")
data_carreras = {
    "Periodo": ["2023-II", "2024-I", "2024-II", "2025-I", "2025-II", "2026-I"],
    "Carreras": [10, 12, 14, 16, 18, 20] # [cite: 37]
}
fig_carreras = px.line(pd.DataFrame(data_carreras), x="Periodo", y="Carreras", markers=True, 
                       title="Incremento de Carreras Registradas ante CACES")
st.plotly_chart(fig_carreras, use_container_width=True)



# --- MÓDULO: EVOLUCIÓN HISTÓRICA DE ESTUDIANTES ---
st.divider()
st.header("📈 Evolución de Estudiantes Matriculados")
st.write("Visualización del crecimiento y distribución de la población estudiantil por periodo y carrera.")

# 1. Preparación de Datos (Fuente: Información Relevante )
data_evolucion = {
    "Periodo": ["2023-II", "2024-I", "2025-I", "2025-II"],
    "Total Estudiantes": [3101, 2894, 2668, 2901]
}
df_total = pd.DataFrame(data_evolucion)

# 2. Visualización de Totales
col_tot1, col_tot2 = st.columns([2, 1])

with col_tot1:
    fig_line_total = px.line(df_total, x="Periodo", y="Total Estudiantes", markers=True,
                             title="Evolución del Total de Matriculados",
                             labels={"Total Estudiantes": "Nro. Estudiantes"})
    st.plotly_chart(fig_line_total, use_container_width=True)

with col_tot2:
    st.write("**Resumen de Periodos:**")
    st.write(f"- **2023-II:** 3,101 alumnos")
    st.write(f"- **2024-I:** 2,894 alumnos")
    st.write(f"- **2025-I:** 2,668 alumnos")
    st.write(f"- **2025-II:** 2,901 alumnos")

# 3. Desglose por Carreras (Periodo más reciente: 2025-II )
st.subheader("📊 Distribución por Carreras (Periodo 2025-II)")

data_carreras_2025 = {
    "Carrera": [
        "Mecánica Automotriz", "Mecánica Industrial", "Electricidad", 
        "TS Contabilidad", "Electrónica", "Educación Inicial", 
        "Mecatrónica", "Administración", "Producción Gráfica", 
        "Mantenimiento Industrial", "Seguridad y Prevención", "TS Desarrollo Infantil"
    ],
    "Estudiantes": [769, 450, 389, 359, 277, 194, 153, 126, 69, 48, 38, 29]
}
df_carreras_2025 = pd.DataFrame(data_carreras_2025)

fig_bar_carreras = px.bar(df_carreras_2025, x="Estudiantes", y="Carrera", 
                          orientation='h', color="Estudiantes",
                          title="Estudiantes por Carrera (2025-II)",
                          text_auto=True)
st.plotly_chart(fig_bar_carreras, use_container_width=True)

# 4. Tabla Comparativa Detallada
with st.expander("🔍 Ver Tabla Comparativa de Matrícula (2023 - 2025)"):
    st.markdown("Datos detallados según el informe de Estudiantes Matriculados.")
    # Nota: Aquí puedes añadir la tabla completa si deseas ver todos los periodos a la vez
    st.table(df_carreras_2025)





# --- MÓDULO: ANÁLISIS EVOLUTIVO POR CARRERA ---
st.divider()
st.header("📈 Análisis de Evolución de Matrícula")

# 1. Preparación de la base de datos completa (Fuente: Reporte de Estudiantes Matriculados)
# Se consolidan los datos de los 4 periodos reportados
data_historial = {
    "Carrera": [
        "Mecánica Automotriz", "Mecánica Industrial", "Electricidad", 
        "Electrónica", "TS Contabilidad", "Mecatróncia", 
        "Educación Inicial", "Administración", "Producción Gráfica",
        "Mantenimiento Industrial", "Seguridad y Prevención"
    ],
    "2023-II": [724, 493, 349, 333, 460, 127, 0, 0, 0, 0, 0],
    "2024-I": [727, 515, 395, 346, 442, 102, 0, 0, 0, 19, 0],
    "2025-I": [782, 455, 365, 303, 338, 127, 114, 71, 42, 24, 0],
    "2025-II": [769, 450, 389, 277, 359, 153, 194, 126, 69, 48, 38]
}

df_historial = pd.DataFrame(data_historial)

# 2. Selector Interactivo
carrera_seleccionada = st.selectbox(
    "Seleccione la carrera para analizar su crecimiento:",
    df_historial["Carrera"].unique()
)

# 3. Transformación de datos para el gráfico
df_plot = df_historial[df_historial["Carrera"] == carrera_seleccionada].melt(
    id_vars="Carrera", 
    var_name="Periodo", 
    value_name="Estudiantes"
)

# 4. Visualización de la tendencia
col_graf, col_met = st.columns([3, 1])

with col_graf:
    fig_tendencia = px.line(
        df_plot, x="Periodo", y="Estudiantes", 
        markers=True, 
        title=f"Tendencia Histórica: {carrera_seleccionada}",
        line_shape="linear"
    )
    st.plotly_chart(fig_tendencia, use_container_width=True)

with col_met:
    # Cálculo de métricas rápidas para la carrera seleccionada
    actual = df_plot[df_plot["Periodo"] == "2025-II"]["Estudiantes"].values[0]
    previo = df_plot[df_plot["Periodo"] == "2025-I"]["Estudiantes"].values[0]
    variacion = int(actual - previo)
    
    st.metric("Matrícula Actual", actual, delta=variacion)
    st.write(f"**Estado:** Carrera con {'crecimiento' if variacion >= 0 else 'decrecimiento'} en el último periodo.")

# 5. Tabla de Resumen Institucional
with st.expander("Ver tabla completa de matriculados (Todos los periodos)"):
    st.dataframe(df_historial, use_container_width=True)






# --- MÓDULO: BIENESTAR Y TALENTO HUMANO ---
st.divider()
st.header("👨‍🏫 Bienestar Docente e Incentivos")
col_inc1, col_inc2 = st.columns(2)

with col_inc1:
    st.subheader("Plan de Incentivos No Salariales")
    st.markdown("""
    * **Excelencia Multidisciplinaria:** 2 horas de almuerzo tras publicar proyectos I+D+i.
    * **Día de Cumpleaños:** Medio día libre (si no hay reporte de atrasos el mes previo).
    * **Excelencia 360:** Un día libre a elección para el mejor puntaje en evaluación docente.
    """)

with col_inc2:
    st.subheader("Personal de Limpieza (Crecimiento)")
    # Evolución del personal de limpieza: de 5 a 38 personas
    limpieza_data = {"Periodo": ["2023-II", "2024-I", "2025-I", "2025-II"], "Personal": [5, 15, 16, 38]}
    fig_limpieza = px.area(pd.DataFrame(limpieza_data), x="Periodo", y="Personal", title="Fortalecimiento de Mantenimiento ")
    st.plotly_chart(fig_limpieza, use_container_width=True)

#--- MÓDULO: VINCULACIÓN CON LA SOCIEDAD ---
st.divider()
st.header("🤝 Vinculación y Relaciones Interinstitucionales")

col_v1, col_v2 = st.columns(2)

with col_v1:
    st.subheader("Convenios por Razón Social")
    # Datos extraídos del informe de vinculación 
    data_conv = {
        "Razón del Convenio": ["Prácticas Preprofesionales", "Formación Dual", "Vinculación", "Cooperación"],
        "Total de Convenios": [219, 157, 45, 17]
    }
    df_conv = pd.DataFrame(data_conv)
    fig_conv = px.pie(df_conv, values="Total de Convenios", names="Razón del Convenio", 
                      title="Distribución de Alianzas Estratégicas", hole=0.3)
    st.plotly_chart(fig_conv, use_container_width=True)

with col_v2:
    st.subheader("Nuevos Convenios (Periodo 2025-II)")
    st.markdown("""
    En el último periodo se han gestionado nuevas firmas para fortalecer el entorno laboral:
    * **Prácticas Preprofesionales:** 15 nuevos convenios.
    * **Vinculación:** 1 nuevo convenio.
    * **Cooperación Interinstitucional:** 1 nuevo convenio.
    """)
    
    st.subheader("Clubes de Vinculación")
    # Lista de clubes activos para la comunidad 
    clubes = ["Arte y Cultura", "Automovilismo", "Emergencias", "Medio Ambiente", "Emprendimiento", "Robótica"]
    st.write(", ".join(clubes))

# --- MÓDULO: ASEGURAMIENTO DE LA CALIDAD ---
st.divider()
st.header("📋 Aseguramiento de la Calidad (Modelo CACES)")
st.write("Distribución de indicadores por criterios para el proceso de evaluación institucional.")

# Creación del DataFrame basado en la tabla de criterios
data_calidad = {
    "Criterio": [
        "Organización", "Infraestructura", "Profesores", 
        "Docencia", "I+D e Innovación", "Vinculación con la Sociedad"
    ],
    "Subcriterios": [2, 1, 3, 5, 2, 2],
    "Total Indicadores": [7, 4, 10, 17, 3, 2],
    "Cuantitativos": [0, 2, 7, 5, 1, 0],
    "Cualitativos": [7, 2, 3, 12, 2, 2]
}

df_calidad = pd.DataFrame(data_calidad)

# Visualización de la tabla resumida
st.table(df_calidad)

# Gráfico para comparar Indicadores Cuantitativos vs Cualitativos
st.subheader("📊 Comparativa: Tipo de Indicadores por Criterio")

# Transformamos los datos para facilitar la gráfica
df_melted = df_calidad.melt(id_vars="Criterio", value_vars=["Cuantitativos", "Cualitativos"], 
                            var_name="Tipo", value_name="Cantidad")

fig_calidad = px.bar(df_melted, x="Criterio", y="Cantidad", color="Tipo", 
                     title="Distribución de Indicadores Cuantitativos y Cualitativos",
                     barmode="group", text_auto=True)

st.plotly_chart(fig_calidad, use_container_width=True)

# Resumen totalizadores
col_t1, col_t2, col_t3 = st.columns(3)
with col_t1:
    st.metric("Total Indicadores", "43")
with col_t2:
    st.metric("Total Cuantitativos", "15")
with col_t3:
    st.metric("Total Cualitativos", "28")



# --- MÓDULO: DIVERSIDAD E INCLUSIÓN ---
st.divider()
st.header("🌍 Perfil Sociodemográfico y Equidad")

col_et1, col_et2 = st.columns(2)

with col_et1:
    st.subheader("Autoidentificación Étnica (2025-II)")
    # Datos basados en la población total de 2,901 estudiantes
    data_etnia = {
        "Etnia": ["Mestizo", "Indígena", "Afroecuatoriano", "Montuvio", "Mulato", "Blanco", "Negro", "Otros"],
        "Cantidad": [2571, 126, 56, 27, 18, 15, 10, 78] # 
    }
    df_etnia = pd.DataFrame(data_etnia)
    fig_etnia = px.pie(df_etnia, values="Cantidad", names="Etnia", 
                       title="Composición Étnica Estudiantil",
                       color_discrete_sequence=px.colors.qualitative.Safe)
    st.plotly_chart(fig_etnia, use_container_width=True)

with col_et2:
    st.subheader("Inclusión en Discapacidades")
    # Datos de estudiantes con discapacidad periodo 2025-II
    data_disc = {
        "Tipo": ["Intelectual", "Física", "Auditiva", "Visual", "Mental", "Otra"],
        "Total": [24, 9, 6, 3, 1, 4] # [cite: 41]
    }
    df_disc = pd.DataFrame(data_disc)
    fig_disc = px.bar(df_disc, x="Total", y="Tipo", orientation='h', 
                      title="Estudiantes con Discapacidad por Tipo",
                      text_auto=True, color="Tipo")
    st.plotly_chart(fig_disc, use_container_width=True)

# --- SECCIÓN DE POLÍTICAS AFIRMATIVAS ---
with st.expander("Ver Políticas de Acción Afirmativa Aplicadas"):
    st.markdown("""
    De acuerdo al reglamento institucional, se aplican las siguientes normativas de inclusión:
    * **Igualdad de Oportunidades:** Garantía de acceso sin discriminación.
    * **Apoyo a la Diversidad:** Programas específicos para la inclusión de grupos vulnerables.
    * **Control de Aplicación:** Mecanismos de seguimiento para asegurar el cumplimiento de cuotas y apoyos.
    """)

st.info(f"**Dato de Impacto:** El ISUCT atiende actualmente a un total de 47 estudiantes con discapacidad.")

st.divider()
# --- MÓDULO: INFRAESTRUCTURA DETALLADA ---
st.header("🏢 Infraestructura de Soporte")
# 1. Datos Generales de la Planta Física
col_plant1, col_plant2 = st.columns(2)

with col_plant1:
    st.subheader("Dimensiones del Campus")
    st.write(f"📐 **Área del Terreno:** 34.186,46 m²")
    st.write(f"🏗️ **Área de Construcción:** 23.930,52 m²")
    st.write(f"📍 **Ubicación:** Barrio El Inca, Quito")

with col_plant2:
    st.subheader("Servicios Sanitarios Totales")
    # Datos según el informe de baños por carrera
    st.metric("Total Sanitarios", "60", help="Distribuidos en 16 baños institucionales")
    st.info("Distribución estratégica en los bloques 3, 4, 6, 8, 10, 11, 12, 14 y 15.")

# 2. Mapa de Seguridad por Laboratorios/Carreras
st.subheader("🛡️ Equipamiento de Seguridad en Talleres y Laboratorios")

# Consolidación de cámaras y recursos de emergencia
data_infra = {
    "Área/Carrera": ["Electricidad", "Electrónica", "Mecatrónica", "Mecánica Industrial", "Mecánica Automotriz", "Educación Inicial"],
    "Cámaras": [17, 14, 17, 20, 8, 16],
    "Ubicación Bloque": ["Bloque 14", "Bloque 12", "Bloque 10", "Bloques 3, 4, 15", "Bloque 6", "Bloque 12"]
}
df_infra = pd.DataFrame(data_infra)

col_graf_inf, col_txt_inf = st.columns([2, 1])

with col_graf_inf:
    fig_infra = px.bar(df_infra, x="Área/Carrera", y="Cámaras", color="Área/Carrera",
                       title="Cámaras de Vigilancia por Área de Taller/Laboratorio",
                       text_auto=True)
    st.plotly_chart(fig_infra, use_container_width=True)

with col_txt_inf:
    st.write("**Recursos Disponibles:**")
    st.write("- 🧯 **Extintores:** 75 unidades operativos.")
    st.write("- 🩹 **Botiquines:** 54 unidades con insumos completos.")
    st.write("- 📹 **Cámaras Exteriores:** 40 dispositivos de monitoreo.")

# 3. Detalle de Baños por Bloque (Desplegable)
with st.expander("🔍 Ver detalle de Sanitarios por Bloque y Carrera"):
    st.write("""
    * **Bloque 12 (Electrónica/Contabilidad):** 16 sanitarios (Hombres, Mujeres y Mixtos).
    * **Bloque 4 (Mecánica Industrial):** 8 sanitarios (Hombres y Mujeres).
    * **Bloque 14 (Electricidad):** 8 sanitarios mixtos.
    * **Bloque 6 (Mecánica Automotriz):** 4 sanitarios mixtos.
    """)


st.divider()
st.header("🧠 Estrategias Pedagógicas y Habilidades Blandas")
st.write("Relación entre las técnicas de aula y las competencias desarrolladas en los profesionales del ISUCT.")

data_estrategias = {
    "Técnica / Estrategia": ["Aprendizaje basado en proyectos", "Gamificación", "Simulación", "Debates", "Flipped classroom"],
    "Habilidades Blandas": [
        "Crecimiento Personal, Creatividad, Liderazgo, Colaboración",
        "Trabajo en equipo, Pensamiento creativo, Motivación",
        "Solución de problemas, Análisis, Toma de decisiones",
        "Comunicación, Pensamiento crítico, Respeto",
        "Motivación, Trabajo colaborativo, Planificación"
    ]
}

st.table(pd.DataFrame(data_estrategias)) # [cite: 113]