import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(layout="wide")

st.title("📊 Dashboard Autoestima - Adolescentes")

# Cargar datos
df = pd.read_excel("Matriz autoestima ALPHA ADOLESC.xlsx")
df.columns = [c.strip() for c in df.columns]

# Detectar columnas clave
genero = [c for c in df.columns if "genero" in c.lower() or "género" in c.lower() or "sexo" in c.lower()][0]
comunidad = [c for c in df.columns if "comunidad" in c.lower()][0]

# Detectar preguntas
items_autoestima = [c for c in df.columns if c.lower().startswith("p")]

# Puntaje total
df["AUTOESTIMA_TOTAL"] = df[items_autoestima].sum(axis=1)

# Filtros
col1, col2 = st.columns(2)

with col1:
    filtro_genero = st.multiselect(
        "Filtrar por género",
        df[genero].dropna().unique(),
        default=df[genero].dropna().unique()
    )

with col2:
    filtro_comunidad = st.multiselect(
        "Filtrar por comunidad",
        df[comunidad].dropna().unique(),
        default=df[comunidad].dropna().unique()
    )

df = df[df[genero].isin(filtro_genero)]
df = df[df[comunidad].isin(filtro_comunidad)]

# Indicadores
st.subheader("Indicadores generales")
k1, k2 = st.columns(2)
k1.metric("Total adolescentes", len(df))
k2.metric("Autoestima promedio", round(df["AUTOESTIMA_TOTAL"].mean(), 2))

# Distribución
st.subheader("Distribución")
c1, c2 = st.columns(2)

with c1:
    fig = px.histogram(df, x=genero, title="Cantidad por género")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.histogram(df, x=comunidad, title="Cantidad por comunidad")
    st.plotly_chart(fig, use_container_width=True)

# Autoestima por comunidad
st.subheader("Autoestima por comunidad")
auto_com = df.groupby(comunidad)["AUTOESTIMA_TOTAL"].mean().reset_index()
fig = px.bar(auto_com, x=comunidad, y="AUTOESTIMA_TOTAL")
st.plotly_chart(fig, use_container_width=True)

# Distribución general
st.subheader("Distribución de autoestima")
fig = px.histogram(df, x="AUTOESTIMA_TOTAL")
st.plotly_chart(fig, use_container_width=True)

# Tabla
st.subheader("Base de datos filtrada")
st.dataframe(df)