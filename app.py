import streamlit as st
import pandas as pd
import os
import uuid
from datetime import datetime, timedelta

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

st.title("Cambio de Curso")

st.header("Cargar mi pedido")

with st.form("form_pedido"):
    nombre = st.text_input("Nombre")
    mail = st.text_input("Mail")
    telefono = st.text_input("Teléfono (opcional)")
    materia = st.text_input("Materia (ej: Análisis Matemático II)")
    curso_actual = st.text_input("Curso actual (ej: Curso A - Turno mañana)")
    curso_deseado = st.text_input("Curso deseado (ej: Curso B - Turno tarde)")
    genero = st.selectbox("Género", ["Prefiero no decir", "Femenino", "Masculino", "Otro"])
    acepto = st.checkbox("Acepto que mis datos de contacto sean visibles para otros usuarios que busquen cambio de curso")

    enviado = st.form_submit_button("Enviar pedido")

    if enviado:
        if not acepto:
            st.error("Necesitás aceptar que tus datos sean visibles para poder cargar el pedido.")
        elif not nombre or not mail or not materia or not curso_actual or not curso_deseado:
            st.error("Completá al menos nombre, mail, materia, curso actual y curso deseado.")
        else:
            df = cargar_datos()
            nuevo_id = str(uuid.uuid4())[:8]
            ahora = datetime.now()
            nuevo = pd.DataFrame([{
                "id": nuevo_id,
                "nombre": nombre,
                "mail": mail,
                "telefono": telefono,
                "materia": materia,
                "curso_actual": curso_actual,
                "curso_deseado": curso_deseado,
                "genero": genero,
                "fecha": ahora.strftime("%Y-%m-%d %H:%M"),
                "vencimiento": (ahora + timedelta(days=DIAS_VENCIMIENTO)).strftime("%Y-%m-%d %H:%M"),
                "activo": True
            }])
            df = pd.concat([df, nuevo], ignore_index=True)
            df.to_csv(ARCHIVO, index=False)
            st.success("¡Pedido cargado con éxito!")
            st.warning(f"⚠️ Guardá este código, lo necesitás para darte de baja después: **{nuevo_id}**")
            st.info(f"Tu pedido va a expirar automáticamente el {(ahora + timedelta(days=DIAS_VENCIMIENTO)).strftime('%d/%m/%Y')} si no lo das de baja antes.")

st.divider()
st.header("Buscar un cambio")

df = cargar_datos()
activos = df[df["activo"] == True] if len(df) > 0 else df

import streamlit as st
import pandas as pd
import os
import uuid
from datetime import datetime, timedelta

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

st.title("Cambio de Curso")

st.header("Cargar mi pedido")

with st.form("form_pedido"):
    nombre = st.text_input("Nombre")
    mail = st.text_input("Mail")
    telefono = st.text_input("Teléfono (opcional)")
    materia = st.text_input("Materia (ej: Análisis Matemático II)")
    curso_actual = st.text_input("Curso actual (ej: Curso A - Turno mañana)")
    curso_deseado = st.text_input("Curso deseado (ej: Curso B - Turno tarde)")
    genero = st.selectbox("Género", ["Prefiero no decir", "Femenino", "Masculino", "Otro"])
    acepto = st.checkbox("Acepto que mis datos de contacto sean visibles para otros usuarios que busquen cambio de curso")

    enviado = st.form_submit_button("Enviar pedido")

    if enviado:
        if not acepto:
            st.error("Necesitás aceptar que tus datos sean visibles para poder cargar el pedido.")
        elif not nombre or not mail or not materia or not curso_actual or not curso_deseado:
            st.error("Completá al menos nombre, mail, materia, curso actual y curso deseado.")
        else:
            df = cargar_datos()
            nuevo_id = str(uuid.uuid4())[:8]
            ahora = datetime.now()
            nuevo = pd.DataFrame([{
                "id": nuevo_id,
                "nombre": nombre,
                "mail": mail,
                "telefono": telefono,
                "materia": materia,
                "curso_actual": curso_actual,
                "curso_deseado": curso_deseado,
                "genero": genero,
                "fecha": ahora.strftime("%Y-%m-%d %H:%M"),
                "vencimiento": (ahora + timedelta(days=DIAS_VENCIMIENTO)).strftime("%Y-%m-%d %H:%M"),
                "activo": True
            }])
            df = pd.concat([df, nuevo], ignore_index=True)
            df.to_csv(ARCHIVO, index=False)
            st.success("¡Pedido cargado con éxito!")
            st.warning(f"⚠️ Guardá este código, lo necesitás para darte de baja después: **{nuevo_id}**")
            st.info(f"Tu pedido va a expirar automáticamente el {(ahora + timedelta(days=DIAS_VENCIMIENTO)).strftime('%d/%m/%Y')} si no lo das de baja antes.")

st.divider()
st.header("Buscar un cambio")

df = cargar_datos()
activos = df[df["activo"] == True] if len(df) > 0 else df