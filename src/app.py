# src/app.py — Dashboard-Pro-Producao
# Ponto de entrada principal do dashboard em Streamlit.
#
# Estilo: Data-Dense Dashboard (industrial, compacto, legivel).
# Executar: streamlit run src/app.py

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import (
    AZUL_PROFUNDO, AZUL_MEDIO, AZUL_CLARO,
    CINZA_CARBONO, CINZA_MEDIO, CINZA_CLARO,
    LARANJA_ALERTA, LARANJA_CLARO, VERDE_SUCESSO,
    FUNDO_GERAL, FUNDO_CARD, FUNDO_SIDEBAR,
    BORDER_CARD, BORDER_SUBTLE,
    TEXTO_PRINCIPAL, TEXTO_SECUNDARIO, TEXTO_TERTIARIO,
    TEXTO_INVERSO, TEXTO_SIDEBAR, TEXTO_SIDEBAR_ATIVO,
    KPI_META, KPI_ALERTA,
    CORES_GRAFICOS, CHART_TEMPLATE,
    FONT_FAMILY, FONT_MONO,
)

# ── Configuracao da pagina ──────────────────────────────────────────────
st.set_page_config(
    page_title="Pro-Producao | Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS completo ────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fira+Sans:wght@300;400;500;600;700&family=Fira+Code:wght@400;500&display=swap');

/* ── Reset e base ── */
.stApp {{
    font-family: {FONT_FAMILY};
    background: {FUNDO_GERAL};
}}
section[data-testid="stSidebar"] {{
    background: {FUNDO_SIDEBAR} !important;
    border-right: none !important;
}}
section[data-testid="stSidebar"] * {{
    color: {TEXTO_SIDEBAR} !important;
    font-family: {FONT_FAMILY} !important;
}}
section[data-testid="stSidebar"] .stMarkdown h1,
section[data-testid="stSidebar"] .stMarkdown h2,
section[data-testid="stSidebar"] .stMarkdown h3 {{
    color: {TEXTO_INVERSO} !important;
    font-size: 0.8rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    font-weight: 600 !important;
    margin-bottom: 0.5rem !important;
}}
section[data-testid="stSidebar"] label {{
    color: {TEXTO_SIDEBAR} !important;
    font-size: 0.78rem !important;
    font-weight: 500 !important;
}}
section[data-testid="stSidebar"] [data-baseweb="select"] > div {{
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 6px !important;
}}
section[data-testid="stSidebar"] [data-baseweb="select"] input {{
    background: transparent !important;
    border: none !important;
    color: #FFFFFF !important;
}}
section[data-testid="stSidebar"] [data-baseweb="tag"] {{
    background: {AZUL_CLARO} !important;
    border: none !important;
    color: {TEXTO_INVERSO} !important;
    border-radius: 4px !important;
    font-size: 0.75rem !important;
}}
section[data-testid="stSidebar"] [data-baseweb="tag"] span {{
    color: {TEXTO_INVERSO} !important;
}}
section[data-testid="stSidebar"] hr {{
    border-color: {AZUL_MEDIO} !important;
}}

/* ── Header principal ── */
header[data-testid="stHeader"] {{
    background: transparent !important;
}}
.main .block-container {{
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    max-width: 1200px !important;
}}

/* ── Titulo ── */
h1[data-testid="stTitle"] {{
    font-family: {FONT_FAMILY} !important;
    font-size: 1.6rem !important;
    font-weight: 700 !important;
    color: {TEXTO_PRINCIPAL} !important;
    letter-spacing: -0.02em !important;
    margin-bottom: 0.15rem !important;
    line-height: 1.2 !important;
}}
.title-sub {{
    font-size: 0.82rem;
    color: {TEXTO_SECUNDARIO};
    font-weight: 400;
    margin-bottom: 1.5rem;
    line-height: 1.5;
}}

/* ── Secoes ── */
h3 {{
    font-size: 0.72rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
    color: #1E293B !important;
    font-weight: 700 !important;
    margin-top: 1.8rem !important;
    margin-bottom: 0.8rem !important;
    padding-bottom: 0.4rem !important;
    border-bottom: 1px solid #E2E8F0 !important;
}}
section[data-testid="stMarkdownContainer"] h3,
div[data-testid="stMarkdownContainer"] h3,
.stMarkdown h3 {{
    color: #1E293B !important;
    font-weight: 700 !important;
}}
section[data-testid="stMainBlockContainer"] h3 {{
    font-size: 0.85rem !important;
    font-weight: 600 !important;
    color: {TEXTO_PRINCIPAL} !important;
    margin-bottom: 0.5rem !important;
}}

/* ── KPI Cards ── */
.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin-bottom: 1.5rem;
}}
.kpi-card {{
    background: {FUNDO_CARD};
    border: 1px solid {BORDER_CARD};
    border-radius: 8px;
    padding: 14px 14px;
    position: relative;
    overflow: hidden;
}}
.kpi-card::before {{
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 3px; height: 100%;
}}
.kpi-card.kpi-primary::before {{ background: {AZUL_MEDIO}; }}
.kpi-card.kpi-warning::before {{ background: {LARANJA_ALERTA}; }}
.kpi-card.kpi-success::before {{ background: {VERDE_SUCESSO}; }}
.kpi-card.kpi-info::before {{ background: {AZUL_CLARO}; }}
.kpi-label {{
    font-size: 0.62rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: {TEXTO_TERTIARIO};
    font-weight: 600;
    margin-bottom: 6px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}}
.kpi-value {{
    font-family: {FONT_MONO};
    font-size: 1.35rem;
    font-weight: 600;
    color: {TEXTO_PRINCIPAL};
    line-height: 1.2;
    white-space: nowrap;
}}
.kpi-sub {{
    font-size: 0.7rem;
    color: {TEXTO_TERTIARIO};
    margin-top: 4px;
}}
.kpi-sub .up {{ color: {VERDE_SUCESSO}; font-weight: 500; }}
.kpi-sub .down {{ color: {LARANJA_ALERTA}; font-weight: 500; }}

/* ── Cards de grafico ── */
.chart-card {{
    background: {FUNDO_CARD};
    border: 1px solid {BORDER_CARD};
    border-radius: 8px;
    padding: 18px 20px 10px;
    margin-bottom: 12px;
}}
.chart-title {{
    font-size: 0.78rem;
    font-weight: 600;
    color: {TEXTO_PRINCIPAL};
    margin-bottom: 2px;
}}
.chart-subtitle {{
    font-size: 0.68rem;
    color: {TEXTO_TERTIARIO};
    margin-bottom: 10px;
}}

/* ── Tabela ── */
[data-testid="stDataFrame"] {{
    border: 1px solid {BORDER_CARD} !important;
    border-radius: 8px !important;
    overflow: hidden !important;
}}
[data-testid="stDataFrame"] th {{
    background: {FUNDO_GERAL} !important;
    font-size: 0.7rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
    color: {TEXTO_SECUNDARIO} !important;
    font-weight: 600 !important;
}}
[data-testid="stDataFrame"] td {{
    font-size: 0.78rem !important;
    color: {TEXTO_PRINCIPAL} !important;
}}

/* ── Alerta vazio ── */
.stAlert {{
    border-radius: 8px !important;
    font-size: 0.82rem !important;
}}

/* ── Rodape ── */
.footer {{
    text-align: center;
    padding: 1.2rem 0 0.5rem;
    border-top: 1px solid {BORDER_CARD};
    margin-top: 2rem;
}}
.footer p {{
    font-size: 0.7rem;
    color: {TEXTO_TERTIARIO};
    margin: 2px 0;
}}

/* ── Responsivo ── */
@media (max-width: 768px) {{
    .kpi-grid {{
        grid-template-columns: repeat(2, 1fr);
    }}
}}
</style>
""", unsafe_allow_html=True)


# ── Carregamento de dados ───────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/producao_ficticia.csv")
    df["data"] = pd.to_datetime(df["data"])
    # Eficiencia = produzido / (produzido + tempo_parada_normalizado)
    df["eficiencia"] = df["quantidade_produzida"] / (
        df["quantidade_produzida"] + df["duracao_parada_min"]
    )
    return df


df = load_data()

# ── Header ──────────────────────────────────────────────────────────────
st.markdown(
    f'<h1 data-testid="stTitle">Pro-Producao</h1>'
    f'<p class="title-sub">Painel de indicadores de producao industrial — '
    f'dados ficticios para fins de portfollio tecnico.</p>',
    unsafe_allow_html=True,
)

# ── Filtros (sidebar) ───────────────────────────────────────────────────
st.sidebar.markdown("### Filtros")

min_date = df["data"].min().date()
max_date = df["data"].max().date()

date_range = st.sidebar.date_input(
    "Periodo",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    label_visibility="visible",
)

turnos = sorted(df["turno"].unique())
turno_sel = st.sidebar.multiselect(
    "Turno", options=turnos, default=turnos,
)

linhas = sorted(df["linha_producao"].unique())
linha_sel = st.sidebar.multiselect(
    "Linha de Producao", options=linhas, default=linhas,
)

# ── Aplicar filtros ─────────────────────────────────────────────────────
df_filtrado = df[
    (df["data"].dt.date >= date_range[0])
    & (df["data"].dt.date <= date_range[1])
    & (df["turno"].isin(turno_sel))
    & (df["linha_producao"].isin(linha_sel))
]

if df_filtrado.empty:
    st.warning(
        "Nenhum registro encontrado para os filtros selecionados. "
        "Ajuste o periodo, turno ou linha de producao."
    )
    st.stop()

# ── Calculo de KPIs ─────────────────────────────────────────────────────
total_produzido = int(df_filtrado["quantidade_produzida"].sum())
total_paradas = int(df_filtrado["quantidade_paradas"].sum())
# Formatar com ponto como separador de milhar (padrao PT-BR)
total_produzido_fmt = f"{total_produzido:,}".replace(",", ".")
total_paradas_fmt = f"{total_paradas:,}".replace(",", ".")
eficiencia_media = df_filtrado["eficiencia"].mean()
registros = len(df_filtrado)

# Status da eficiencia
if eficiencia_media >= KPI_META:
    eficiencia_status = '<span class="up">Acima da meta</span>'
    kpi_class = "kpi-success"
elif eficiencia_media >= KPI_ALERTA:
    eficiencia_status = '<span class="down">Atencao</span>'
    kpi_class = "kpi-warning"
else:
    eficiencia_status = '<span class="down">Abaixo do minimo</span>'
    kpi_class = "kpi-warning"

# ── Renderizar KPIs ─────────────────────────────────────────────────────
st.markdown(f"""
<div class="kpi-grid">
    <div class="kpi-card kpi-primary">
        <div class="kpi-label">Producao Total</div>
        <div class="kpi-value">{total_produzido_fmt}</div>
        <div class="kpi-sub">unidades no periodo</div>
    </div>
    <div class="kpi-card kpi-warning">
        <div class="kpi-label">Paradas</div>
        <div class="kpi-value">{total_paradas_fmt}</div>
        <div class="kpi-sub">ocorrencias registradas</div>
    </div>
    <div class="kpi-card {kpi_class}">
        <div class="kpi-label">Eficiencia Media</div>
        <div class="kpi-value">{eficiencia_media * 100:.1f}%</div>
        <div class="kpi-sub">{eficiencia_status}</div>
    </div>
    <div class="kpi-card kpi-info">
        <div class="kpi-label">Registros</div>
        <div class="kpi-value">{registros:,}</div>
        <div class="kpi-sub">linhas filtradas</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Grafico 1: Producao ao longo do tempo ───────────────────────────────
st.markdown("### Producao ao Longo do Tempo")

df_agg = (
    df_filtrado.groupby("data")
    .agg(
        producao=("quantidade_produzida", "sum"),
        paradas=("quantidade_paradas", "sum"),
    )
    .reset_index()
)

fig_linha = go.Figure()
fig_linha.add_trace(go.Scatter(
    x=df_agg["data"],
    y=df_agg["producao"],
    mode="lines",
    name="Producao",
    line=dict(color=AZUL_MEDIO, width=2.5),
    fill="tozeroy",
    fillcolor="rgba(26, 58, 92, 0.08)",
    hovertemplate="%{x|%d/%m/%Y}<br><b>%{y:,.0f}</b> unidades<extra></extra>",
))
fig_linha.update_layout(
    height=280,
    showlegend=False,
    **CHART_TEMPLATE,
)
fig_linha.update_yaxes(range=[0, df_agg["producao"].max() * 1.1])
fig_linha.update_xaxes(
    tickformat="%d/%m",
    dtick="M1" if (date_range[1] - date_range[0]).days > 90 else None,
)
st.plotly_chart(fig_linha, use_container_width=True)

# ── Grafico 2: Paradas por motivo ───────────────────────────────────────
st.markdown("### Paradas por Motivo")

df_paradas = df_filtrado[
    df_filtrado["motivo_parada"].notna() & (df_filtrado["motivo_parada"] != "")
]
df_motivo = (
    df_paradas.groupby("motivo_parada")
    .agg(
        total=("quantidade_paradas", "sum"),
        duracao=("duracao_parada_min", "sum"),
    )
    .reset_index()
    .sort_values("total", ascending=True)
)

fig_bar = go.Figure()
fig_bar.add_trace(go.Bar(
    y=df_motivo["motivo_parada"],
    x=df_motivo["total"],
    orientation="h",
    marker_color=LARANJA_ALERTA,
    marker=dict(cornerradius=3),
    text=df_motivo["total"].astype(str),
    textposition="outside",
    textfont=dict(size=11, color=TEXTO_SECUNDARIO),
    hovertemplate="%{y}<br><b>%{x}</b> paradas<extra></extra>",
))
fig_bar.update_layout(
    height=260,
    showlegend=False,
    xaxis_title=None,
    yaxis_title=None,
    **CHART_TEMPLATE,
)
fig_bar.update_xaxes(gridcolor=BORDER_SUBTLE)
fig_bar.update_yaxes(gridcolor="rgba(0,0,0,0)")
st.plotly_chart(fig_bar, use_container_width=True)

# ── Tabela de dados ─────────────────────────────────────────────────────
st.markdown("### Registros Detalhados")

cols = [
    "data", "turno", "linha_producao",
    "quantidade_produzida", "quantidade_paradas",
    "motivo_parada", "duracao_parada_min", "eficiencia",
]
df_tab = df_filtrado[cols].copy()
df_tab["data"] = df_tab["data"].dt.strftime("%d/%m/%Y")
df_tab.columns = [
    "Data", "Turno", "Linha", "Produzido",
    "Paradas", "Motivo", "Duracao (min)", "Eficiencia",
]
df_tab["Eficiencia"] = (df_tab["Eficiencia"] * 100).round(1).astype(str) + "%"
df_tab["Motivo"] = df_tab["Motivo"].fillna("-")

st.dataframe(
    df_tab,
    use_container_width=True,
    height=380,
    hide_index=True,
)

# ── Rodape ──────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="footer">
    <p><strong>Pro-Producao</strong> — Dashboard de indicadores de producao industrial</p>
    <p>Dados ficticios. Meta de eficiencia: {KPI_META * 100:.0f}% | Alerta: {KPI_ALERTA * 100:.0f}%
    | Desenvolvido por Bruno Gabriel Schuster Zarth</p>
</div>
""", unsafe_allow_html=True)
