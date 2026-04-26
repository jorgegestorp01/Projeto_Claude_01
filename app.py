import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from data import df_evolucao, df_motivos, df_setores, df_crescimento, EMPRESAS_MIL

st.set_page_config(
    page_title="WhatsApp API — Adesão Empresarial",
    page_icon="📊",
    layout="wide",
)

st.markdown("""
<style>
    .kpi-card {
        background: #1a1a2e;
        border: 1px solid #25D366;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
    }
    .kpi-valor { font-size: 2rem; font-weight: bold; color: #25D366; }
    .kpi-label { font-size: 0.9rem; color: #aaaaaa; margin-top: 4px; }
    .section-title { color: #25D366; font-size: 1.3rem; font-weight: 600; margin: 30px 0 10px 0; }
    .fonte { font-size: 0.75rem; color: #666; margin-top: 40px; border-top: 1px solid #333; padding-top: 12px; }
</style>
""", unsafe_allow_html=True)

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown("## 📱 Adoção do WhatsApp API Oficial pelas Empresas")
st.markdown("**Período analisado:** Mai/2025 – Abr/2026 &nbsp;|&nbsp; Dados estimados com base em tendências de mercado")
st.divider()

# ── KPI Cards ────────────────────────────────────────────────────────────────
total_atual = EMPRESAS_MIL[-1]
total_inicio = EMPRESAS_MIL[0]
crescimento_pct = round((total_atual - total_inicio) / total_inicio * 100, 1)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-valor">{total_atual}k</div>
        <div class="kpi-label">Empresas ativas em Abr/26</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-valor">+{crescimento_pct}%</div>
        <div class="kpi-label">Crescimento nos últimos 12 meses</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-valor">Varejo</div>
        <div class="kpi-label">Setor com maior adesão (24%)</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Gráfico 1: Evolução Mensal ───────────────────────────────────────────────
st.markdown('<div class="section-title">📈 Evolução Mensal — Empresas Aderindo ao WhatsApp API</div>', unsafe_allow_html=True)

df_ev = df_evolucao()
fig1 = px.area(
    df_ev, x="mes", y="empresas_mil",
    labels={"mes": "Mês", "empresas_mil": "Empresas (em milhares)"},
    color_discrete_sequence=["#25D366"],
)
fig1.update_traces(
    fill="tozeroy",
    line=dict(width=3),
    hovertemplate="<b>%{x}</b><br>Empresas: %{y}k<extra></extra>",
)
fig1.update_layout(
    plot_bgcolor="#0e1117",
    paper_bgcolor="#0e1117",
    font_color="#ffffff",
    xaxis=dict(showgrid=False),
    yaxis=dict(showgrid=True, gridcolor="#2a2a2a", ticksuffix="k"),
    margin=dict(l=0, r=0, t=10, b=0),
    height=360,
)
st.plotly_chart(fig1, use_container_width=True)

# ── Gráfico 2: Motivos de Transição ─────────────────────────────────────────
st.markdown('<div class="section-title">💡 Principais Motivos que Levam Empresas a Adotar o WhatsApp API</div>', unsafe_allow_html=True)

df_mot = df_motivos()
fig2 = px.bar(
    df_mot, x="percentual", y="motivo", orientation="h",
    labels={"percentual": "% das empresas", "motivo": ""},
    color="percentual",
    color_continuous_scale=["#128C7E", "#25D366", "#a8f5c4"],
    text="percentual",
)
fig2.update_traces(
    texttemplate="%{text}%",
    textposition="outside",
    hovertemplate="<b>%{y}</b><br>%{x}% das empresas<extra></extra>",
)
fig2.update_layout(
    plot_bgcolor="#0e1117",
    paper_bgcolor="#0e1117",
    font_color="#ffffff",
    coloraxis_showscale=False,
    xaxis=dict(showgrid=True, gridcolor="#2a2a2a", range=[0, 95], ticksuffix="%"),
    yaxis=dict(showgrid=False),
    margin=dict(l=0, r=60, t=10, b=0),
    height=340,
)
st.plotly_chart(fig2, use_container_width=True)

# ── Gráficos 3 e 4 lado a lado ───────────────────────────────────────────────
st.markdown('<div class="section-title">🏢 Adesão e Crescimento por Setor Empresarial</div>', unsafe_allow_html=True)

col_a, col_b = st.columns(2)

with col_a:
    st.markdown("**Distribuição de empresas por setor (Abr/26)**")
    df_set = df_setores()
    fig3 = px.pie(
        df_set, values="percentual", names="setor",
        hole=0.45,
        color_discrete_sequence=px.colors.sequential.Greens_r,
    )
    fig3.update_traces(
        textinfo="label+percent",
        hovertemplate="<b>%{label}</b><br>%{percent}<extra></extra>",
    )
    fig3.update_layout(
        plot_bgcolor="#0e1117",
        paper_bgcolor="#0e1117",
        font_color="#ffffff",
        showlegend=False,
        margin=dict(l=0, r=0, t=10, b=0),
        height=380,
    )
    st.plotly_chart(fig3, use_container_width=True)

with col_b:
    st.markdown("**Crescimento por setor: Mai/25 vs Abr/26 (em milhares de empresas)**")
    df_cr = df_crescimento()
    fig4 = go.Figure()
    fig4.add_trace(go.Bar(
        name="Mai/25", x=df_cr["setor"], y=df_cr["mai_25"],
        marker_color="#128C7E",
        hovertemplate="<b>%{x}</b><br>Mai/25: %{y}k empresas<extra></extra>",
    ))
    fig4.add_trace(go.Bar(
        name="Abr/26", x=df_cr["setor"], y=df_cr["abr_26"],
        marker_color="#25D366",
        hovertemplate="<b>%{x}</b><br>Abr/26: %{y}k empresas<extra></extra>",
    ))
    fig4.update_layout(
        barmode="group",
        plot_bgcolor="#0e1117",
        paper_bgcolor="#0e1117",
        font_color="#ffffff",
        xaxis=dict(showgrid=False, tickangle=-30),
        yaxis=dict(showgrid=True, gridcolor="#2a2a2a", ticksuffix="k"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=0, r=0, t=30, b=0),
        height=380,
    )
    st.plotly_chart(fig4, use_container_width=True)

# ── Rodapé ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="fonte">
📌 <b>Nota metodológica:</b> Os dados apresentados são estimativas baseadas em relatórios públicos de mercado,
pesquisas setoriais e tendências de adoção do WhatsApp Business Platform (Meta). Os números refletem
projeções do mercado brasileiro e global para o período Mai/2025–Abr/2026.
Fontes de referência: Meta Business Reports, Gartner, IDC, Panorama Mobile Time/Opinion Box.
</div>
""", unsafe_allow_html=True)
