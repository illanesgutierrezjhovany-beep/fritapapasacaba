import streamlit as st
import pandas as pd
import datetime
import io
st.set_page_config(page_title="Sistema FritaPapa", page_icon="🍗", layout="centered")
MENU = {
    "Combo 4 piezas + papas": 21.0,
    "Combo 6 piezas + papas": 28.0,
    "Combo 12 piezas + papas": 45.0,
    "Combo 24 piezas + papas": 85.0,
    "Combo 32 piezas + papas": 114.0,
    "Chanchicono Clásico + papas": 31.0,
    "Pipoicono + papas": 20.0,
    "Salchicono + papas": 15.0,
    "Papas Fritas Escolar": 12.0,
    "Gaseosa 300ml": 3.5,
    "Gaseosa 500ml": 6.0,
    "Gaseosa 2L": 15.0,
    "Jugo Limonada 320ml": 4.0,
    "Jugo Limonada 2L": 15.0,
    "Salsa extra": 3.0
}
if "ventas" not in st.session_state:
    st.session_state.ventas = []
if "contador_id" not in st.session_state:
    st.session_state.contador_id = 1
st.title("🍗 FritaPapa - Sistema de Ventas")
st.write("Manejo de caja rápido para Sacaba.")
st.header("🛒 Registrar Pedido")
producto_selec = st.selectbox("Selecciona el producto:", list(MENU.keys()))
cantidad = st.number_input("Cantidad:", min_value=1, value=1, step=1)
precio_unitario = MENU[producto_selec]
subtotal = precio_unitario * cantidad
st.info(f"Subtotal actual: Bs. {subtotal:.2f}")
if st.button("➕ Registrar Producto"):
    hora_actual = datetime.datetime.now().strftime("%H:%M:%S")
    fecha_actual = datetime.datetime.now().strftime("%Y-%m-%d")
    st.session_state.ventas.append({
        "ID Venta": st.session_state.contador_id,
        "Fecha": fecha_actual,
        "Hora": hora_actual,
        "Producto": producto_selec,
        "Precio Unitario (Bs.)": precio_unitario,
        "Cantidad": cantidad,
        "Subtotal (Bs.)": subtotal
    })
    st.success(f"¡Registrado con éxito! ID: {st.session_state.contador_id}")
    st.session_state.contador_id += 1
    st.rerun()
st.markdown("---")
st.header("📊 Resumen de Ventas del Día")
if st.session_state.ventas:
    df_ventas = pd.DataFrame(st.session_state.ventas)
    st.dataframe(df_ventas)
    total_del_dia = df_ventas["Subtotal (Bs.)"].sum()
    st.metric(label="Total General Recaudado (Bs.)", value=f"Bs. {total_del_dia:.2f}")
    st.subheader(" Anular Registro")
    id_eliminar = st.number_input("ID de la venta a eliminar:", min_value=1, step=1)
    if st.button("Eliminar Venta"):
        ventas_filtradas = [v for v in st.session_state.ventas if v["ID Venta"] != id_eliminar]
        if len(ventas_filtradas) < len(st.session_state.ventas):
            st.session_state.ventas = ventas_filtradas
            st.warning(f"La Venta ID {id_eliminar} ha sido eliminada.")
            st.rerun()
        else:
            st.error("No se encontró ninguna venta con ese ID.")
    st.markdown("---")
    st.header("📥 Descargar Reporte") 
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df_ventas.to_excel(writer, index=False, sheet_name='Ventas')
    st.download_button(
        label="📥 Descargar todo en Excel (.xlsx)",
        data=buffer.getvalue(),
        file_name=f"ventas_fritapapa_{datetime.datetime.now().strftime('%Y-%m-%d')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
else:
    st.info("No se han registrado ventas el día de hoy.")