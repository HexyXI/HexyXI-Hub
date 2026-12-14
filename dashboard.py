import sqlite3
import streamlit as st
import pandas as pd
import plotly.express as px
from decimal import Decimal, ROUND_HALF_UP

# Project Work 21 - UniPegaso
# HexyXI Hub - Dashboard interattiva

# ==========================================
# CONFIGURAZIONE DELLA PAGINA
# ==========================================

st.set_page_config(
    page_title="HexyXI Hub - Dashboard",
    layout="wide"
)

st.image("assets/HexyXI-Hub.png", width=420)

st.markdown(
    """
    <div style="
        width: 420px;
        max-width: 100%;
        text-align: center;
        font-size: 18px;
        font-weight: 600;
        color: #FFFFFF;
        margin-bottom: 20px;
    ">
        Collect · Connect · Play
    </div>
    """,
    unsafe_allow_html=True
)

st.header("Dashboard di analisi aziendale")

st.caption(
    "Periodo della simulazione: gennaio - novembre 2026"
)

# ==========================================
# CARICAMENTO DEI DATI
# ==========================================

connessione = sqlite3.connect("database/hexyxi_hub.db")

query = """
SELECT
    r.id_richiesta,
    r.id_cliente,
    r.id_fornitore,
    r.id_operatore,
    t.data AS data_richiesta,
    r.ora_richiesta,
    c.zona,
    f.nome_fornitore,
    f.categoria,
    o.tipo_attivita,
    r.importo,
    r.tempo_erogazione,
    r.stato
FROM fatto_richieste AS r
JOIN dim_cliente AS c
    ON r.id_cliente = c.id_cliente
JOIN dim_fornitore AS f
    ON r.id_fornitore = f.id_fornitore
JOIN dim_operatore AS o
    ON r.id_operatore = o.id_operatore
JOIN dim_tempo AS t
    ON r.id_tempo = t.id_tempo
"""

dati = pd.read_sql_query(query, connessione)

connessione.close()

dati["data_richiesta"] = pd.to_datetime(
    dati["data_richiesta"]
)

# ==========================================
# FILTRI INTERATTIVI
# ==========================================

st.sidebar.image(
    "assets/HexyXI-Simbolo.png",
    width=100
)

st.sidebar.header("Filtri di analisi")

periodo = st.sidebar.date_input(
    "Periodo",
    value=(
        pd.Timestamp("2026-01-01").date(),
        pd.Timestamp("2026-11-30").date()
    ),
    min_value=pd.Timestamp("2026-01-01").date(),
    max_value=pd.Timestamp("2026-11-30").date()
)

zone_disponibili = sorted(dati["zona"].unique())

zone_selezionate = st.sidebar.multiselect(
    "Zona geografica",
    options=zone_disponibili,
    default=zone_disponibili
)

categorie_disponibili = sorted(
    dati["categoria"].unique()
)

categorie_selezionate = st.sidebar.multiselect(
    "Categoria di servizio",
    options=categorie_disponibili,
    default=categorie_disponibili
)

# Verifica della selezione temporale
if len(periodo) != 2:
    st.info("Seleziona una data iniziale e una data finale.")
    st.stop()

data_inizio, data_fine = periodo

# Applicazione dei filtri
dati_filtrati = dati[
    (dati["data_richiesta"].dt.date >= data_inizio)
    & (dati["data_richiesta"].dt.date <= data_fine)
    & (dati["zona"].isin(zone_selezionate))
    & (dati["categoria"].isin(categorie_selezionate))
].copy()

# Gestione delle selezioni senza risultati
if dati_filtrati.empty:
    st.warning("Nessuna richiesta per i filtri selezionati.")
    st.stop()

# ==========================================
# CALCOLO DEGLI INDICATORI
# ==========================================

richieste_totali = len(dati_filtrati)

incassi_totali = dati_filtrati["importo"].sum()

commissioni = (
    Decimal(str(incassi_totali)) * Decimal("0.125")
).quantize(
    Decimal("0.01"),
    rounding=ROUND_HALF_UP
)

tempo_medio = dati_filtrati["tempo_erogazione"].mean()

clienti_attivi = dati_filtrati["id_cliente"].nunique()

richieste_per_cliente = (
    dati_filtrati.groupby("id_cliente").size()
)

clienti_ricorrenti = (
    richieste_per_cliente >= 2
).sum()

tasso_ritorno = (
    clienti_ricorrenti / clienti_attivi * 100
    if clienti_attivi > 0 else 0
)

# ==========================================
# FORMATTAZIONE DEI VALORI
# ==========================================

def formato_euro(valore):
    return (
        f"{valore:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
        + " €"
    )


def formato_decimale(valore):
    return f"{valore:.2f}".replace(".", ",")


# ==========================================
# VISUALIZZAZIONE DEI KPI
# ==========================================

st.subheader("Indicatori principali")
# ==========================================
# PERSONALIZZAZIONE GRAFICA DEI KPI
# ==========================================

st.markdown("""

<style>

/* Sfondo sfumato HexyXI Hub */
.stApp {
    background: linear-gradient(
        160deg,
        #20132F 0%,
        #100D19 40%,
        #0D0B14 75%
    );
}

/* Titoli principali */
.stApp h1 {
    color: #FFFFFF;
    font-size: 32px;
}

/* Titoli delle sezioni */
.stApp h2 {
    color: #FFFFFF;
    font-size: 24px;
}

/* Titoli secondari */
.stApp h3 {
    color: #FFFFFF;
    font-size: 18px;
}

/* Testi dei filtri */
[data-testid="stWidgetLabel"] p {
    color: #FFFFFF !important;
    font-size: 14px !important;
}

/* Testi descrittivi */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] *,
.stApp [data-testid="stCaptionContainer"] p {
    color: #FFFFFF !important;
    font-size: 14px !important;
    opacity: 1 !important;
}

/* Riquadri dei KPI */
[data-testid="stMetric"] {
    background-color: #181322;
    border: 1px solid #39264F;
    border-left: 4px solid #A855F7;
    border-radius: 12px;
    padding: 20px;
    min-height: 120px;
}

/* Valori numerici dei KPI */
[data-testid="stMetricValue"] {
    color: #FFFFFF;
    font-size: 32px;
    font-weight: 700;
}

/* Etichette dei KPI */
[data-testid="stMetricLabel"] p {
    color: #FFFFFF !important;
    font-size: 14px !important;
}

</style>

""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Richieste totali",
    richieste_totali
)

col2.metric(
    "Incassi complessivi",
    formato_euro(incassi_totali)
)

col3.metric(
    "Clienti attivi",
    clienti_attivi
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Tempo medio di erogazione",
    formato_decimale(tempo_medio) + " ore"
    if pd.notna(tempo_medio) else "N/D"
)

col5.metric(
    "Ricavi da commissioni",
    formato_euro(commissioni)
)

col6.metric(
    "Tasso di ritorno",
    formato_decimale(tasso_ritorno) + "%"
)

# ==========================================
# GRAFICI INTERATTIVI
# ==========================================

# Stile grafico comune HexyXI Hub
def stile_grafico(grafico):
    grafico.update_layout(
        font=dict(
            color="#FFFFFF",
            size=14
        ),
        title_font=dict(
            color="#FFFFFF",
            size=18
        ),
        legend_font=dict(
            color="#FFFFFF",
            size=14
        )
    )

    grafico.update_xaxes(
        title_font=dict(color="#FFFFFF", size=14),
        tickfont=dict(color="#FFFFFF", size=14)
    )

    grafico.update_yaxes(
        title_font=dict(color="#FFFFFF", size=14),
        tickfont=dict(color="#FFFFFF", size=14)
    )

    return grafico


st.divider()

st.header("Analisi temporale")

# Aggregazione mensile
mesi_periodo = pd.period_range(
    start=data_inizio,
    end=data_fine,
    freq="M"
).astype(str)

dati_mensili = (
    dati_filtrati
    .assign(
        mese=dati_filtrati["data_richiesta"]
        .dt.to_period("M").astype(str)
    )
    .groupby("mese")
    .agg(
        richieste=("id_richiesta", "count"),
        incassi=("importo", "sum")
    )
    .reindex(mesi_periodo, fill_value=0)
    .rename_axis("mese")
    .reset_index()
)

# Nomi dei mesi in italiano
nomi_mesi = [
    "Gen", "Feb", "Mar", "Apr",
    "Mag", "Giu", "Lug", "Ago",
    "Set", "Ott", "Nov", "Dic"
]

dati_mensili["mese"] = dati_mensili["mese"].apply(
    lambda mese: nomi_mesi[int(mese[5:7]) - 1]
    + " " + mese[:4]
)

# Grafico 1 - Andamento delle richieste
grafico_richieste = px.line(
    dati_mensili,
    x="mese",
    y="richieste",
    markers=True,
    title="Andamento mensile delle richieste",
    labels={
        "mese": "Mese",
        "richieste": "Numero di richieste"
    },
    color_discrete_sequence=["#A855F7"]
)

# Grafico 2 - Andamento degli incassi
grafico_incassi = px.bar(
    dati_mensili,
    x="mese",
    y="incassi",
    title="Andamento mensile degli incassi",
    labels={
        "mese": "Mese",
        "incassi": "Incassi (€)"
    },
    color_discrete_sequence=["#F916AC"]
)

stile_grafico(grafico_richieste)
stile_grafico(grafico_incassi)

col7, col8 = st.columns(2)

col7.plotly_chart(
    grafico_richieste,
    width="stretch"
)

col8.plotly_chart(
    grafico_incassi,
    width="stretch"
)

# ==========================================
# ANALISI GEOGRAFICA
# ==========================================

st.divider()

st.header("Analisi geografica")

dati_zone = (
    dati_filtrati
    .groupby("zona")
    .agg(
        richieste=("id_richiesta", "count"),
        incassi=("importo", "sum")
    )
    .reset_index()
)

# Grafico 3 - Richieste per zona
grafico_zone = px.bar(
    dati_zone.sort_values(
        "richieste", ascending=False
    ),
    x="zona",
    y="richieste",
    title="Richieste per zona geografica",
    labels={
        "zona": "Città",
        "richieste": "Numero di richieste"
    },
    color_discrete_sequence=["#A855F7"]
)

# Grafico 4 - Incassi per zona
grafico_incassi_zone = px.bar(
    dati_zone.sort_values(
        "incassi", ascending=False
    ),
    x="zona",
    y="incassi",
    title="Incassi per zona geografica",
    labels={
        "zona": "Città",
        "incassi": "Incassi (€)"
    },
    color_discrete_sequence=["#F916AC"]
)

stile_grafico(grafico_zone)
stile_grafico(grafico_incassi_zone)

col9, col10 = st.columns(2)

col9.plotly_chart(
    grafico_zone,
    width="stretch"
)

col10.plotly_chart(
    grafico_incassi_zone,
    width="stretch"
)

# ==========================================
# ANALISI DELLE CATEGORIE E DEI FORNITORI
# ==========================================

st.divider()

st.header("Analisi dei servizi e dei fornitori")

# Aggregazione per categoria
dati_categorie = (
    dati_filtrati
    .groupby("categoria")
    .size()
    .reset_index(name="richieste")
)

# Grafico 5 - Richieste per categoria
grafico_categorie = px.pie(
    dati_categorie,
    names="categoria",
    values="richieste",
    hole=0.45,
    title="Richieste per categoria di servizio",
    color_discrete_sequence=[
        "#A855F7",
        "#F916AC",
        "#6366F1",
        "#C084FC"
    ]
)

# Classifica dei fornitori
dati_fornitori = (
    dati_filtrati
    .groupby("nome_fornitore")["importo"]
    .sum()
    .reset_index(name="incassi")
    .sort_values(
        ["incassi", "nome_fornitore"],
        ascending=[False, True]
    )
    .head(5)
)

# Grafico 6 - Top 5 fornitori
grafico_fornitori = px.bar(
    dati_fornitori,
    x="incassi",
    y="nome_fornitore",
    orientation="h",
    title="Top 5 fornitori per incassi",
    labels={
        "nome_fornitore": "Fornitore",
        "incassi": "Incassi (€)"
    },
    color_discrete_sequence=["#A855F7"]
)

grafico_fornitori.update_yaxes(
    autorange="reversed"
)

stile_grafico(grafico_categorie)
stile_grafico(grafico_fornitori)

# Uniformazione delle percentuali della ciambella
grafico_categorie.update_traces(
    insidetextfont=dict(
        color="#FFFFFF",
        size=14
    )
)

col11, col12 = st.columns(2)

col11.plotly_chart(
    grafico_categorie,
    width="stretch"
)

col12.plotly_chart(
    grafico_fornitori,
    width="stretch"
)

# ==========================================
# PIE DI PAGINA
# ==========================================

st.divider()

st.caption(
    "HexyXI Hub - Project Work 21 - UniPegaso | Dati sintetici"
)