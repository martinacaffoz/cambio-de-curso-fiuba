import streamlit as st
import pandas as pd
import os
from datetime import datetime

ARCHIVO = "pedidos.csv"
COLUMNAS = ["nombre", "mail", "telefono", "materia", "curso_actual", "curso_deseado", "genero", "fecha"]

if not os.path.exists(ARCHIVO):
    pd.DataFrame(columns=COLUMNAS).to_csv(ARCHIVO, index=False)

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
            df = pd.read_csv(ARCHIVO)
            nuevo = pd.DataFrame([{
                "nombre": nombre,
                "mail": mail,
                "telefono": telefono,
                "materia": materia,
                "curso_actual": curso_actual,
                "curso_deseado": curso_deseado,
                "genero": genero,
                "fecha": datetime.now().strftime("%Y-%m-%d %H:%M")
            }])
            df = pd.concat([df, nuevo], ignore_index=True)
            df.to_csv(ARCHIVO, index=False)
            st.success("¡Pedido cargado con éxito!")