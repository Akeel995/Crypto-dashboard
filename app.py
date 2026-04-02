import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib as mpl
import numpy as np

st.set_page_config(page_title="CryptoVision", page_icon="₿", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #080c14; color: #e8edf5; }
#MainMenu, footer, header { visibility: hidden; }
section[data-testid="stSidebar"] { background: #0d1420 !important; border-right: 1px solid #1e2d47; min-width:230px!important; max-width:230px!important; }
section[data-testid="stSidebar"] > div { padding: 1.5rem 1rem !important; }
.sb-logo { font-family:'Space Mono',monospace; font-size:1.1rem; font-weight:700; color:#fff; margin-bottom:.2rem; }
.sb-sub { font-size:.7rem; letter-spacing:.15em; text-transform:uppercase; color:#3d85c8; margin-bottom:1.5rem; padding-bottom:1rem; border-bottom:1px solid #1e2d47; }
.sb-sec { font-size:.65rem; letter-spacing:.18em; text-transform:uppercase; color:#2a4a6a; margin:1.2rem 0 .5rem 0; }
div[data-testid="stSidebar"] .stButton > button { width:100%!important; min-height:40px!important; text-align:left!important; padding:.45rem .8rem!important; background:#111827!important; color:#8aa4be!important; border:1px solid #1e2d47!important; border-radius:8px!important; font-family:'DM Sans',sans-serif!important; font-size:.82rem!important; font-weight:500!important; line-height:1.3!important; white-space:normal!important; margin-bottom:.35rem!important; transition:all .15s ease!important; box-shadow:none!important; }
div[data-testid="stSidebar"] .stButton > button:hover { background:#162033!important; color:#5ba3e0!important; border-color:#3d85c8!important; }
.pg-header { background:linear-gradient(135deg,#0d1a2e 0%,#0a1628 70%,#0e2040 100%); border:1px solid #1e2d47; border-radius:16px; padding:1.8rem 2.5rem; margin-bottom:1.8rem; position:relative; overflow:hidden; }
.pg-header::before { content:''; position:absolute; top:-50px; right:-50px; width:220px; height:220px; background:radial-gradient(circle,#1a4a80 0%,transparent 65%); pointer-events:none; }
.h-title { font-family:'Space Mono',monospace; font-size:1.9rem; font-weight:700; color:#fff; margin:0; }
.h-accent { color:#3d85c8; }
.h-sub { font-size:.85rem; color:#4a6a8a; margin-top:.3rem; }
.kpi { background:#0d1420; border:1px solid #1e2d47; border-radius:12px; padding:1.1rem 1.4rem; position:relative; overflow:hidden; height:100%; }
.kpi::after { content:''; position:absolute; bottom:0; left:0; right:0; height:2px; background:linear-gradient(90deg,#3d85c8,transparent); }
.kpi-l { font-size:.68rem; letter-spacing:.12em; text-transform:uppercase; color:#3a5a7a; margin-bottom:.3rem; }
.kpi-v { font-family:'Space Mono',monospace; font-size:1.35rem; font-weight:700; color:#e8edf5; }
.kpi-s { font-size:.73rem; color:#3d85c8; margin-top:.2rem; }
.sec { font-family:'Space Mono',monospace; font-size:.72rem; letter-spacing:.15em; text-transform:uppercase; color:#3d85c8; margin:1.6rem 0 .9rem 0; display:flex; align-items:center; gap:.6rem; }
.sec::after { content:''; flex:1; height:1px; background:#1e2d47; }
.rc { background:#0d1420; border:1px solid #1e2d47; border-left:3px solid #3d85c8; border-radius:10px; padding:1rem 1.3rem; margin:.6rem 0; }
.rc-l { font-size:.68rem; letter-spacing:.1em; text-transform:uppercase; color:#3a5a7a; margin-bottom:.25rem; }
.rc-v { font-family:'Space Mono',monospace; font-size:1.05rem; color:#e8edf5; font-weight:700; }
.rc-s { font-size:.75rem; color:#4a6a8a; margin-top:.2rem; }
.cc { background:#0d1420; border:1px solid #1e2d47; border-radius:12px; padding:1.2rem 1.5rem; text-align:center; }
.cc-n { font-family:'Space Mono',monospace; font-size:1rem; font-weight:700; color:#e8edf5; }
.cc-s { font-size:.75rem; color:#3d85c8; margin-top:2px; }
.cc-p { font-size:1.5rem; font-weight:700; color:#fff; margin:.5rem 0; }
.cc-r { display:flex; justify-content:space-between; font-size:.8rem; color:#5a7a9a; margin-top:.3rem; }
.cc-val { color:#a8bbd4; font-family:'Space Mono',monospace; }
.vp { color:#2ea87e; font-family:'Space Mono',monospace; font-size:.85rem; }
.vn { color:#c84a4a; font-family:'Space Mono',monospace; font-size:.85rem; }
.wb { display:inline-block; background:#1a3a20; border:1px solid #2ea87e; color:#2ea87e; font-size:.65rem; letter-spacing:.08em; padding:2px 8px; border-radius:4px; margin-top:.4rem; font-family:'Space Mono',monospace; }
.stTextInput > div > div > input { background:#0d1420!important; border:1px solid #1e2d47!important; border-radius:10px!important; color:#e8edf5!important; padding:.75rem 1rem!important; font-family:'DM Sans',sans-serif!important; }
.stTextInput > div > div > input:focus { border-color:#3d85c8!important; box-shadow:0 0 0 2px rgba(61,133,200,.15)!important; }
.stSelectbox > div > div { background:#0d1420!important; border:1px solid #1e2d47!important; border-radius:10px!important; }
.stTabs [data-baseweb="tab-list"] { background:transparent; gap:.3rem; }
.stTabs [data-baseweb="tab"] { background:#0d1420; border:1px solid #1e2d47!important; border-radius:8px!important; color:#5a7a9a!important; font-size:.82rem!important; padding:.4rem 1rem!important; }
.stTabs [aria-selected="true"] { background:#162033!important; color:#5ba3e0!important; border-color:#3d85c8!important; }
.uz { background:#0d1420; border:1px dashed #1e2d47; border-radius:14px; padding:2.5rem; text-align:center; }
::-webkit-scrollbar{width:5px} ::-webkit-scrollbar-track{background:#080c14} ::-webkit-scrollbar-thumb{background:#1e2d47;border-radius:3px}
</style>
""", unsafe_allow_html=True)

# ── Matplotlib theme ──────────────────────────────────────────
def apply_mpl():
    mpl.rcParams.update({
        "figure.facecolor":"#0d1420","axes.facecolor":"#0d1420","axes.edgecolor":"#1e2d47",
        "axes.labelcolor":"#a8bbd4","axes.titlecolor":"#e8edf5","axes.titlesize":11,
        "xtick.color":"#5a7a9a","ytick.color":"#5a7a9a","xtick.labelsize":8,"ytick.labelsize":8,
        "grid.color":"#1e2d47","grid.linestyle":"--","grid.alpha":.5,
        "text.color":"#e8edf5","font.family":"monospace",
        "legend.facecolor":"#111827","legend.edgecolor":"#1e2d47",
    })

SYM_COLORS = {"BTC":"#F7931A","ETH":"#627EEA","SOL":"#9945FF","ADA":"#0033AD","XRP":"#00AAE4",
               "AVAX":"#E84142","DOGE":"#C2A633","MATIC":"#8247E5","DOT":"#E6007A","LTC":"#BFBBBB",
               "LINK":"#2A5ADA","ATOM":"#5a7a9a"}
PALETTE = ["#3d85c8","#2ea87e","#e8a020","#c84a4a","#9b59b6","#1abc9c","#e67e22","#3498db","#f39c12","#e74c3c"]

def col_for(sym): return SYM_COLORS.get(sym, PALETTE[hash(sym) % len(PALETTE)])

def fmt(n, dollar=True):
    try:
        n = float(n)
        p = "$" if dollar else ""
        if n >= 1e9: return f"{p}{n/1e9:.2f}B"
        if n >= 1e6: return f"{p}{n/1e6:.1f}M"
        if n >= 1e3: return f"{p}{n/1e3:.1f}K"
        return f"{p}{n:,.4f}"
    except: return str(n)

def var_to_float(series):
    """Convertit une colonne variation en float, qu'elle soit string ('+2.4') ou déjà numérique."""
    return pd.to_numeric(series.astype(str).str.replace("+", "", regex=False), errors="coerce")

def fmt_var(val):
    """Formate une valeur de variation en string lisible avec signe."""
    try:
        n = float(str(val).replace("+", ""))
        return f"+{n:.1f}" if n >= 0 else f"{n:.1f}"
    except:
        return str(val)

def enrich(data):
    d = data.copy()
    if "liquidite" not in d.columns: d["liquidite"] = (d["volume"]/d["market_cap"]).round(6)
    if "rang_cap" not in d.columns:  d["rang_cap"]  = d["market_cap"].rank(ascending=False).astype(int)
    d["pct_market"] = (d["market_cap"]/d["market_cap"].sum()*100).round(2)
    d["pct_volume"] = (d["volume"]/d["volume"].sum()*100).round(2)
    if "ath" in d.columns: d["recul_ath"] = ((d["prix"]-d["ath"])/d["ath"]*100).round(1)
    # Normaliser les colonnes variation en float numérique dès le chargement
    for col in ["variation_7j", "variation_30j"]:
        if col in d.columns:
            d[col] = var_to_float(d[col])
    return d

# ── Charts ────────────────────────────────────────────────────
def c_bar(df, col, titre, couleurs=None, h=3.5):
    apply_mpl()
    fig, ax = plt.subplots(figsize=(6, h))
    cols = couleurs or [PALETTE[i%len(PALETTE)] for i in range(len(df))]
    bars = ax.bar(df["crypto"], df[col], color=cols, width=.58, zorder=3, edgecolor="#0d1420", linewidth=.4)
    ax.yaxis.grid(True, zorder=0); ax.set_axisbelow(True)
    ax.set_title(titre, pad=10, fontsize=10)
    for bar in bars:
        h_v = bar.get_height()
        lbl = fmt(h_v).replace("$","") if col in ["market_cap","volume"] else f"{h_v:,.4f}" if col=="prix" else f"{h_v:.4f}"
        ax.annotate(lbl, xy=(bar.get_x()+bar.get_width()/2, h_v),
                    xytext=(0,3), textcoords="offset points", ha="center", va="bottom", fontsize=6.5, color="#a8bbd4")
    plt.xticks(rotation=30, ha="right"); plt.tight_layout(); return fig

def c_pie(vals, labels, titre):
    apply_mpl()
    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    cols = [PALETTE[i%len(PALETTE)] for i in range(len(labels))]
    ax.pie(vals, labels=labels, autopct="%1.1f%%", colors=cols,
           wedgeprops={"linewidth":1.2,"edgecolor":"#0d1420"},
           textprops={"color":"#a8bbd4","fontsize":8}, pctdistance=.82, startangle=140)
    ax.set_title(titre, pad=8, fontsize=10); plt.tight_layout(); return fig

def c_perf(data):
    apply_mpl()
    df = data.copy(); df["vn"] = var_to_float(df["variation_7j"])
    df = df.sort_values("vn", ascending=False)
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.bar(df["crypto"], df["vn"], color=["#2ea87e" if v>=0 else "#c84a4a" for v in df["vn"]],
           width=.6, zorder=3, edgecolor="#0d1420", linewidth=.3)
    ax.axhline(0, color="#ffffff", linewidth=.6, alpha=.35)
    ax.yaxis.grid(True, zorder=0, alpha=.3); ax.set_axisbelow(True)
    ax.set_title("Variations 7 jours (%)", fontsize=10, pad=10)
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f%%"))
    plt.xticks(rotation=35, ha="right", fontsize=7); plt.tight_layout(); return fig

def c_scatter(data):
    apply_mpl()
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for _, r in data.iterrows():
        sym = r["symbole"] if "symbole" in data.columns else r["crypto"][:3]
        s = max(20, min(600, r["prix"]/data["prix"].max()*600))
        ax.scatter(r["market_cap"], r["volume"], s=s, color=col_for(sym), alpha=.75, edgecolors="#0d1420", linewidth=.5)
        ax.annotate(sym, (r["market_cap"], r["volume"]), fontsize=6.5, ha="center", va="bottom",
                    xytext=(0,4), textcoords="offset points", color="#a8bbd4")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("Market Cap ($) — log", fontsize=8); ax.set_ylabel("Volume 24h ($) — log", fontsize=8)
    ax.set_title("Carte du marché : Volume vs Cap", fontsize=10, pad=10)
    ax.yaxis.grid(True,alpha=.3); ax.xaxis.grid(True,alpha=.3); ax.set_axisbelow(True)
    plt.tight_layout(); return fig

def c_cat(data):
    if "categorie" not in data.columns: return None
    apply_mpl()
    cats = data.groupby("categorie")["market_cap"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(5, 3.2))
    bars = ax.barh(cats.index, cats.values, color=[PALETTE[i%len(PALETTE)] for i in range(len(cats))],
                   edgecolor="#0d1420", linewidth=.4)
    ax.xaxis.grid(True,zorder=0,alpha=.4); ax.set_axisbelow(True)
    ax.set_title("Répartition par catégorie", fontsize=10, pad=10)
    for bar in bars:
        w = bar.get_width()
        ax.annotate(fmt(w), xy=(w, bar.get_y()+bar.get_height()/2),
                    xytext=(4,0), textcoords="offset points", va="center", fontsize=7, color="#a8bbd4")
    plt.tight_layout(); return fig

def render_cmp_card(r, couleur, r_other):
    sym  = r["symbole"] if "symbole" in r.index else "—"
    rang = r["rang_cap"] if "rang_cap" in r.index else "—"
    var7_raw = r["variation_7j"] if "variation_7j" in r.index else None
    var7_str = fmt_var(var7_raw) if var7_raw is not None else "—"
    vc   = "vp" if var7_raw is not None and float(var7_raw) >= 0 else "vn"
    wc   = "wb" if r["market_cap"] > r_other["market_cap"] else ""
    wl   = "wb" if r["liquidite"] > r_other["liquidite"] else ""
    ath_html = f'<div class="cc-r"><span>ATH</span><span class="cc-val">${r["ath"]:,.2f}</span></div><div class="cc-r"><span>Recul ATH</span><span class="vn">{r["recul_ath"]:.1f}%</span></div>' if "ath" in r.index else ""
    cat_html = f'<div class="cc-r"><span>Catégorie</span><span class="cc-val">{r["categorie"]}</span></div>' if "categorie" in r.index else ""
    v7_html  = f'<div class="cc-r"><span>Var. 7j</span><span class="{vc}">{var7_str}%</span></div>' if var7_raw is not None else ""
    wc_html  = f'<div class="{wc}">Cap. dominante</div>' if wc else ""
    wl_html  = f'<div class="{wl}" style="border-color:#3d85c8;color:#3d85c8;background:#0d1a30">+ Liquide</div>' if wl else ""
    return f"""<div class="cc" style="border-top:3px solid {couleur}">
      <div class="cc-n">{r['crypto']}</div><div class="cc-s">{sym} · Rang #{rang}</div>
      <div class="cc-p">${r['prix']:,.4f}</div>
      <div class="cc-r"><span>Market Cap</span><span class="cc-val">{fmt(r['market_cap'])}</span></div>
      <div class="cc-r"><span>Volume 24h</span><span class="cc-val">{fmt(r['volume'])}</span></div>
      <div class="cc-r"><span>Liquidité</span><span class="cc-val">{r['liquidite']:.6f}</span></div>
      <div class="cc-r"><span>Part marché</span><span class="cc-val">{r['pct_market']:.2f}%</span></div>
      {v7_html}{ath_html}{cat_html}{wc_html}{wl_html}
    </div>"""

# ── HEADER ────────────────────────────────────────────────────
st.markdown("""
<div class="pg-header">
  <div class="h-title">₿ <span class="h-accent">Crypto</span>Vision</div>
  <div class="h-sub">Tableau de bord analytique · Pandas · Matplotlib · Streamlit</div>
</div>
""", unsafe_allow_html=True)

# ── UPLOAD ────────────────────────────────────────────────────
file = st.file_uploader("", type=["csv"], label_visibility="collapsed")
if file is None:
    st.markdown("""<div class="uz">
      <div style="font-size:2.5rem;margin-bottom:.6rem">📂</div>
      <div style="color:#4a6a8a;font-size:.9rem;font-weight:500">Importez votre fichier <code>crypto_data.csv</code></div>
      <div style="color:#2a4060;font-size:.78rem;margin-top:.3rem">Colonnes attendues : crypto · symbole · prix · volume · market_cap · variation_7j · ath · categorie</div>
    </div>""", unsafe_allow_html=True)
    st.stop()

data = enrich(pd.read_csv(file))

# ── SIDEBAR ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sb-logo">₿ CryptoVision</div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-sub">Tableau de bord</div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-sec">Vues rapides</div>', unsafe_allow_html=True)
    b_apercu   = st.button("📊 Aperçu global")
    b_top_cap  = st.button("🏆 Top 5 · Market cap")
    b_top_prix = st.button("💎 Top 5 · Prix")
    b_top_vol  = st.button("📦 Top 5 · Volume")
    b_top_liq  = st.button("💧 Top 5 · Liquidité")
    st.markdown('<div class="sb-sec">Graphiques</div>', unsafe_allow_html=True)
    b_perf     = st.button("📈 Performances 7j")
    b_scatter  = st.button("🗺️ Carte du marché")
    b_cat      = st.button("🗂️ Par catégorie")
    b_pie_cap  = st.button("🥧 Camembert cap")
    st.markdown('<div class="sb-sec">Données</div>', unsafe_allow_html=True)
    b_liste    = st.button("📋 Toutes les cryptos")
    st.markdown(f'<div style="margin-top:2rem;border-top:1px solid #1e2d47;padding-top:1rem;font-size:.68rem;color:#1e3050;font-family:monospace;text-align:center">{len(data)} cryptos · {len(data.columns)} colonnes</div>', unsafe_allow_html=True)

# ── KPI ───────────────────────────────────────────────────────
leader = data.loc[data["market_cap"].idxmax()]
top_v, top_nm = "", ""
if "variation_7j" in data.columns:
    dv = data.copy(); dv["vn"] = var_to_float(dv["variation_7j"])
    idx = dv["vn"].idxmax(); top_v = fmt_var(dv.loc[idx,"vn"]) + "%"; top_nm = dv.loc[idx,"crypto"]

c1,c2,c3,c4,c5 = st.columns(5)
for cu, lbl, val, sub in [
    (c1,"CAPITALISATION",fmt(data["market_cap"].sum()),"marché total"),
    (c2,"VOLUME 24H",    fmt(data["volume"].sum()),    "cumulé"),
    (c3,"PRIX MOYEN",    f"${data['prix'].mean():,.2f}",f"{len(data)} actifs"),
    (c4,"LEADER",        leader["crypto"],             fmt(leader["market_cap"])),
    (c5,"TOP PERF 7J",   top_nm or "—",               top_v),
]:
    with cu:
        st.markdown(f'<div class="kpi"><div class="kpi-l">{lbl}</div><div class="kpi-v">{val}</div><div class="kpi-s">{sub}</div></div>', unsafe_allow_html=True)

st.markdown('<div class="sec">Analyse</div>', unsafe_allow_html=True)

# ── TABS ──────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["🔍 Question libre", "📊 Classements", "⚖️ Comparaison", "📋 Données"])

# ══ TAB 1 ── Question libre intelligente ═════════════════════
with tab1:

    # ── Moteur de réponses en Python pur (sans API externe) ────
    def analyser_question(q, data):
        """
        Interprète une question en français naturel et retourne
        (texte_reponse, type_graphique, cryptos_cibles).
        Aucune API externe — tout est calculé localement.
        """
        q = q.lower()
        lignes = []
        graphique = "market_cap_top"   # défaut
        cibles = []

        # ── Détection des cryptos nommées ──────────────────────
        for _, row in data.iterrows():
            nom = row["crypto"].lower()
            sym = row["symbole"].lower() if "symbole" in data.columns else ""
            if nom in q or (sym and sym in q.split()):
                cibles.append(row)

        # ── Catégories de mots-clés enrichis ───────────────────
        kw_risque    = ["risqu","volatil","danger","prudent","instable","chute","baisse","perd"]
        kw_liquide   = ["liquid","actif","échange","echange","volume","trade","transact"]
        kw_domina    = ["domin","leader","premier","plus grand","capitalisation","poids","marché"]
        kw_perf      = ["perform","hausse","progress","gagn","montée","7j","7 jour","semaine","variation","rentab"]
        kw_invest    = ["invest","acheter","opportunit","potentiel","conseill","miser","meilleur choix"]
        kw_ath       = ["ath","record","sommet","historique","plus haut","jamais atteint"]
        kw_comparer  = ["compar","versus","contre","vs","différen","entre"]
        kw_categorie = ["catégorie","type","famille","genre","meme","layer","paiement","oracle","logist"]
        kw_moyenne   = ["moyenne","moyen","médian","median","typique","normal"]
        kw_total     = ["total","somme","ensemble","marché entier","global","cumulé"]
        kw_moins     = ["moins","faible","petit","bas","dernier","pire","mauvais","risqué d'acheter"]
        kw_scatter   = ["carte","nuage","bubble","scatter","position","situe","placement"]

        def contient(mots): return any(w in q for w in mots)

        # ── CAS : deux cryptos détectées → comparaison ─────────
        if len(cibles) >= 2:
            r1, r2 = cibles[0], cibles[1]
            graphique = "compare_2"
            lignes.append(f"## Comparaison : {r1['crypto']} vs {r2['crypto']}")
            lignes.append("")

            # Prix
            winner_prix = r1 if r1["prix"] > r2["prix"] else r2
            lignes.append(f"**Prix** — {r1['crypto']} : **${r1['prix']:,.4f}** · {r2['crypto']} : **${r2['prix']:,.4f}**")
            lignes.append(f"→ {winner_prix['crypto']} a le prix le plus élevé.")

            # Market Cap
            winner_cap = r1 if r1["market_cap"] > r2["market_cap"] else r2
            lignes.append(f"\n**Capitalisation** — {r1['crypto']} : **{fmt(r1['market_cap'])}** · {r2['crypto']} : **{fmt(r2['market_cap'])}**")
            lignes.append(f"→ {winner_cap['crypto']} est plus valorisée sur le marché ({winner_cap['pct_market']:.2f}% du total).")

            # Liquidité
            winner_liq = r1 if r1["liquidite"] > r2["liquidite"] else r2
            lignes.append(f"\n**Liquidité** — {r1['crypto']} : **{r1['liquidite']:.5f}** · {r2['crypto']} : **{r2['liquidite']:.5f}**")
            lignes.append(f"→ {winner_liq['crypto']} est plus activement échangée par rapport à sa taille.")

            # Variation si disponible
            if "variation_7j" in r1.index:
                v1, v2 = float(r1["variation_7j"]), float(r2["variation_7j"])
                winner_var = r1["crypto"] if v1 > v2 else r2["crypto"]
                lignes.append(f"\n**Performance 7j** — {r1['crypto']} : **{fmt_var(v1)}%** · {r2['crypto']} : **{fmt_var(v2)}%**")
                lignes.append(f"→ {winner_var} a mieux performé cette semaine.")

            # ATH si disponible
            if "ath" in r1.index:
                rec1 = ((r1["prix"] - r1["ath"]) / r1["ath"] * 100)
                rec2 = ((r2["prix"] - r2["ath"]) / r2["ath"] * 100)
                moins_loin = r1["crypto"] if rec1 > rec2 else r2["crypto"]
                lignes.append(f"\n**Recul depuis ATH** — {r1['crypto']} : **{rec1:.1f}%** · {r2['crypto']} : **{rec2:.1f}%**")
                lignes.append(f"→ {moins_loin} est la plus proche de son record historique.")

            # Verdict
            score1 = sum([
                r1["market_cap"] > r2["market_cap"],
                r1["liquidite"] > r2["liquidite"],
                float(r1.get("variation_7j", 0)) > float(r2.get("variation_7j", 0))
            ])
            score2 = 3 - score1
            verdict = r1["crypto"] if score1 >= score2 else r2["crypto"]
            lignes.append(f"\n**Verdict** — {verdict} l'emporte sur {score1 if score1 >= score2 else score2}/3 indicateurs clés.")

        # ── CAS : une seule crypto ──────────────────────────────
        elif len(cibles) == 1:
            r = cibles[0]
            graphique = "fiche_1"
            sym = r["symbole"] if "symbole" in data.columns else ""
            lignes.append(f"## {r['crypto']} [{sym}] — Analyse complète")
            lignes.append(f"**Rang** #{r['rang_cap']} par capitalisation · **{r['pct_market']:.2f}%** du marché total")
            lignes.append(f"\n**Prix actuel** : ${r['prix']:,.4f}")
            lignes.append(f"**Market Cap** : {fmt(r['market_cap'])}")
            lignes.append(f"**Volume 24h** : {fmt(r['volume'])}")
            lignes.append(f"**Liquidité** : {r['liquidite']:.5f} (ratio vol/cap)")
            if "variation_7j" in r.index:
                v7 = float(r["variation_7j"])
                tendance = "haussière" if v7 > 0 else "baissière"
                lignes.append(f"**Tendance 7j** : {fmt_var(v7)}% — marché {tendance}")
            if "ath" in r.index:
                recul = ((r["prix"] - r["ath"]) / r["ath"] * 100)
                lignes.append(f"**ATH** : ${r['ath']:,.2f} · Recul : {recul:.1f}%")
            if "categorie" in r.index:
                lignes.append(f"**Catégorie** : {r['categorie']} · Créée en {int(r['annee_creation']) if 'annee_creation' in r.index else '?'}")

        # ── CAS : question sur le risque / volatilité ───────────
        elif contient(kw_risque):
            graphique = "perf"
            lignes.append("## Analyse du risque du marché")
            if "variation_7j" in data.columns:
                df_v = data.copy(); df_v["vn"] = var_to_float(df_v["variation_7j"])
                plus_volatile = df_v.reindex(df_v["vn"].abs().sort_values(ascending=False).index).head(5)
                lignes.append("**Cryptos les plus volatiles sur 7 jours :**")
                for _, r in plus_volatile.iterrows():
                    sens = "↑" if float(r["variation_7j"]) >= 0 else "↓"
                    lignes.append(f"- **{r['crypto']}** : {sens} {fmt_var(float(r['variation_7j']))}%")
                pire = df_v.loc[df_v["vn"].idxmin()]
                lignes.append(f"\n→ **{pire['crypto']}** est la plus risquée cette semaine ({fmt_var(float(pire['variation_7j']))}%).")
                meileure_liq = data.loc[data["liquidite"].idxmax()]
                lignes.append(f"→ Pour minimiser le risque, privilégiez des cryptos liquides comme **{meileure_liq['crypto']}** (liquidité : {meileure_liq['liquidite']:.5f}).")

        # ── CAS : question sur la liquidité / volume ────────────
        elif contient(kw_liquide):
            graphique = "liquidite_top"
            top_liq = data.sort_values("liquidite", ascending=False).head(5)
            lignes.append("## Analyse de la liquidité")
            lignes.append("La liquidité (ratio volume/market_cap) indique à quel point une crypto est activement échangée.")
            lignes.append("\n**Top 5 cryptos les plus liquides :**")
            for i, (_, r) in enumerate(top_liq.iterrows(), 1):
                lignes.append(f"{i}. **{r['crypto']}** — liquidité : {r['liquidite']:.5f} · volume : {fmt(r['volume'])}")
            top1 = top_liq.iloc[0]
            lignes.append(f"\n→ **{top1['crypto']}** est de loin la plus liquide : son volume représente {top1['liquidite']*100:.2f}% de sa capitalisation chaque jour.")

        # ── CAS : domination / répartition ─────────────────────
        elif contient(kw_domina):
            graphique = "pie"
            btc = data[data["crypto"] == "Bitcoin"]
            eth = data[data["crypto"] == "Ethereum"]
            lignes.append("## Domination du marché")
            total = data["market_cap"].sum()
            top3 = data.sort_values("market_cap", ascending=False).head(3)
            pct_top3 = top3["market_cap"].sum() / total * 100
            lignes.append(f"Le top 3 représente **{pct_top3:.1f}%** de la capitalisation totale du marché ({fmt(total)}).")
            lignes.append("\n**Répartition des leaders :**")
            for _, r in top3.iterrows():
                lignes.append(f"- **{r['crypto']}** : {fmt(r['market_cap'])} — {r['pct_market']:.2f}% du marché")
            if not btc.empty:
                lignes.append(f"\n→ Bitcoin domine avec **{btc.iloc[0]['pct_market']:.1f}%** — c'est l'indicateur de confiance du marché crypto.")

        # ── CAS : performances / variation ─────────────────────
        elif contient(kw_perf):
            graphique = "perf"
            if "variation_7j" in data.columns:
                df_v = data.copy(); df_v["vn"] = var_to_float(df_v["variation_7j"])
                top3_h = df_v.nlargest(3, "vn")
                top3_b = df_v.nsmallest(3, "vn")
                lignes.append("## Performances sur 7 jours")
                lignes.append("**Meilleures performances :**")
                for _, r in top3_h.iterrows():
                    lignes.append(f"- **{r['crypto']}** : +{r['vn']:.1f}%")
                lignes.append("\n**Moins bonnes performances :**")
                for _, r in top3_b.iterrows():
                    lignes.append(f"- **{r['crypto']}** : {r['vn']:.1f}%")
                moy = df_v["vn"].mean()
                tendance = "globalement haussier" if moy > 0 else "globalement baissier"
                lignes.append(f"\n→ Le marché est **{tendance}** sur 7 jours (moyenne : {moy:+.2f}%).")

        # ── CAS : ATH / records historiques ────────────────────
        elif contient(kw_ath) and "ath" in data.columns:
            graphique = "market_cap_top"
            data_ath = data.copy()
            data_ath["recul"] = ((data_ath["prix"] - data_ath["ath"]) / data_ath["ath"] * 100)
            proche_ath = data_ath.sort_values("recul", ascending=False).head(5)
            loin_ath   = data_ath.sort_values("recul").head(5)
            lignes.append("## Analyse des All-Time Highs (ATH)")
            lignes.append("**Cryptos les plus proches de leur ATH :**")
            for _, r in proche_ath.iterrows():
                lignes.append(f"- **{r['crypto']}** : ATH ${r['ath']:,.2f} · recul {r['recul']:.1f}%")
            lignes.append("\n**Cryptos les plus éloignées de leur ATH :**")
            for _, r in loin_ath.iterrows():
                lignes.append(f"- **{r['crypto']}** : ATH ${r['ath']:,.2f} · recul {r['recul']:.1f}%")
            loin1 = loin_ath.iloc[0]
            lignes.append(f"\n→ **{loin1['crypto']}** est à {abs(loin1['recul']):.0f}% sous son ATH : c'est potentiellement une opportunité si les fondamentaux sont bons.")

        # ── CAS : investissement / meilleure opportunité ────────
        elif contient(kw_invest):
            graphique = "scatter"
            lignes.append("## Analyse des opportunités d'investissement")
            lignes.append("*Attention : ceci est une analyse de données, pas un conseil financier.*")
            lignes.append("\n**Critères d'évaluation :** liquidité, variation 7j, recul ATH, capitalisation.")
            # Score composite
            df_score = data.copy()
            df_score["score_liq"]  = df_score["liquidite"].rank()
            df_score["score_cap"]  = df_score["market_cap"].rank()
            if "variation_7j" in df_score.columns:
                df_score["score_var"] = var_to_float(df_score["variation_7j"]).rank()
            else:
                df_score["score_var"] = 0
            df_score["score_total"] = df_score["score_liq"] + df_score["score_cap"] + df_score["score_var"]
            top5 = df_score.nlargest(5, "score_total")
            lignes.append("\n**Top 5 cryptos selon score composite :**")
            for i, (_, r) in enumerate(top5.iterrows(), 1):
                lignes.append(f"{i}. **{r['crypto']}** — cap {fmt(r['market_cap'])} · liquidité {r['liquidite']:.5f}")
            top1 = top5.iloc[0]
            lignes.append(f"\n→ **{top1['crypto']}** ressort en tête : forte capitalisation, bonne liquidité, tendance positive.")

        # ── CAS : question sur les moyennes ────────────────────
        elif contient(kw_moyenne):
            graphique = "market_cap_top"
            lignes.append("## Statistiques moyennes du marché")
            lignes.append(f"- **Prix moyen** : ${data['prix'].mean():,.4f}")
            lignes.append(f"- **Prix médian** : ${data['prix'].median():,.4f}")
            lignes.append(f"- **Market cap moyenne** : {fmt(data['market_cap'].mean())}")
            lignes.append(f"- **Volume moyen 24h** : {fmt(data['volume'].mean())}")
            lignes.append(f"- **Liquidité moyenne** : {data['liquidite'].mean():.5f}")
            if "variation_7j" in data.columns:
                moy_var = var_to_float(data["variation_7j"]).mean()
                lignes.append(f"- **Variation 7j moyenne** : {moy_var:+.2f}%")
            lignes.append(f"\n→ L'écart entre prix moyen (${data['prix'].mean():,.2f}) et médian (${data['prix'].median():,.4f}) montre que **Bitcoin tire fortement la moyenne vers le haut**.")

        # ── CAS : totaux du marché ──────────────────────────────
        elif contient(kw_total):
            graphique = "pie"
            total_cap = data["market_cap"].sum()
            total_vol = data["volume"].sum()
            lignes.append("## Totaux du marché")
            lignes.append(f"- **Capitalisation totale** : {fmt(total_cap)}")
            lignes.append(f"- **Volume total 24h** : {fmt(total_vol)}")
            lignes.append(f"- **Ratio volume/cap global** : {total_vol/total_cap:.4f}")
            top3 = data.sort_values("market_cap", ascending=False).head(3)
            pct = top3["market_cap"].sum() / total_cap * 100
            lignes.append(f"\n→ Les 3 premières cryptos ({', '.join(top3['crypto'].tolist())}) représentent **{pct:.1f}%** du marché total.")

        # ── CAS : catégories ───────────────────────────────────
        elif contient(kw_categorie) and "categorie" in data.columns:
            graphique = "categorie"
            cats = data.groupby("categorie").agg(nb=("crypto","count"), cap=("market_cap","sum")).sort_values("cap", ascending=False)
            lignes.append("## Répartition par catégorie")
            for cat, row in cats.iterrows():
                pct = row["cap"] / data["market_cap"].sum() * 100
                exemples = ", ".join(data[data["categorie"]==cat]["crypto"].head(3).tolist())
                lignes.append(f"- **{cat}** ({int(row['nb'])} cryptos) — {fmt(row['cap'])} · {pct:.1f}% du marché")
                lignes.append(f"  *Ex : {exemples}*")
            top_cat = cats.index[0]
            lignes.append(f"\n→ **{top_cat}** est la catégorie dominante en capitalisation.")

        # ── CAS : carte / scatter ──────────────────────────────
        elif contient(kw_scatter):
            graphique = "scatter"
            lignes.append("## Carte de positionnement du marché")
            lignes.append("La carte Volume vs Market Cap (échelle log) révèle la position de chaque crypto :")
            lignes.append("- **En haut à droite** : grandes capitalisations très actives (BTC, ETH)")
            lignes.append("- **En bas à gauche** : petites cryptos peu échangées")
            lignes.append("- **La taille des points** représente le prix de la crypto")
            top_pos = data.sort_values("liquidite", ascending=False).head(3)
            lignes.append(f"\n→ Les plus actives sur la carte : {', '.join(top_pos['crypto'].tolist())}")

        # ── CAS : cryptos avec le minimum (faibles) ────────────
        elif contient(kw_moins):
            graphique = "market_cap_top"
            lignes.append("## Cryptos les moins bien positionnées")
            bot5_cap = data.nsmallest(5, "market_cap")
            lignes.append("**Plus faibles capitalisations :**")
            for _, r in bot5_cap.iterrows():
                lignes.append(f"- **{r['crypto']}** : {fmt(r['market_cap'])}")
            bot5_liq = data.nsmallest(5, "liquidite")
            lignes.append("\n**Moins liquides (difficiles à revendre) :**")
            for _, r in bot5_liq.iterrows():
                lignes.append(f"- **{r['crypto']}** : liquidité {r['liquidite']:.6f}")
            lignes.append(f"\n→ **{bot5_cap.iloc[0]['crypto']}** a la plus faible capitalisation ({fmt(bot5_cap.iloc[0]['market_cap'])}) — à surveiller.")

        # ── CAS : non reconnu → réponse générale ───────────────
        else:
            graphique = "market_cap_top"
            lignes.append("## Aperçu général du marché")
            leader = data.loc[data["market_cap"].idxmax()]
            lignes.append(f"Le marché analysé couvre **{len(data)} cryptomonnaies** pour une capitalisation totale de **{fmt(data['market_cap'].sum())}**.")
            lignes.append(f"\n**Leader** : {leader['crypto']} avec {fmt(leader['market_cap'])} ({leader['pct_market']:.1f}% du marché)")
            if "variation_7j" in data.columns:
                df_v = data.copy(); df_v["vn"] = var_to_float(df_v["variation_7j"])
                moy = df_v["vn"].mean()
                lignes.append(f"**Tendance 7j** : {'hausse' if moy > 0 else 'baisse'} moyenne de {moy:+.2f}%")
            lignes.append("\n*Essaie une question plus précise comme : «quelle est la crypto la plus liquide ?» ou «compare bitcoin et ethereum»*")

        return "\n".join(lignes), graphique, cibles

    # ── Interface ──────────────────────────────────────────────
    st.markdown("""
    <div style="background:#0d1420;border:1px solid #1e2d47;border-left:3px solid #3d85c8;border-radius:10px;padding:.8rem 1.1rem;margin-bottom:1rem;">
      <div style="font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;color:#3a5a7a;margin-bottom:.3rem;">Moteur d'analyse — Français naturel</div>
      <div style="font-size:.82rem;color:#8aa4be;line-height:1.5;">
        Pose n'importe quelle question en français. Ex : <em>«&nbsp;Quelle crypto est la plus risquée&nbsp;?»</em> ·
        <em>«&nbsp;Compare bitcoin et ethereum&nbsp;»</em> · <em>«&nbsp;Quelle est la meilleure opportunité&nbsp;?»</em>
      </div>
    </div>
    """, unsafe_allow_html=True)

    question = st.text_input(
        "",
        placeholder="Ex : Quelle crypto a le meilleur potentiel ? · Compare solana et cardano · Quelles sont les plus risquées ?",
        label_visibility="collapsed",
        key="question_libre"
    )

    if question:
        reponse, graphique, cibles = analyser_question(question, data)

        # ── Affichage de la réponse ────────────────────────────
        st.markdown('<div class="sec">Analyse</div>', unsafe_allow_html=True)
        st.markdown(reponse)

        # ── Graphique automatique selon le type détecté ────────
        st.markdown('<div class="sec">Visualisation</div>', unsafe_allow_html=True)

        if graphique == "compare_2" and len(cibles) >= 2:
            r1, r2 = cibles[0], cibles[1]
            ca, cb = st.columns(2)
            with ca: st.markdown(render_cmp_card(r1,"#3d85c8",r2), unsafe_allow_html=True)
            with cb: st.markdown(render_cmp_card(r2,"#2ea87e",r1), unsafe_allow_html=True)
            cg1, cg2 = st.columns(2)
            with cg1:
                fig = c_bar(pd.DataFrame([r1,r2]),"market_cap",f"Market Cap",["#3d85c8","#2ea87e"],h=3)
                st.pyplot(fig, use_container_width=False); plt.close(fig)
            with cg2:
                fig = c_bar(pd.DataFrame([r1,r2]),"volume",f"Volume 24h",["#3d85c8","#2ea87e"],h=3)
                st.pyplot(fig, use_container_width=False); plt.close(fig)

        elif graphique == "fiche_1" and len(cibles) == 1:
            r = cibles[0]
            cf = st.columns(4)
            for cu, lbl, val in [
                (cf[0],"Prix",    f"${r['prix']:,.4f}"),
                (cf[1],"Cap",     fmt(r["market_cap"])),
                (cf[2],"Volume",  fmt(r["volume"])),
                (cf[3],"Liquid.", f"{r['liquidite']:.5f}"),
            ]:
                with cu: st.markdown(f'<div class="rc"><div class="rc-l">{lbl}</div><div class="rc-v">{val}</div></div>', unsafe_allow_html=True)

        elif graphique == "perf" and "variation_7j" in data.columns:
            fig = c_perf(data); st.pyplot(fig, use_container_width=False); plt.close(fig)

        elif graphique == "liquidite_top":
            fig = c_bar(data.sort_values("liquidite",ascending=False).head(8),"liquidite","Top 8 — Liquidité")
            st.pyplot(fig, use_container_width=False); plt.close(fig)

        elif graphique == "pie":
            tp = data.sort_values("market_cap",ascending=False).head(8)
            reste = data["market_cap"].sum() - tp["market_cap"].sum()
            fig = c_pie(list(tp["market_cap"])+[reste], list(tp["crypto"])+["Autres"], "Répartition Market Cap")
            st.pyplot(fig, use_container_width=False); plt.close(fig)

        elif graphique == "scatter":
            fig = c_scatter(data); st.pyplot(fig, use_container_width=False); plt.close(fig)

        elif graphique == "categorie":
            fig = c_cat(data)
            if fig: st.pyplot(fig, use_container_width=False); plt.close(fig)

        else:
            fig = c_bar(data.sort_values("market_cap",ascending=False).head(8),"market_cap","Top 8 — Market Cap")
            st.pyplot(fig, use_container_width=False); plt.close(fig)

# ══ TAB 2 ── Classements ══════════════════════════════════════
with tab2:
    col_sel, col_n = st.columns([2,1])
    with col_sel:
        colonne = st.selectbox("Trier par",["market_cap","prix","volume","liquidite"],
                               format_func=lambda x:{"market_cap":"Market Cap","prix":"Prix","volume":"Volume","liquidite":"Liquidité"}[x])
    with col_n:
        n_top = st.selectbox("Afficher",[5,10,15,20,len(data)],
                             format_func=lambda x:f"Top {x}" if x!=len(data) else "Tout")
    top_d = data.sort_values(colonne,ascending=False).head(n_top)
    cc, ct = st.columns([1.2,1])
    with cc:
        fig=c_bar(top_d,colonne,f"Top {n_top} — {colonne.replace('_',' ').title()}",[PALETTE[i%len(PALETTE)] for i in range(len(top_d))],h=4)
        st.pyplot(fig, use_container_width=False); plt.close(fig)
    with ct:
        acols=[c for c in ["crypto","symbole",colonne,"rang_cap","variation_7j"] if c in data.columns]
        st.dataframe(top_d[acols].reset_index(drop=True), use_container_width=True, hide_index=True, height=320)

# ══ TAB 3 ── Comparaison directe ═════════════════════════════
with tab3:
    noms = list(data["crypto"])
    cs1, cs2 = st.columns(2)
    with cs1: ch1 = st.selectbox("Crypto 1", noms, index=0, key="c1")
    with cs2: ch2 = st.selectbox("Crypto 2", noms, index=min(1,len(noms)-1), key="c2")
    r1 = data[data["crypto"]==ch1].iloc[0]
    r2 = data[data["crypto"]==ch2].iloc[0]
    ca2,cb2 = st.columns(2)
    with ca2: st.markdown(render_cmp_card(r1,"#3d85c8",r2), unsafe_allow_html=True)
    with cb2: st.markdown(render_cmp_card(r2,"#2ea87e",r1), unsafe_allow_html=True)
    st.markdown('<div style="height:.8rem"></div>', unsafe_allow_html=True)
    cg1,cg2,cg3 = st.columns(3)
    for cu,cd,tg in [(cg1,"prix","Prix"),(cg2,"market_cap","Market Cap"),(cg3,"volume","Volume 24h")]:
        with cu:
            fig=c_bar(pd.DataFrame([r1,r2]),cd,tg,["#3d85c8","#2ea87e"],h=3)
            st.pyplot(fig, use_container_width=False); plt.close(fig)

# ══ TAB 4 ── Données ═════════════════════════════════════════
with tab4:
    show_cols=[c for c in ["rang_cap","crypto","symbole","prix","volume","market_cap","liquidite","pct_market","variation_7j","variation_30j","ath","recul_ath","categorie","annee_creation"] if c in data.columns]
    st.dataframe(
        data[show_cols].sort_values("rang_cap").style.background_gradient(subset=["prix","volume","market_cap"], cmap="Blues", axis=0),
        use_container_width=True, hide_index=True, height=500
    )

# ── SIDEBAR ACTIONS ───────────────────────────────────────────
if b_apercu:
    st.markdown('<div class="sec">Aperçu global</div>', unsafe_allow_html=True)
    ca,cb = st.columns(2)
    with ca:
        fig=c_bar(data.sort_values("market_cap",ascending=False).head(8),"market_cap","Market Cap — Top 8"); st.pyplot(fig, use_container_width=False); plt.close(fig)
    with cb:
        fig=c_cat(data)
        if fig: st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_top_cap:
    st.markdown('<div class="sec">Top 5 · Market Cap</div>', unsafe_allow_html=True)
    fig=c_bar(data.sort_values("market_cap",ascending=False).head(5),"market_cap","Top 5 Market Cap"); st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_top_prix:
    st.markdown('<div class="sec">Top 5 · Prix</div>', unsafe_allow_html=True)
    fig=c_bar(data.sort_values("prix",ascending=False).head(5),"prix","Top 5 Prix"); st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_top_vol:
    st.markdown('<div class="sec">Top 5 · Volume</div>', unsafe_allow_html=True)
    fig=c_bar(data.sort_values("volume",ascending=False).head(5),"volume","Top 5 Volume"); st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_top_liq:
    st.markdown('<div class="sec">Top 5 · Liquidité</div>', unsafe_allow_html=True)
    fig=c_bar(data.sort_values("liquidite",ascending=False).head(5),"liquidite","Top 5 Liquidité"); st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_perf and "variation_7j" in data.columns:
    st.markdown('<div class="sec">Performances 7 jours</div>', unsafe_allow_html=True)
    fig=c_perf(data); st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_scatter:
    st.markdown('<div class="sec">Carte du marché</div>', unsafe_allow_html=True)
    fig=c_scatter(data); st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_cat:
    st.markdown('<div class="sec">Répartition par catégorie</div>', unsafe_allow_html=True)
    fig=c_cat(data)
    if fig: st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_pie_cap:
    st.markdown('<div class="sec">Camembert — Market Cap</div>', unsafe_allow_html=True)
    tp=data.sort_values("market_cap",ascending=False).head(8); reste=data["market_cap"].sum()-tp["market_cap"].sum()
    fig=c_pie(list(tp["market_cap"])+[reste],list(tp["crypto"])+["Autres"],"Répartition Market Cap"); st.pyplot(fig, use_container_width=False); plt.close(fig)

if b_liste:
    st.markdown('<div class="sec">Toutes les cryptos</div>', unsafe_allow_html=True)
    lc=[c for c in ["rang_cap","crypto","symbole","prix","volume","market_cap","liquidite","categorie"] if c in data.columns]
    st.dataframe(data[lc].sort_values("rang_cap"), use_container_width=True, hide_index=True)
