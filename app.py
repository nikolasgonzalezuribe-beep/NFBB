import streamlit as st
import pandas as pd
from datetime import datetime

# Configuración de la página
st.set_page_config(
    page_title="OptiMar Pro - Gestión Marítima",
    page_icon="🚢",
    layout="wide"
)

# Estilo visual limpio y profesional
st.title("🚢 OptiMar Pro: Control de Flota y Mantenimiento")
st.markdown("---")

# Simulación de Base de Datos en Memoria (Flota y Mantenimiento)
if "fleet_data" not in st.session_state:
    st.session_state.fleet_data = pd.DataFrame([
        {"Nave": "Don Mateo", "Ubicación": "Canal Tenglo", "Estado Carga": "Despachado (Alimento Salmón)", "Horas Motor": 4200, "Alerta Mantenimiento": "Revisión Turbo"},
        {"Nave": "Sur Austral", "Ubicación": "Fiordo Aysén", "Estado Carga": "En Tránsito", "Horas Motor": 1850, "Alerta Mantenimiento": "Normal"},
        {"Nave": "Cabo de Hornos", "Ubicación": "Puerto Montt (Muelle)", "Estado Carga": "Cargando", "Horas Motor": 5100, "Alerta Mantenimiento": "Cambio Filtros Hidráulicos"}
    ])

if "maintenance_logs" not in st.session_state:
    st.session_state.maintenance_logs = []

# Barra lateral para navegación
menu = st.sidebar.selectbox("Menú Principal", ["Panel General (Dashboard)", "Gestión de Mantenimiento", "Registro de Despachos"])

# --- MÓDULO 1: DASHBOARD GENERAL ---
if menu == "Panel General (Dashboard)":
    st.header("📊 Estado Actual de la Flota")
    
    # Métricas rápidas
    col1, col2, col3 = st.columns(3)
    col1.metric("Naves en Operación", len(st.session_state.fleet_data))
    col2.metric("Alertas Críticas", "2 Equipos")
    col3.metric("Eficiencia Logística", "94.5%")
    
    st.markdown("### Tabla de Naves y Monitoreo")
    st.dataframe(st.session_state.fleet_data, use_container_width=True)

# --- MÓDULO 2: GESTIÓN DE MANTENIMIENTO ---
elif menu == "Gestión de Mantenimiento":
    st.header("🔧 Control de Componentes Críticos (Motores / Turbos)")
    
    with st.form("form_mantenimiento"):
        st.subheader("Registrar Nueva Inspección o Falla")
        nave_seleccionada = st.selectbox("Seleccionar Nave", st.session_state.fleet_data["Nave"].tolist())
        componente = st.selectbox("Componente", ["Turbo Compresor", "Sistema Hidráulico", "Línea de Propulsión", "Generador Auxiliar"])
        tipo_accion = st.selectbox("Tipo de Acción", ["Mantenimiento Preventivo", "Reporte de Falla", "Cambio de Repuesto"])
        horas_equipo = st.number_input("Horas de Operación Actuales", min_value=0, value=2000)
        descripcion = st.text_area("Detalles técnicos / Observaciones")
        
        submitted = st.form_submit_button("Registrar en Bitácora")
        if submitted:
            nuevo_registro = {
                "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Nave": nave_seleccionada,
                "Componente": componente,
                "Acción": tipo_accion,
                "Horas": horas_equipo,
                "Detalles": descripcion
            }
            st.session_state.maintenance_logs.append(nuevo_registro)
            st.success("¡Registro guardado exitosamente en la bitácora técnica!")

    if st.session_state.maintenance_logs:
        st.subheader("📋 Bitácora de Mantenimiento Reciente")
        st.table(pd.DataFrame(st.session_state.maintenance_logs))

# --- MÓDULO 3: REGISTRO DE DESPACHOS ---
elif menu == "Registro de Despachos":
    st.header("📦 Logística de Carga de Alimento")
    st.info("Módulo optimizado para la coordinación entre la planta en tierra y los centros de cultivo en los fiordos.")
    
    destino = st.text_input("Centro de Cultivo Destino")
    toneladas = st.number_input("Toneladas de Alimento", min_value=0.0, step=5.0)
    nave_asignada = st.selectbox("Nave Asignada", st.session_state.fleet_data["Nave"].tolist())
    
    if st.button("Programar Despacho"):
        st.success(f"Despacho de {toneladas} toneladas hacia '{destino}' asignado correctamente a la nave {nave_asignada}.")
