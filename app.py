import streamlit as st
import numpy as np
import plotly.express as px
import pandas as pd

# ===== CONFIGURACIÓN DE LA PÁGINA =====

st.set_page_config(
    page_title="ViralGrowth Simulator",
    page_icon="🚀",
    layout="wide"
)

# ===== ESTILOS PERSONALIZADOS =====

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #0F172A 0%,
        #1E293B 50%,
        #0B1120 100%
    );
}

/* ===== FÓRMULAS MATEMÁTICAS ===== */

.katex,
.katex *,
.katex-display,
.katex-display * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
    opacity: 1 !important;
}

/* ===== TÍTULOS ===== */

h1 {
    color: white !important;
    text-align: center;
    font-weight: 700;
}

h2, h3 {
    color: #E2E8F0 !important;
}

/* ===== TEXTO ===== */

p, li {
    color: #CBD5E1;
}

/* ===== TARJETAS DE KPIs ===== */

[data-testid="stMetric"] {
    background-color: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
}

/* ===== BOTÓN DEL SIMULADOR ===== */

.stButton > button {
    width: 100%;
    height: 50px;
    border-radius: 12px;

    background: linear-gradient(
        90deg,
        #38BDF8,
        #0EA5E9
    ) !important;

    color: white !important;

    border: none;
    font-size: 18px;
    font-weight: bold;

    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #0EA5E9,
        #0284C7
    ) !important;

    color: white !important;
}

/* ===== FOOTER ===== */

.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 13px;
    margin-top: 30px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)

# ===== TÍTULO =====

st.title("🚀 ViralGrowth Simulator")

st.write(
    "Simulador de crecimiento de emprendimientos digitales mediante ecuaciones diferenciales logísticas."
)

# ===== MODELO MATEMÁTICO =====

st.markdown("---")

st.subheader("📘 Modelo Matemático Utilizado")

st.latex(r"\frac{dP}{dt}=rP\left(1-\frac{P}{K}\right)")

st.write("""
**Donde:**

- **P(t):** Número de clientes en el tiempo.
- **r:** Tasa de crecimiento.
- **K:** Capacidad máxima del mercado.
- **dP/dt:** Velocidad de crecimiento de los clientes.

Este modelo permite simular cómo crece una startup digital hasta alcanzar la saturación del mercado.
""")

st.markdown("---")

# ===== ENTRADAS =====

col_a, col_b = st.columns(2)

with col_a:

    P0 = st.number_input(
        "👥 Clientes actuales (P0)",
        value=100,
        min_value=1
    )

with col_b:

    K = st.number_input(
        "🌎 Capacidad máxima del mercado (K)",
        value=1000,
        min_value=100
    )

st.subheader("📈 Escenarios de Crecimiento")

escenario = st.radio(
    "Seleccione un escenario:",
    ["Pesimista", "Normal", "Viral"],
    horizontal=True
)

# ===== TASAS DE CRECIMIENTO =====

if escenario == "Pesimista":
    r = 0.10

elif escenario == "Normal":
    r = 0.30

else:
    r = 0.60

st.info(f"📌 Tasa de crecimiento utilizada (r): {r}")

meses = st.slider(
    "📅 Meses a proyectar",
    1,
    24,
    12
)

# ===== SIMULACIÓN =====

if st.button("🚀 Simular crecimiento"):

    st.success(f"Escenario seleccionado: {escenario}")

    # Tiempo

    t = np.linspace(0, meses, 100)

    # Modelo logístico

    P = K / (1 + ((K - P0) / P0) * np.exp(-r * t))

    df = pd.DataFrame({
        "Mes": t,
        "Clientes": P
    })

    # ===== KPIs =====

    clientes_finales = int(P[-1])

    crecimiento = ((clientes_finales - P0) / P0) * 100

    porcentaje_mercado = (clientes_finales / K) * 100

    # Tiempo para llegar al 50% del mercado

    mitad_mercado = K * 0.5

    indices_50 = np.where(P >= mitad_mercado)[0]

    if len(indices_50) > 0:

        tiempo_50 = t[indices_50[0]]

        tiempo_50_texto = f"{tiempo_50:.1f} meses"

    else:

        tiempo_50_texto = "No alcanzado"

    # ===== RESULTADOS =====

    st.markdown("---")

    st.subheader("📊 Indicadores Clave (KPIs)")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "👥 Clientes Proyectados",
            clientes_finales
        )

    with col2:

        st.metric(
            "📈 Crecimiento",
            f"{crecimiento:.1f}%"
        )

    with col3:

        st.metric(
            "🌎 Mercado Alcanzado",
            f"{porcentaje_mercado:.1f}%"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    col4, col5, col6 = st.columns([1, 2, 1])

    with col5:

        st.metric(
            "⏳ Tiempo para llegar al 50% del mercado",
            tiempo_50_texto
        )

    # ===== GRÁFICO =====

    st.markdown("---")

    fig = px.line(
        df,
        x="Mes",
        y="Clientes",
        title=f"Crecimiento Logístico - Escenario {escenario}",
        markers=True
    )

    fig.update_layout(
        template="plotly_dark",
        xaxis_title="Meses",
        yaxis_title="Número de Clientes",
        title_x=0.5
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
