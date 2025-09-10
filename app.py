import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Excel", layout="wide")

st.title("📊 Dashboard interactivo desde Excel")

# Subir archivo
st.sidebar.header("📂 Subir archivo")
uploaded_file = st.sidebar.file_uploader("Selecciona un archivo Excel", type=["xlsx", "xls"])

# Si no se sube nada, usamos el archivo de ejemplo
if uploaded_file is None:
    uploaded_file = "ejemplo.xlsx"
    st.sidebar.info("Usando archivo de ejemplo: ejemplo.xlsx")

# Leer datos
df = pd.read_excel(uploaded_file)

st.subheader("👀 Vista previa de los datos")
st.dataframe(df.head())

# Selección de columnas
st.sidebar.header("⚙️ Configuración de gráficos")
col_x = st.sidebar.selectbox("Selecciona la columna X", df.columns)
col_y = st.sidebar.selectbox("Selecciona la columna Y", df.columns)
col_color = st.sidebar.selectbox("Columna para color (opcional)", [None] + list(df.columns))

# Gráfico de barras
st.subheader("📌 Gráfico de Barras")
if col_color:
    fig_bar = px.bar(df, x=col_x, y=col_y, color=col_color)
else:
    fig_bar = px.bar(df, x=col_x, y=col_y)
st.plotly_chart(fig_bar, use_container_width=True)

# Gráfico de líneas
st.subheader("📈 Gráfico de Líneas")
if col_color:
    fig_line = px.line(df, x=col_x, y=col_y, color=col_color)
else:
    fig_line = px.line(df, x=col_x, y=col_y)
st.plotly_chart(fig_line, use_container_width=True)

# Gráfico de dispersión
st.subheader("🔵 Gráfico de Dispersión")
if col_color:
    fig_scatter = px.scatter(df, x=col_x, y=col_y, color=col_color, size=df[col_y])
else:
    fig_scatter = px.scatter(df, x=col_x, y=col_y, size=df[col_y])
st.plotly_chart(fig_scatter, use_container_width=True)
