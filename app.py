import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector

# ─────────────────────────────────────────────
# CONNEXION MySQL
# ─────────────────────────────────────────────
@st.cache_resource  # garde la connexion en mémoire pour éviter de se reconnecter à chaque interaction
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="ton_mot_de_passe",  # ← remplace ici
        database="palworld_database"
    )

def run_query(sql):
    """Exécute une requête SQL et retourne un DataFrame pandas."""
    conn = get_connection()
    return pd.read_sql(sql, conn)

# ─────────────────────────────────────────────
# CONFIGURATION DE LA PAGE
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Palworld - Analyse des Pals",
    layout="wide"
)

st.title("Analyse des Pals — Palworld")
st.markdown("Exploration des données de combat, compétences et comportements des Pals.")

# ─────────────────────────────────────────────
# QUESTION a : Distribution de la taille des Pals
# ─────────────────────────────────────────────
st.header("a. Distribution de la taille des Pals")

df_size = run_query("""
    SELECT volume_size, COUNT(*) AS nb_pals
    FROM combat_attribute
    GROUP BY volume_size
    ORDER BY nb_pals DESC
""")

# Ordre logique des tailles
ordre = ["XS", "S", "M", "L", "XL"]
df_size["volume_size"] = pd.Categorical(df_size["volume_size"], categories=ordre, ordered=True)
df_size = df_size.sort_values("volume_size")

# Graphique
fig, ax = plt.subplots(figsize=(7, 4))

bars = ax.bar(
    df_size["volume_size"],
    df_size["nb_pals"],
    color=["#5DCAA5", "#1D9E75", "#0F6E56", "#378ADD", "#185FA5"],
    edgecolor="white",
    width=0.6
)

# Étiquettes de valeur sur chaque barre
for bar in bars:
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        str(int(bar.get_height())),
        ha="center", va="bottom", fontsize=11
    )

ax.set_xlabel("Taille", fontsize=12)
ax.set_ylabel("Nombre de Pals", fontsize=12)
ax.set_title("Répartition des Pals par taille", fontsize=14)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

st.pyplot(fig)

# Tableau récapitulatif sous le graphique
st.dataframe(df_size.rename(columns={"volume_size": "Taille", "nb_pals": "Nombre de Pals"}), hide_index=True)