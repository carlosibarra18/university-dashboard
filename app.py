
#UNIVERSITY STUDENT DATA DASHBOARD
# Students: Jose Insignares and Carlos Ibarra
# Course: Data Mining - Universidad de la Costa
# Professor: José Escorcia-Gutiérrez, Ph.D.
# ===============================================

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# CONFIGURACIÓN DE LA PÁGINA

st.set_page_config(
    page_title="University Student Dashboard",
    layout="wide",
    page_icon="🎓"
)

st.title("🎓 University Student Data Dashboard")
st.write("Análisis interactivo de admisión, retención y satisfacción estudiantil.")


# CARGAR DATASET

@st.cache_data
def load_data():
    df = pd.read_csv("university_student_data.csv")
    df = df.dropna()
    if "Enrolled" in df.columns:
        df = df[df["Enrolled"] > 0]
    return df

df = load_data()

st.success("✅ Dataset cargado correctamente.")
st.write("Vista previa de los datos:")
st.dataframe(df.head())


# FILTROS INTERACTIVOS (solo Año y Término)
st.sidebar.header("🔍 Filtros")

years = st.sidebar.multiselect(
    "Selecciona año(s):",
    df["Year"].unique(),
    default=df["Year"].unique()
)

terms = st.sidebar.multiselect(
    "Selecciona término(s):",
    df["Term"].unique(),
    default=df["Term"].unique()
)

# Aplicar filtros al DataFrame
filtered_df = df[
    (df["Year"].isin(years)) &
    (df["Term"].isin(terms))
]


# KPI / MÉTRICAS PRINCIPALES

col1, col2, col3 = st.columns(3)
col1.metric("Promedio Retención", f"{filtered_df['Retention Rate (%)'].mean():.2f}%")
col2.metric("Promedio Satisfacción", f"{filtered_df['Student Satisfaction (%)'].mean():.2f}")
col3.metric("Total Matrículas", f"{filtered_df['Enrolled'].sum()}")

st.divider()


# GRÁFICO 1: TENDENCIA DE RETENCIÓN

st.subheader("📈 Retention Rate Trends Over Time")
fig1, ax1 = plt.subplots()
sns.lineplot(
    data=filtered_df.groupby("Year")["Retention Rate (%)"].mean().reset_index(),
    x="Year",
    y="Retention Rate (%)",
    marker="o",
    ax=ax1,
    color="royalblue"
)
ax1.set_title("Retention Rate by Year")
st.pyplot(fig1)


# GRÁFICO 2: SATISFACCIÓN POR AÑO
st.subheader("😊 Student Satisfaction by Year")
fig2, ax2 = plt.subplots()
sns.barplot(
    data=filtered_df.groupby("Year")["Student Satisfaction (%)"].mean().reset_index(),
    x="Year",
    y="Student Satisfaction (%)",
    palette="viridis",
    ax=ax2
)
ax2.set_title("Average Satisfaction per Year")
st.pyplot(fig2)


# GRÁFICO 3: COMPARACIÓN ENTRE TÉRMINOS
st.subheader("📊 Retention Rate Comparison by Term")
fig3, ax3 = plt.subplots()
sns.boxplot(
    data=filtered_df,
    x="Term",
    y="Retention Rate (%)",
    palette="Set2",
    ax=ax3
)
ax3.set_title("Retention Rate by Academic Term")
st.pyplot(fig3)


# GRÁFICO 4: RELACIÓN ENTRE SOLICITUDES Y MATRÍCULAS
st.subheader("📚 Applications vs Enrollments")
fig4, ax4 = plt.subplots()
sns.scatterplot(
    data=filtered_df,
    x="Applications",
    y="Enrolled",
    hue="Term",
    style="Term",
    ax=ax4
)
ax4.set_title("Applications vs Enrollments by Term")
st.pyplot(fig4)


# CONCLUSIÓN
st.divider()
st.write("Conclusión")
st.write("""
El dashboard muestra las tendencias de retención, satisfacción y matrícula a lo largo del tiempo.
Se observa una mejora constante en la tasa de retención y un incremento gradual en la satisfacción estudiantil.
Estos datos pueden ayudar a identificar los periodos o estrategias académicas que contribuyen a mantener
una mayor permanencia y satisfacción en los estudiantes.
""")
