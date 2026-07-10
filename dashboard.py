import streamlit as st
import pandas as pd

# 1. Configuración de la página
st.set_page_config(page_title="NutriData Pro", layout="wide")

# ==========================================
# 2. SISTEMA DE SEGURIDAD (LOGIN)
# ==========================================
# Definimos la contraseña de nuestra app
PASSWORD_SECRETA = "Ingenieria2026" 

st.sidebar.title("🔒 Acceso Seguro")
# El parámetro type="password" hace que se vean puntitos negros al escribir
password_ingresada = st.sidebar.text_input("Ingrese la clave de acceso:", type="password")

# Condición lógica: ¿La clave es correcta?
if password_ingresada == PASSWORD_SECRETA:
    st.sidebar.success("¡Acceso concedido!")
    
    # ==========================================
    # 3. EL DASHBOARD (Solo se ejecuta si la clave es correcta)
    # ==========================================
    st.title("🥜 NutriData Pro: Panel de Control de Ventas")
    st.markdown("---")

    # Cargar datos
    df = pd.read_csv('ventas_frutos_secos.csv')

    # Filtro interactivo
    st.sidebar.header("Filtros de Control")
    opciones_clientes = ["Todos"] + list(df['Cliente'].unique())
    cliente_seleccionado = st.sidebar.selectbox("Filtrar por Cliente:", opciones_clientes)

    if cliente_seleccionado != "Todos":
        df_analisis = df[df['Cliente'] == cliente_seleccionado]
    else:
        df_analisis = df

    # Métricas
    col1, col2 = st.columns(2)
    total_ingresos = df_analisis['Total_Venta'].sum()
    total_kilos = df_analisis['Kilos'].sum()

    with col1:
        st.metric(f"Ingresos Totales ({cliente_seleccionado})", f"${total_ingresos:,.0f}")
    with col2:
        st.metric(f"Volumen Total ({cliente_seleccionado})", f"{total_kilos:,.0f} kg")

    st.markdown("---")

    # Gráfico
    st.subheader(f"Ranking de Ingresos por Producto - Vista: {cliente_seleccionado}")
    ventas_producto = df_analisis.groupby('Producto')['Total_Venta'].sum()
    st.bar_chart(ventas_producto)

# Si escribió algo pero está malo
elif password_ingresada != "":
    st.sidebar.error("Contraseña incorrecta. Intente nuevamente.")
    
# Si la página recién cargó y no ha escrito nada
else:
    st.warning("⚠️ Sistema bloqueado. Por favor, ingrese su credencial en el panel lateral para visualizar los datos comerciales.")
    