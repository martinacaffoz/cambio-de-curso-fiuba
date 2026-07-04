import streamlit as st

st.set_page_config(
    page_title="Cambio de Curso - FIUBA",
    page_icon="🎓",
    layout="centered",
)

import pandas as pd
import os
import uuid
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
COLUMNAS = ["id", "nombre", "mail", "telefono", "materia", "curso_actual", "curso_deseado", "genero", "fecha", "vencimiento", "activo"]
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
st.header("Cargar mi pedido")

with st.form("form_pedido"):
    nombre = st.text_input("Nombre")
    mail = st.text_input("Mail")
    telefono = st.text_input("Teléfono (opcional)")
    materia = st.selectbox("Materia", MATERIAS)
    curso_actual = st.text_input("Curso actual (ej: Curso A - Turno mañana)")
    curso_deseado = st.text_input("Curso deseado (ej: Curso B - Turno tarde)")
    genero = st.selectbox("Género", ["Prefiero no decir", "Femenino", "Masculino", "Otro"])
    acepto = st.checkbox("Acepto que mis datos de contacto sean visibles para otros usuarios que busquen cambio de curso")

    enviado = st.form_submit_button("Enviar pedido")

    if enviado:
        if not nombre or not mail or not materia or not curso_actual or not curso_deseado:
            st.error("Por favor completá todos los campos obligatorios.")
        elif not acepto:
            st.error("Debés aceptar que tus datos sean visibles para continuar.")
        else:
            df = cargar_datos()
            nuevo_id = str(uuid.uuid4())[:8].upper()
            fecha = datetime.now()
            vencimiento = fecha + timedelta(days=DIAS_VENCIMIENTO)
            nueva_fila = pd.DataFrame([{
                "id": nuevo_id,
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
            st.success(f"¡Pedido enviado! Tu código de baja es: **{nuevo_id}**. Guardalo para poder darte de baja cuando quieras.")

# ─── Sección 2: Buscar pedidos compatibles ───────────────────────────────────
st.header("Buscar pedidos compatibles")

with st.form("form_busqueda"):
    buscar_materia = st.selectbox("Materia que querés buscar", MATERIAS)
    buscar_curso_actual = st.text_input("Curso actual de la persona que buscás (ej: Curso B - Turno tarde)")
    buscar_curso_deseado = st.text_input("Curso deseado de la persona que buscás (ej: Curso A - Turno mañana)")
    buscar = st.form_submit_button("Buscar")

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
                    st.write(f"**Curso actual:** {row['curso_actual']}")
                    st.write(f"**Curso deseado:** {row['curso_deseado']}")
                    st.write(f"**Género:** {row['genero']}")
                    st.write(f"**Mail:** {row['mail']}")
                    if row['telefono']:
                        st.write(f"**Teléfono:** {row['telefono']}")
                    st.write(f"**Publicado:** {row['fecha']} — Vence: {str(row['vencimiento'])[:16]}")

# ─── Sección 3: Dar de baja ──────────────────────────────────────────────────
st.header("Dar de baja mi pedido")

with st.form("form_baja"):
    codigo_baja = st.text_input("Ingresá tu código de baja")
    baja = st.form_submit_button("Dar de baja")

    if baja:
        if not codigo_baja.strip():
            st.error("Ingresá tu código de baja.")
        else:
            df = cargar_datos()
            mask = (df["id"] == codigo_baja.strip().upper()) & (df["activo"] == True)
            if mask.sum() == 0:
                st.error("No se encontró un pedido activo con ese código.")
            else:
                df.loc[mask, "activo"] = False
                df.to_csv(ARCHIVO, index=False)
                st.success("Tu pedido fue dado de baja correctamente.")
