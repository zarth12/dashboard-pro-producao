# src/config.py
#
# Design tokens do Dashboard-Pro-Producao.
# Estilo: Data-Dense Dashboard (industrial, compacto, legível).
# Paleta: Azul Profundo + Cinza Carbono + Laranja para alertas.

# --- Paleta principal ---
AZUL_PROFUNDO = "#0B1D33"
AZUL_MEDIO = "#1A3A5C"
AZUL_CLARO = "#2E6DA4"
CINZA_CARBONO = "#2D2D2D"
CINZA_MEDIO = "#6B7280"
CINZA_CLARO = "#9CA3AF"
LARANJA_ALERTA = "#E87722"
LARANJA_CLARO = "#F4A261"
VERDE_SUCESSO = "#059669"

# --- Superfícies ---
FUNDO_GERAL = "#F0F2F5"
FUNDO_CARD = "#FFFFFF"
FUNDO_SIDEBAR = "#0B1D33"
BORDER_CARD = "#E2E8F0"
BORDER_SUBTLE = "#F1F5F9"

# --- Textos ---
TEXTO_PRINCIPAL = "#1E293B"
TEXTO_SECUNDARIO = "#64748B"
TEXTO_TERTIARIO = "#94A3B8"
TEXTO_INVERSO = "#FFFFFF"
TEXTO_SIDEBAR = "#CBD5E1"
TEXTO_SIDEBAR_ATIVO = "#FFFFFF"

# --- Semântico ---
COR_PRIMARIA = AZUL_PROFUNDO
COR_ALERTA = LARANJA_ALERTA
COR_SUCESSO = VERDE_SUCESSO
COR_PERIGO = "#DC2626"

# --- KPI ---
KPI_META = 0.85
KPI_ALERTA = 0.70

# --- Graficos Plotly ---
CORES_GRAFICOS = [
    AZUL_MEDIO,
    LARANJA_ALERTA,
    VERDE_SUCESSO,
    CINZA_MEDIO,
    AZUL_CLARO,
    LARANJA_CLARO,
    "#8B5CF6",
]

# Layout dos graficos
CHART_TEMPLATE = {
    "paper_bgcolor": "rgba(0,0,0,0)",
    "plot_bgcolor": "rgba(0,0,0,0)",
    "font": {"family": "Fira Sans, sans-serif", "size": 11, "color": "#475569"},
    "margin": {"t": 30, "b": 40, "l": 50, "r": 20},
    "xaxis": {"gridcolor": "#E2E8F0", "zeroline": False, "tickfont": {"size": 11, "color": "#64748B"}},
    "yaxis": {"gridcolor": "#E2E8F0", "zeroline": False, "tickfont": {"size": 11, "color": "#64748B"}},
    "hoverlabel": {"bgcolor": FUNDO_CARD, "font_size": 13, "font_family": "Fira Sans"},
}

# --- Tipografia ---
FONT_FAMILY = "Fira Sans, -apple-system, BlinkMacSystemFont, sans-serif"
FONT_MONO = "Fira Code, monospace"
