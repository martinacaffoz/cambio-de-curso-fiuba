import streamlit as st

st.set_page_config(
    page_title="Cambio de Curso - FIUBA",
    page_icon="🎓",
    layout="centered",
)

import pandas as pd
import os
from datetime import datetime, timedelta

MATERIAS = [
    "ANÁLISIS MATEMÁTICO II (CB001)",
    "FÍSICA DE LOS SISTEMAS DE PARTÍCULAS (CB020)",
    "PRINCIPIOS DE INGENIERÍA INDUSTRIAL (TB010)",
    "ÁLGEBRA LINEAL (CB002)",
    "QUÍMICA BÁSICA (CB040)",
    "ESTÁTICA Y RESISTENCIA DE MATERIALES (TB011)",
    "ORGANIZACIÓN Y DIRECCIÓN EMPRESARIA (TA010)",
    "PROBABILIDAD (CB004)",
    "ECONOMÍA (TC010)",
    "MATERIALES Y APLICACIONES I (TB012)",
    "TRANSFORMACIÓN DE LA ENERGÍA (TB013)",
    "ELECTRICIDAD Y MAGNETISMO (CB022)",
    "DESARROLLO ECONÓMICO (TC011)",
    "ESTADÍSTICA APLICADA (TB014)",
    "GESTIÓN INTEGRAL DE LA CADENA DE VALOR (TA011)",
    "ELECTROTECNIA, MÁQUINAS E INSTALACIONES ELÉCTRICAS (TB015)",
    "INVESTIGACIÓN OPERATIVA (TA012)",
    "SISTEMAS CONTABLES Y GESTIÓN DE COSTOS (TA013)",
    "INDUSTRIAS DIGITALES (TC012)",
    "INGENIERÍA AMBIENTAL, SUSTENTABILIDAD Y CUIDADO DEL PLANETA (TC004)",
    "INGENIERÍA ECONÓMICA (TA014)",
    "EQUIPOS Y SISTEMAS PARA AUTOMATIZACIÓN INDUSTRIAL (TB016)",
    "INDUSTRIAS QUÍMICAS (TA015)",
    "TRANSFORMACIÓN DE MATERIALES (TB017)",
    "HIGIENE Y SEGURIDAD (TC003)",
    "INDUSTRIAS EXTRACTIVAS (TA016)",
    "PROYECTO INDUSTRIAL (TA017)",
    "LEGISLACIÓN Y EJERCICIO PROFESIONAL (TC002)",
]

ARCHIVO = "pedidos.csv"
COLUMNAS = ["padron", "iniciales", "nombre", "mail", "telefono", "materia", "curso_actual", "curso_deseado", "genero", "fecha", "vencimiento", "activo"]
DIAS_VENCIMIENTO = 15

if not os.path.exists(ARCHIVO):
    pd.DataFrame(columns=COLUMNAS).to_csv(ARCHIVO, index=False)

def cargar_datos():
    df = pd.read_csv(ARCHIVO)
    if len(df) > 0:
        df["vencimiento"] = pd.to_datetime(df["vencimiento"], format="mixed")
        vencidos = df["vencimiento"] < pd.Timestamp.now()
        df.loc[vencidos, "activo"] = False
        df.to_csv(ARCHIVO, index=False)
    return df

st.markdown("<p style='color:#6b7280; font-size:1rem; margin-bottom:0;'>Facultad de Ingeniería - UBA</p>", unsafe_allow_html=True)
st.title("Cambio de Curso")

# ─── Sección 1: Cargar pedido ────────────────────────────────────────────────
st.divider()
st.header("📋 Cargar mi pedido")

with st.form("form_pedido"):
    nombre = st.text_input("Nombre")

    col_padron, col_iniciales = st.columns([2, 1])
    with col_padron:
        padron = st.text_input("Padrón")
    with col_iniciales:
        iniciales = st.text_input("Iniciales (ej: JP)")

    col_mail, col_tel = st.columns([3, 2])
    with col_mail:
        mail = st.text_input("Mail")
    with col_tel:
        telefono = st.text_input("Teléfono (opcional)")

    materia = st.selectbox("Materia", MATERIAS)

    col_actual, col_deseado = st.columns(2)
    with col_actual:
        curso_actual = st.text_input("Curso actual (ej: Curso A - Turno mañana)")
    with col_deseado:
        curso_deseado = st.text_input("Curso deseado (ej: Curso B - Turno tarde)")

    genero = st.selectbox("Género", ["Prefiero no decir", "Femenino", "Masculino", "Otro"])
    acepto = st.checkbox("Acepto que mis datos de contacto sean visibles para otros usuarios que busquen cambio de curso")

    enviado = st.form_submit_button("Enviar pedido", use_container_width=True)

    if enviado:
        if not nombre or not padron or not iniciales or not mail or not materia or not curso_actual or not curso_deseado:
            st.error("Por favor completá todos los campos obligatorios.")
        elif not padron.strip().isdigit():
            st.error("El Padrón debe contener solo números.")
        elif not acepto:
            st.error("Debés aceptar que tus datos sean visibles para continuar.")
        else:
            df = cargar_datos()
            fecha = datetime.now()
            vencimiento = fecha + timedelta(days=DIAS_VENCIMIENTO)
            nueva_fila = pd.DataFrame([{
                "padron": padron.strip(),
                "iniciales": iniciales.strip().upper(),
                "nombre": nombre,
                "mail": mail,
                "telefono": telefono,
                "materia": materia,
                "curso_actual": curso_actual,
                "curso_deseado": curso_deseado,
                "genero": genero,
                "fecha": fecha.strftime("%Y-%m-%d %H:%M"),
                "vencimiento": vencimiento.strftime("%Y-%m-%d %H:%M"),
                "activo": True,
            }])
            df = pd.concat([df, nueva_fila], ignore_index=True)
            df.to_csv(ARCHIVO, index=False)
            st.success("¡Pedido enviado! Para darte de baja cuando quieras, usá tu Padrón e Iniciales.")

# ─── Sección 2: Buscar pedidos compatibles ───────────────────────────────────
st.divider()
st.header("🔍 Buscar pedidos compatibles")

with st.form("form_busqueda"):
    buscar_materia = st.selectbox("Materia que querés buscar", MATERIAS)

    col_bact, col_bdes = st.columns(2)
    with col_bact:
        buscar_curso_actual = st.text_input("Curso actual de la persona que buscás (ej: Curso B - Turno tarde)")
    with col_bdes:
        buscar_curso_deseado = st.text_input("Curso deseado de la persona que buscás (ej: Curso A - Turno mañana)")

    buscar = st.form_submit_button("Buscar", use_container_width=True)

if buscar:
    if not buscar_materia:
        st.error("Ingresá al menos la materia para buscar.")
    else:
        df = cargar_datos()
        activos = df[df["activo"] == True].copy()

        resultado = activos[
            activos["materia"].str.lower().str.contains(buscar_materia.strip().lower())
        ]

        if buscar_curso_actual.strip():
            resultado = resultado[
                resultado["curso_actual"].str.lower().str.contains(buscar_curso_actual.strip().lower())
            ]

        if buscar_curso_deseado.strip():
            resultado = resultado[
                resultado["curso_deseado"].str.lower().str.contains(buscar_curso_deseado.strip().lower())
            ]

        if resultado.empty:
            st.info("No se encontraron pedidos compatibles.")
        else:
            st.success(f"Se encontraron {len(resultado)} pedido(s):")
            for _, row in resultado.iterrows():
                with st.expander(f"{row['nombre']} — {row['materia']}"):
                    st.markdown(f"**Curso actual:** {row['curso_actual']}")
                    st.markdown(f"**Curso deseado:** {row['curso_deseado']}")
                    st.markdown(f"**Género:** {row['genero']}")
                    st.markdown(f"**Mail:** {row['mail']}")
                    if row['telefono']:
                        st.markdown(f"**Teléfono:** {row['telefono']}")
                    st.markdown(f"**Publicado:** {row['fecha']} — Vence: {str(row['vencimiento'])[:16]}")

# ─── Sección 3: Dar de baja ──────────────────────────────────────────────────
st.divider()
st.header("🗑️ Dar de baja mi pedido")

with st.form("form_baja"):
    col_bp, col_bi = st.columns(2)
    with col_bp:
        baja_padron = st.text_input("Padrón")
    with col_bi:
        baja_iniciales = st.text_input("Iniciales")
    baja = st.form_submit_button("Dar de baja", use_container_width=True)

    if baja:
        if not baja_padron.strip() or not baja_iniciales.strip():
            st.error("Ingresá tu Padrón e Iniciales.")
        else:
            df = cargar_datos()
            mask = (
                (df["padron"].astype(str) == baja_padron.strip()) &
                (df["iniciales"].str.upper() == baja_iniciales.strip().upper()) &
                (df["activo"] == True)
            )
            if mask.sum() == 0:
                st.error("No se encontró un pedido activo con ese Padrón e Iniciales.")
            else:
                df.loc[mask, "activo"] = False
                df.to_csv(ARCHIVO, index=False)
                st.success("Tu pedido fue dado de baja correctamente.")
