# ╔══════════════════════════════════════════════════════════════╗
# ║          CRYPTOVISION  —  Analyse de marché crypto           ║
# ║          main.py  |  Interface terminal interactive          ║
# ╚══════════════════════════════════════════════════════════════╝

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os
import sys

# ─── CONFIG ────────────────────────────────────────────────────
FICHIER_CSV    = "crypto_data.csv"
FICHIER_EXPORT = "rapport_crypto.txt"
LARGEUR        = 60
SEP            = "═" * LARGEUR
SEP_THIN       = "─" * LARGEUR

COULEURS = {
    "BTC":  "#F7931A", "ETH":  "#627EEA", "SOL":  "#9945FF",
    "ADA":  "#0033AD", "XRP":  "#00AAE4", "AVAX": "#E84142",
    "DOGE": "#C2A633", "MATIC":"#8247E5", "DOT":  "#E6007A",
    "LTC":  "#BFBBBB", "LINK": "#2A5ADA", "ATOM": "#2E3148",
    "default": "#3d85c8"
}

PALETTE = [
    "#3d85c8","#2ea87e","#e8a020","#c84a4a","#9b59b6",
    "#1abc9c","#e67e22","#e74c3c","#3498db","#f39c12"
]


# ─── UTILITAIRES AFFICHAGE ─────────────────────────────────────

def cls():
    os.system("cls" if os.name == "nt" else "clear")

def titre(texte, sous_titre=""):
    print(f"\n{SEP}")
    print(f"  {texte}")
    if sous_titre:
        print(f"  {sous_titre}")
    print(SEP)

def section(texte):
    print(f"\n  ── {texte} {'─' * max(0, LARGEUR - len(texte) - 6)}")

def ligne(label, valeur, unite=""):
    print(f"  {label:<26} {str(valeur):>28} {unite}")

def formater_grand(n):
    """Formater les grands nombres : 1.2B, 450M, etc."""
    try:
        n = float(n)
    except Exception:
        return str(n)
    if n >= 1_000_000_000:
        return f"{n/1_000_000_000:.2f}B"
    elif n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    elif n >= 1_000:
        return f"{n/1_000:.1f}K"
    return f"{n:.4f}"

def barre_ascii(valeur, max_val, largeur=20, char="█"):
    rempli = int((valeur / max_val) * largeur) if max_val > 0 else 0
    return char * rempli + "░" * (largeur - rempli)


# ─── CHARGEMENT ────────────────────────────────────────────────

def charger_donnees(fichier=FICHIER_CSV):
    """Semaine 1 — Lecture, validation et enrichissement du CSV."""
    try:
        data = pd.read_csv(fichier)
    except FileNotFoundError:
        print(f"\n  Fichier '{fichier}' introuvable.")
        sys.exit(1)
    except Exception as e:
        print(f"\n  Erreur de lecture : {e}")
        sys.exit(1)

    obligatoires = {"crypto", "prix", "volume", "market_cap"}
    manquantes = obligatoires - set(data.columns)
    if manquantes:
        print(f"  Colonnes manquantes : {manquantes}")
        sys.exit(1)

    # Metriques calculees (valeur ajoutee analytique)
    data["liquidite"]        = (data["volume"] / data["market_cap"]).round(6)
    data["rang_cap"]         = data["market_cap"].rank(ascending=False).astype(int)
    data["rang_prix"]        = data["prix"].rank(ascending=False).astype(int)
    data["pct_market_total"] = (data["market_cap"] / data["market_cap"].sum() * 100).round(2)
    data["pct_volume_total"] = (data["volume"] / data["volume"].sum() * 100).round(2)

    if "Bitcoin" in data["crypto"].values:
        btc_cap = data.loc[data["crypto"] == "Bitcoin", "market_cap"].values[0]
        data["ratio_vs_btc"] = (data["market_cap"] / btc_cap).round(4)

    print(f"\n  {len(data)} cryptos chargees | {len(data.columns)} colonnes disponibles")
    return data


# ─── STATISTIQUES ──────────────────────────────────────────────

def afficher_apercu(data):
    """Semaine 2 — Tableau de bord statistique complet."""
    titre("APERCU GLOBAL DU MARCHE", f"{len(data)} cryptomonnaies analysees")

    leader   = data.loc[data["market_cap"].idxmax()]
    plus_cher = data.loc[data["prix"].idxmax()]
    plus_liq  = data.loc[data["liquidite"].idxmax()]

    section("Chiffres cles")
    ligne("Capitalisation totale", formater_grand(data["market_cap"].sum()), "$")
    ligne("Volume total 24h",      formater_grand(data["volume"].sum()), "$")
    ligne("Prix moyen",            f"${data['prix'].mean():,.2f}")
    ligne("Prix median",           f"${data['prix'].median():,.4f}")
    ligne("Ecart-type prix",       f"${data['prix'].std():,.2f}")

    section("Leaders")
    sym_leader = f"({leader['symbole']})" if "symbole" in data.columns else ""
    ligne("1er capitalisation",  f"{leader['crypto']} {sym_leader}")
    ligne("Crypto la plus chere", f"{plus_cher['crypto']} — ${plus_cher['prix']:,.2f}")
    ligne("Crypto la + liquide",  f"{plus_liq['crypto']} ({plus_liq['liquidite']:.4f})")

    if "categorie" in data.columns:
        section("Repartition par categorie")
        cats = data.groupby("categorie")["market_cap"].sum().sort_values(ascending=False)
        max_cat = cats.max()
        for cat, cap in cats.items():
            barre = barre_ascii(cap, max_cat, 16)
            print(f"  {cat:<22} {barre}  {formater_grand(cap)}")

    if "variation_7j" in data.columns:
        section("Performances 7 jours")
        df_v = data.copy()
        df_v["var_num"] = df_v["variation_7j"].str.replace("+", "").astype(float)
        top3  = df_v.nlargest(3, "var_num")
        bad3  = df_v.nsmallest(3, "var_num")
        print("  Meilleures :")
        for _, r in top3.iterrows():
            print(f"    + {r['crypto']:<15} {r['variation_7j']:>8}%")
        print("  Moins bonnes :")
        for _, r in bad3.iterrows():
            print(f"    - {r['crypto']:<15} {r['variation_7j']:>8}%")


# ─── FONCTIONS ANALYTIQUES ─────────────────────────────────────

def get_top(data, colonne, n=5, ascending=False):
    return data.sort_values(by=colonne, ascending=ascending).head(n)

def trouver_crypto(data, nom):
    nom = nom.lower()
    masque = data["crypto"].str.lower().str.contains(nom)
    if "symbole" in data.columns:
        masque = masque | data["symbole"].str.lower().str.contains(nom)
    return data[masque]

def afficher_fiche_crypto(row):
    sym = row["symbole"] if "symbole" in row.index else "—"
    rang = row["rang_cap"] if "rang_cap" in row.index else "—"
    titre(f"{row['crypto']}  [{sym}]", f"Rang #{rang} par capitalisation")

    section("Prix et marche")
    ligne("Prix actuel",       f"${row['prix']:,.4f}")
    ligne("Volume 24h",        formater_grand(row["volume"]), "$")
    ligne("Market Cap",        formater_grand(row["market_cap"]), "$")
    ligne("Liquidite",         f"{row['liquidite']:.6f}", "(vol/cap)")
    ligne("Part du marche",    f"{row['pct_market_total']:.2f}%")

    if "ath" in row.index:
        recul = ((row["prix"] - row["ath"]) / row["ath"] * 100)
        ligne("All-Time High",  f"${row['ath']:,.2f}")
        ligne("Recul depuis ATH", f"{recul:.1f}%")

    if "variation_7j" in row.index:
        section("Performances")
        ligne("Variation 7 jours",  str(row["variation_7j"]) + "%")
        ligne("Variation 30 jours", str(row["variation_30j"]) + "%")

    if "categorie" in row.index:
        section("Informations")
        ligne("Categorie",         row["categorie"])
        if "annee_creation" in row.index:
            ligne("Annee creation", str(int(row["annee_creation"])))

def comparer_deux(data, r1, r2):
    titre(f"{r1['crypto']}  vs  {r2['crypto']}")
    metriques = [
        ("Prix ($)",          "prix"),
        ("Volume 24h",        "volume"),
        ("Market Cap",        "market_cap"),
        ("Liquidite",         "liquidite"),
        ("Rang cap.",         "rang_cap"),
        ("Part du marche %",  "pct_market_total"),
    ]
    if "ath" in r1.index:
        metriques.append(("ATH ($)", "ath"))
    if "variation_7j" in r1.index:
        metriques.append(("Variation 7j", "variation_7j"))

    col_w = 16
    print(f"\n  {'Metrique':<22} {r1['crypto']:>{col_w}} {r2['crypto']:>{col_w}}")
    print("  " + SEP_THIN)

    for label, col in metriques:
        v1, v2 = r1[col], r2[col]
        try:
            n1 = float(str(v1).replace("+","").replace("%",""))
            n2 = float(str(v2).replace("+","").replace("%",""))
            cmp = -1 if col == "rang_cap" else 1
            gagnant = " <" if n1*cmp > n2*cmp else (" >" if n2*cmp > n1*cmp else "  ")
        except Exception:
            gagnant = "  "
        s1 = formater_grand(float(v1)) if col in ["market_cap","volume","prix","ath"] else str(v1)
        s2 = formater_grand(float(v2)) if col in ["market_cap","volume","prix","ath"] else str(v2)
        print(f"  {label:<22} {s1:>{col_w}} {s2:>{col_w}}  {gagnant}")

    print(f"\n{SEP}")
    vainqueur_cap = r1["crypto"] if r1["market_cap"] > r2["market_cap"] else r2["crypto"]
    vainqueur_liq = r1["crypto"] if r1["liquidite"] > r2["liquidite"] else r2["crypto"]
    print(f"  Capitalisation dominante : {vainqueur_cap}")
    print(f"  Plus liquide             : {vainqueur_liq}")


# ─── GRAPHIQUES ────────────────────────────────────────────────

def style_chart():
    plt.rcParams.update({
        "figure.facecolor": "#0d1420",
        "axes.facecolor":   "#0d1420",
        "axes.edgecolor":   "#1e2d47",
        "axes.labelcolor":  "#a8bbd4",
        "axes.titlecolor":  "#e8edf5",
        "xtick.color":      "#5a7a9a",
        "ytick.color":      "#5a7a9a",
        "grid.color":       "#1e2d47",
        "grid.linestyle":   "--",
        "text.color":       "#e8edf5",
        "font.family":      "monospace",
    })

def graphique_barres(data, colonne, n=10, titre_g=None):
    style_chart()
    top = get_top(data, colonne, n)
    fig, ax = plt.subplots(figsize=(11, 5))
    couleurs = []
    for _, r in top.iterrows():
        sym = r.get("symbole", "") if "symbole" in top.columns else ""
        couleurs.append(COULEURS.get(sym, COULEURS["default"]))
    barres = ax.bar(top["crypto"], top[colonne], color=couleurs, width=0.6, zorder=3,
                    edgecolor="#0d1420", linewidth=0.5)
    ax.yaxis.grid(True, zorder=0, alpha=0.4)
    ax.set_axisbelow(True)
    ax.set_title(titre_g or f"Top {n} — {colonne.replace('_',' ').title()}", fontsize=13, pad=14)
    for bar in barres:
        h = bar.get_height()
        ax.annotate(formater_grand(h),
                    xy=(bar.get_x() + bar.get_width()/2, h),
                    xytext=(0, 5), textcoords="offset points",
                    ha="center", va="bottom", fontsize=7.5, color="#a8bbd4")
    plt.xticks(rotation=35, ha="right", fontsize=8.5)
    plt.tight_layout()
    plt.show()

def graphique_camembert(data, colonne, n=8, titre_g=None):
    style_chart()
    top = get_top(data, colonne, n)
    reste = data[colonne].sum() - top[colonne].sum()
    labels = list(top["crypto"])
    valeurs = list(top[colonne])
    if reste > 0:
        labels.append("Autres")
        valeurs.append(reste)
    couleurs = [PALETTE[i % len(PALETTE)] for i in range(len(labels))]
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.pie(valeurs, labels=labels, autopct="%1.1f%%", colors=couleurs,
           wedgeprops={"linewidth": 1.5, "edgecolor": "#0d1420"},
           textprops={"color": "#a8bbd4", "fontsize": 9},
           pctdistance=0.82, startangle=140)
    ax.set_title(titre_g or f"Repartition — {colonne.replace('_',' ').title()}", fontsize=13)
    plt.tight_layout()
    plt.show()

def graphique_performance(data):
    if "variation_7j" not in data.columns:
        print("  Colonne variation_7j absente.")
        return
    style_chart()
    df = data.copy()
    df["var_num"] = df["variation_7j"].str.replace("+","").astype(float)
    df = df.sort_values("var_num", ascending=False)
    couleurs = ["#2ea87e" if v >= 0 else "#c84a4a" for v in df["var_num"]]
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(df["crypto"], df["var_num"], color=couleurs, width=0.6, zorder=3,
           edgecolor="#0d1420", linewidth=0.4)
    ax.axhline(0, color="#ffffff", linewidth=0.6, alpha=0.4)
    ax.yaxis.grid(True, zorder=0, alpha=0.3)
    ax.set_axisbelow(True)
    ax.set_title("Variation des prix sur 7 jours (%)", fontsize=13, pad=14)
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f%%"))
    plt.xticks(rotation=35, ha="right", fontsize=8)
    plt.tight_layout()
    plt.show()

def graphique_scatter(data):
    style_chart()
    fig, ax = plt.subplots(figsize=(10, 6))
    for _, r in data.iterrows():
        sym = r["symbole"] if "symbole" in data.columns else r["crypto"][:3]
        couleur = COULEURS.get(sym, COULEURS["default"])
        taille = max(30, min(800, r["prix"] / data["prix"].max() * 800))
        ax.scatter(r["market_cap"], r["volume"], s=taille, color=couleur,
                   alpha=0.75, edgecolors="#0d1420", linewidth=0.5)
        ax.annotate(sym, (r["market_cap"], r["volume"]),
                    fontsize=7, ha="center", va="bottom",
                    xytext=(0, 5), textcoords="offset points", color="#a8bbd4")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Market Cap ($) — echelle log", fontsize=9)
    ax.set_ylabel("Volume 24h ($) — echelle log", fontsize=9)
    ax.set_title("Carte du marche : Volume vs Capitalisation", fontsize=13, pad=14)
    ax.yaxis.grid(True, alpha=0.3)
    ax.xaxis.grid(True, alpha=0.3)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.show()


# ─── EXPORT ────────────────────────────────────────────────────

def exporter_rapport(data):
    lignes = [
        "RAPPORT COMPLET — CRYPTOVISION",
        "=" * 52,
        f"  Cryptos analysees   : {len(data)}",
        f"  Capitalisation tot. : ${data['market_cap'].sum():,.0f}",
        f"  Volume total 24h    : ${data['volume'].sum():,.0f}",
        f"  Prix moyen          : ${data['prix'].mean():,.2f}", ""
    ]
    for titre_s, col in [
        ("TOP 5 MARKET CAP", "market_cap"),
        ("TOP 5 PRIX",        "prix"),
        ("TOP 5 VOLUME",      "volume"),
        ("TOP 5 LIQUIDITE",   "liquidite"),
    ]:
        lignes.append(f"\n{titre_s}")
        lignes.append("-" * 40)
        cols = [c for c in ["crypto","prix","volume","market_cap","liquidite"] if c in data.columns]
        lignes.append(get_top(data, col, 5)[cols].to_string(index=False))

    lignes.append("\n\nSTATISTIQUES DESCRIPTIVES")
    lignes.append("-" * 40)
    num_cols = [c for c in ["prix","volume","market_cap","liquidite"] if c in data.columns]
    lignes.append(data[num_cols].describe().round(4).to_string())

    with open(FICHIER_EXPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lignes))
    print(f"\n  Rapport exporte -> {FICHIER_EXPORT}")


# ─── MOTEUR DE QUESTIONS ───────────────────────────────────────

def traiter_question(data, question):
    """Semaine 3 — Interpretation par mots-cles."""
    q = question.lower().strip()

    if q in ("q", "quit", "quitter", "exit"):
        return False

    if q in ("aide", "help", "?", "commandes"):
        afficher_aide()
        return True

    if q in ("stats", "apercu", "marche", "tableau", "dashboard"):
        afficher_apercu(data)
        return True

    if q == "export":
        exporter_rapport(data)
        return True

    if q in ("liste", "cryptos", "all", "toutes"):
        afficher_liste(data)
        return True

    # Detection de cryptos dans la question
    cryptos_trouvees = []
    for _, row in data.iterrows():
        nom = row["crypto"].lower()
        sym = row["symbole"].lower() if "symbole" in data.columns else ""
        if nom in q or (sym and sym in q.split()):
            cryptos_trouvees.append(row)

    if len(cryptos_trouvees) >= 2:
        comparer_deux(data, cryptos_trouvees[0], cryptos_trouvees[1])
        return True
    if len(cryptos_trouvees) == 1:
        afficher_fiche_crypto(cryptos_trouvees[0])
        return True

    # Questions globales
    if any(w in q for w in ["total","somme","global","marche"]):
        section("Totaux")
        ligne("Market Cap total", formater_grand(data["market_cap"].sum()), "$")
        ligne("Volume total 24h", formater_grand(data["volume"].sum()), "$")
        rep = input("\n  Afficher graphique ? (o/n) : ").lower()
        if rep == "o":
            graphique_camembert(data, "market_cap")
        return True

    if any(w in q for w in ["max","plus grand","eleve","meilleur","premier"]):
        col = _detecter_colonne(q)
        r = data.loc[data[col].idxmax()]
        afficher_fiche_crypto(r)
        return True

    if any(w in q for w in ["min","moins","faible","bas","petit","dernier"]):
        col = _detecter_colonne(q)
        r = data.loc[data[col].idxmin()]
        afficher_fiche_crypto(r)
        return True

    if any(w in q for w in ["moyenne","moyen"]):
        titre("Moyennes du marche")
        ligne("Prix moyen",       f"${data['prix'].mean():,.4f}")
        ligne("Volume moyen",     formater_grand(data["volume"].mean()), "$")
        ligne("Market cap moyen", formater_grand(data["market_cap"].mean()), "$")
        ligne("Liquidite moy.",   f"{data['liquidite'].mean():.6f}")
        if "variation_7j" in data.columns:
            df_v = data.copy()
            df_v["var_num"] = df_v["variation_7j"].str.replace("+","").astype(float)
            ligne("Variation 7j moy.", f"{df_v['var_num'].mean():+.2f}%")
        return True

    if any(w in q for w in ["top","classement","meilleurs","ranking"]):
        n = 5
        for mot in q.split():
            if mot.isdigit():
                n = int(mot)
                break
        col = _detecter_colonne(q)
        top = get_top(data, col, n)
        titre(f"Top {n} — {col.replace('_',' ').title()}")
        _afficher_top_console(top, col)
        rep = input("\n  Afficher graphique ? (o/n) : ").lower()
        if rep == "o":
            graphique_barres(data, col, n)
        return True

    if any(w in q for w in ["liquid","ratio"]):
        top = get_top(data, "liquidite", 5)
        titre("Top 5 Liquidite (vol/cap)")
        _afficher_top_console(top, "liquidite")
        return True

    if any(w in q for w in ["scatter","carte","nuage"]):
        graphique_scatter(data)
        return True

    if any(w in q for w in ["perf","variation","hausse","baisse","7j","7 j"]):
        graphique_performance(data)
        return True

    if any(w in q for w in ["camembert","pie","repartition"]):
        col = _detecter_colonne(q)
        graphique_camembert(data, col)
        return True

    if any(w in q for w in ["graph","bar","visuel","chart"]):
        col = _detecter_colonne(q)
        graphique_barres(data, col)
        return True

    if any(w in q for w in ["categorie","type","famille"]):
        if "categorie" in data.columns:
            titre("Repartition par categorie")
            cats = data.groupby("categorie").agg(
                nb=("crypto","count"),
                cap_total=("market_cap","sum"),
                prix_moy=("prix","mean")
            ).sort_values("cap_total", ascending=False)
            print(f"\n  {'Categorie':<22} {'Nb':>4} {'Cap totale':>14} {'Prix moy':>12}")
            print("  " + SEP_THIN)
            for cat, r in cats.iterrows():
                print(f"  {cat:<22} {r['nb']:>4}  "
                      f"{formater_grand(r['cap_total']):>13}  "
                      f"${r['prix_moy']:>10,.4f}")
        return True

    print("  Question non comprise — tape 'aide' pour la liste des commandes.")
    return True


def _detecter_colonne(q):
    if any(w in q for w in ["prix","price","cher","valeur"]):
        return "prix"
    elif any(w in q for w in ["volume","echange","trade"]):
        return "volume"
    elif any(w in q for w in ["liquid","ratio"]):
        return "liquidite"
    else:
        return "market_cap"

def _afficher_top_console(top, col):
    max_val = top[col].apply(lambda x: float(str(x).replace("+","").replace("%",""))).max()
    print(f"\n  {'#':<4} {'Crypto':<16} {'Valeur':>14}  Barre")
    print("  " + SEP_THIN)
    for i, (_, r) in enumerate(top.iterrows(), 1):
        val = r[col]
        try:
            val_num = float(str(val).replace("+","").replace("%",""))
            barre = barre_ascii(val_num, max_val, 16)
            val_str = formater_grand(val_num) if col in ["market_cap","volume","prix"] else str(val)
        except Exception:
            barre, val_str = "", str(val)
        print(f"  {i:<4} {r['crypto']:<16} {val_str:>14}  {barre}")

def afficher_liste(data):
    titre("LISTE COMPLETE DES CRYPTOS")
    print(f"\n  {'#':<4} {'Crypto':<14} {'Sym':<6} {'Prix':>12} {'Cap':>14} {'Liquid':>10}")
    print("  " + SEP_THIN)
    for _, r in data.sort_values("rang_cap").iterrows():
        sym = r["symbole"] if "symbole" in data.columns else "—"
        print(f"  {r['rang_cap']:<4} {r['crypto']:<14} {sym:<6} "
              f"${r['prix']:>10,.4f}  "
              f"{formater_grand(r['market_cap']):>13}  "
              f"{r['liquidite']:>9.4f}")

def afficher_aide():
    titre("COMMANDES DISPONIBLES")
    cmds = [
        ("stats / apercu",          "Tableau de bord global"),
        ("liste / cryptos",         "Toutes les cryptos"),
        ("top 5 [col]",             "Classement (prix/volume/cap/liquidite)"),
        ("max / min [col]",         "Valeur max ou min d'une colonne"),
        ("moyenne",                 "Moyennes de toutes les metriques"),
        ("total / somme",           "Totaux du marche"),
        ("categorie",               "Repartition par categorie"),
        ("graphique [col]",         "Barchart d'une colonne"),
        ("camembert [col]",         "Pie chart de repartition"),
        ("scatter / carte",         "Nuage Volume vs Market Cap"),
        ("performance / variation", "Graphique variations 7 jours"),
        ("<nom crypto>",            "Fiche complete d'une crypto"),
        ("<crypto1> <crypto2>",     "Comparer deux cryptos"),
        ("export",                  "Exporter rapport en .txt"),
        ("quitter / q",             "Fermer le programme"),
    ]
    print()
    for cmd, desc in cmds:
        print(f"  {cmd:<28} {desc}")


# ─── MAIN ──────────────────────────────────────────────────────

def main():
    cls()
    print("""
  =============================================================
    CRYPTOVISION  —  Analyse de Marche Crypto
    Terminal interactif | Pandas | Matplotlib
  =============================================================
    """)

    # Semaine 1 : chargement + validation
    data = charger_donnees(FICHIER_CSV)

    # Semaine 2 : statistiques descriptives automatiques
    afficher_apercu(data)

    print(f"\n{SEP}")
    print("  Tape 'aide' pour les commandes.")
    print("  Tape le nom d'une crypto pour sa fiche.")
    print("  Tape deux noms pour les comparer.")
    print(f"{SEP}")

    # Semaine 3/4 : boucle interactive
    while True:
        try:
            print()
            q = input("  > ").strip()
            if not q:
                continue
            if not traiter_question(data, q):
                print(f"\n{SEP}")
                print("  Au revoir ! Merci d'avoir utilise CryptoVision.")
                print(f"{SEP}\n")
                break
        except KeyboardInterrupt:
            print(f"\n\n  Session interrompue. A bientot !\n")
            break


if __name__ == "__main__":
    main()
