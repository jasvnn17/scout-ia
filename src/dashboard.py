import json
from pathlib import Path

import pandas as pd
import streamlit as st

# =========================================
# CONFIGURACIÓN
# =========================================

st.set_page_config(
    page_title="Scout-IA Dashboard",
    page_icon="⚽",
    layout="wide"
)

RUTA_LOGS = Path(__file__).resolve().parent.parent / "logs" / "logs.jsonl"


# =========================================
# CARGAR LOGS
# =========================================

registros = []

with open(RUTA_LOGS, "r", encoding="utf-8") as archivo:

    for linea in archivo:
        registros.append(json.loads(linea))

df = pd.DataFrame(registros)


# =========================================
# TÍTULO
# =========================================

st.title("⚽ Dashboard de Observabilidad - Scout IA")

st.write(
    "Monitoreo del agente inteligente utilizando métricas de observabilidad y trazabilidad."
)


# =========================================
# MÉTRICAS
# =========================================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Ejecuciones",
    len(df)
)

col2.metric(
    "Latencia promedio",
    f"{df['latencia_segundos'].mean():.2f} s"
)

col3.metric(
    "Memoria promedio",
    f"{df['memoria_mb'].mean():.2f} MB"
)

col4.metric(
    "Errores",
    int(df["errores"].sum())
)


# =========================================
# CONSISTENCIA
# =========================================

consistencia = (
    df["respuesta_generada"].sum()
    / len(df)
) * 100

st.metric(
    "Consistencia",
    f"{consistencia:.2f}%"
)


# =========================================
# GRÁFICOS
# =========================================

st.subheader("⏱️ Latencia por ejecución")

st.line_chart(df["latencia_segundos"])


st.subheader("💾 Memoria utilizada")

st.line_chart(df["memoria_mb"])


st.subheader("⚽ Jugadores recuperados")

st.bar_chart(df["jugadores_recuperados"])


st.subheader("❌ Errores")

st.bar_chart(df["errores"])


# =========================================
# TABLA
# =========================================

st.subheader("📋 Registros de ejecución")

st.dataframe(df, use_container_width=True)