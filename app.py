# Moteur de l'app web
import streamlit as st

# Pour manipuler les données sous forme de dataframe 
import pandas as pd

#Pour créer des graphiques
import matplotlib.pyplot as plt

# Connection base de données
import mysql.connector

import numpy as np

# Pour lire les variables d'environnement, ici le mot de passe
from dotenv import load_dotenv
import os

# ─────────────────────────────────────────────
# CONNEXION MySQL
# ─────────────────────────────────────────────
# Va chercher le mot de passe
load_dotenv()

# OPtimisation de performmance : garde la connexion en mémoire pour éviter de se reconnecter à chaque interaction
@st.cache_resource  
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="palworld",
        password=os.getenv("DBPASSWORD"),
        database="palworld_database"
    )

def run_query(sql):
    # Exécute une requête SQL et retourne un DataFrame pandas.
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
st.markdown("# Exploration des données de combat, compétences et comportements des Pals.")

# ─────────────────────────────────────────────
# QUESTIONS a et b : côte à côte
# ─────────────────────────────────────────────

col1, col2 = st.columns(2)  # crée deux colonnes de largeur égale

# ── Colonne gauche : question a ──
with col1:
    st.header("a. Distribution de la taille des Pals")

    df_size = run_query("""
        SELECT volume_size, COUNT(*) AS nb_pals
        FROM combat_attribute
        GROUP BY volume_size
        ORDER BY nb_pals DESC
    """)

    ordre = ["XS", "S", "M", "L", "XL"]
    df_size["volume_size"] = pd.Categorical(df_size["volume_size"], categories=ordre, ordered=True)
    df_size = df_size.sort_values("volume_size")

    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(
        df_size["volume_size"],
        df_size["nb_pals"],
        color=["#5DCAA5", "#1D9E75", "#0F6E56", "#378ADD", "#185FA5"],
        edgecolor="white",
        width=0.6
    )
    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            str(int(bar.get_height())),
            ha="center", va="bottom", fontsize=10
        )
    ax.set_xlabel("Taille", fontsize=11)
    ax.set_ylabel("Nombre de Pals", fontsize=11)
    ax.set_title("Répartition par taille", fontsize=13)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    st.pyplot(fig)

# ── Colonne droite : question b ──
with col2:
    st.header("b. Distribution de la catégorie des Pals")

    df_cat = run_query("""
        SELECT 
            REPLACE(genuscategory, 'EPalGenusCategoryType::', '') AS categorie,
            COUNT(*) AS nb_pals
        FROM combat_attribute
        WHERE genuscategory IS NOT NULL
        GROUP BY genuscategory
        ORDER BY nb_pals DESC
    """)

    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(
        df_cat["categorie"],
        df_cat["nb_pals"],
        color="#378ADD",
        edgecolor="white",
        width=0.6
    )
    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.3,
            str(int(bar.get_height())),
            ha="center", va="bottom", fontsize=10
        )
    ax.set_xlabel("Catégorie", fontsize=11)
    ax.set_ylabel("Nombre de Pals", fontsize=11)
    ax.set_title("Répartition par catégorie", fontsize=13)
    ax.set_xticklabels(df_cat["categorie"], rotation=45, ha="right", fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    st.pyplot(fig)


col1, col2 = st.columns(2)  # crée deux colonnes de largeur égale

# ─────────────────────────────────────────────
# QUESTION c : Distribution des points de vie des Pals
# ─────────────────────────────────────────────

with col1:  # ou col2 selon sa position dans la paire
    st.header("c. Distribution des points de vie des Pals")

    df_hp = run_query("""
        SELECT
            CASE
                WHEN hp < 100  THEN '60-99'
                WHEN hp < 150  THEN '100-149'
                WHEN hp < 300  THEN '150-299'
                WHEN hp < 500  THEN '300-499'
                WHEN hp < 5000 THEN '500-4999'
                WHEN hp < 6000 THEN '5000-5999'
                WHEN hp < 7000 THEN '6000-6999'
                ELSE                '7000+'
            END AS tranche_hp,
            COUNT(*) AS nb_pals
        FROM hidden_attribute
        GROUP BY tranche_hp
        ORDER BY MIN(hp)
    """)

    fig, ax = plt.subplots(figsize=(6, 4))

    bars = ax.bar(
        df_hp["tranche_hp"],
        df_hp["nb_pals"],
        color="#378ADD",
        edgecolor="white",
        width=0.6
    )

    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.3,
            str(int(bar.get_height())),
            ha="center", va="bottom", fontsize=10
        )

    ax.set_xlabel("Tranche de points de vie", fontsize=11)
    ax.set_ylabel("Nombre de Pals", fontsize=11)
    ax.set_title("Distribution des points de vie", fontsize=13)
    ax.set_xticklabels(df_hp["tranche_hp"], rotation=45, ha="right", fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)


# ─────────────────────────────────────────────
# QUESTION d : Distribution de la rareté des Pals
# ─────────────────────────────────────────────

with col2:  # ou col2 selon sa position dans la paire
    st.header("d. Distribution de la rareté des Pals")

    df_rarity = run_query("""
            SELECT
                CASE
                    WHEN rarity = 0  THEN '0'
                    WHEN rarity < 3  THEN '1-2'
                    WHEN rarity < 5  THEN '3-4'
                    WHEN rarity < 7  THEN '5-6'
                    WHEN rarity < 9  THEN '7-8'
                    WHEN rarity < 11 THEN '9-10'
                    WHEN rarity = 20 THEN '20'
                END AS tranche_rarity,
                COUNT(*) AS nb_pals
            FROM hidden_attribute
            GROUP BY tranche_rarity
            ORDER BY MIN(rarity)
        """)
    fig, ax = plt.subplots(figsize=(6, 4))

    bars = ax.bar(
        df_rarity["tranche_rarity"],
        df_rarity["nb_pals"],
        color="#378ADD",
        edgecolor="white",
        width=0.6
    )

    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.3,
            str(int(bar.get_height())),
            ha="center", va="bottom", fontsize=10
        )

    ax.set_xlabel("Echelle de rareté", fontsize=11)
    ax.set_ylabel("Nombre de Pals", fontsize=11)
    ax.set_title("Distribution de la rareté", fontsize=13)
    ax.set_xticklabels(df_rarity["tranche_rarity"], rotation=45, ha="right", fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)


col1, col2 = st.columns(2)  # crée deux colonnes de largeur égale

# ─────────────────────────────────────────────
# QUESTION e : Distribution des points de vie des Pals
# ─────────────────────────────────────────────

with col1:  # ou col2 selon sa position dans la paire
    st.header("e. Distribution de la conso alimentaire des Pals")

    df_hp = run_query("""
        SELECT foodamount, COUNT(*) as nb_pals
        FROM hidden_attribute
        GROUP BY foodamount
        ORDER BY foodamount
    """)

    fig, ax = plt.subplots(figsize=(6, 4))

    bars = ax.bar(
        df_hp["foodamount"],
        df_hp["nb_pals"],
        color="#378ADD",
        edgecolor="white",
        width=0.6
    )

    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.3,
            str(int(bar.get_height())),
            ha="center", va="bottom", fontsize=10
        )

    ax.set_xlabel("Echelle de consommation alimentaire", fontsize=11)
    ax.set_ylabel("Nombre de Pals", fontsize=11)
    ax.set_title("Distribution de la consommation alimentaire", fontsize=13)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)


    # ─────────────────────────────────────────────
# QUESTION f : Pals utiles au ranch
# ─────────────────────────────────────────────

with col2:
    st.header("f. Pals utiles au ranch")

    df_ranch = run_query("""
        SELECT english_name, ranch_items
        FROM job_skills
        WHERE ranch_items IS NOT NULL
        ORDER BY english_name
    """)

    st.dataframe(
        df_ranch.rename(columns={
            "english_name": "Pal",
            "ranch_items": "Produits"
        }),
        hide_index=True,
        height=490
    )


col1, col2 = st.columns(2)  # crée deux colonnes de largeur égale

# ─────────────────────────────────────────────
# QUESTION g : Distribution de la rareté des Pals
# ─────────────────────────────────────────────

with col1:  # ou col2 selon sa position dans la paire
    st.header("g. Distribution de la puissance des Pals")

    df_power = run_query("""
            SELECT
                CASE
                    WHEN d_total_4 < 300  THEN '250-299'
                    WHEN d_total_4 < 349  THEN '300-349'
                    WHEN d_total_4 < 399  THEN '350-399'
                    WHEN d_total_4 < 449  THEN '400-449'
                    WHEN d_total_4 < 499  THEN '450-499'
                    WHEN d_total_4 < 549  THEN '500+'
                END AS tranche_power,
                COUNT(*) AS nb_pals
            FROM combat_attribute
            GROUP BY tranche_power
            ORDER BY MIN(d_total_4)
        """)
    fig, ax = plt.subplots(figsize=(6, 4))

    bars = ax.bar(
        df_power["tranche_power"],
        df_power["nb_pals"],
        color="#378ADD",
        edgecolor="white",
        width=0.6
    )

    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.3,
            str(int(bar.get_height())),
            ha="center", va="bottom", fontsize=10
        )

    ax.set_xlabel("Puissance", fontsize=11)
    ax.set_ylabel("Nombre de Pals", fontsize=11)
    ax.set_title("Distribution de la puissance", fontsize=13)
    ax.set_xticklabels(df_power["tranche_power"], rotation=45, ha="right", fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)


# ─────────────────────────────────────────────
# QUESTION h : Corrélations entre attributs de combat
# ─────────────────────────────────────────────

with col2:  # ou col2 selon sa position dans la paire
    st.header("h. Corrélations entre les attributs de combat")

    df_combat = run_query("""
        SELECT hp, melee_attack, remote_attack, defense, rarity, endurance, d_total_4
        FROM combat_attribute
    """)

    col_select1, col_select2 = st.columns(2)

    with col_select1:
        axe_x = st.selectbox(
            "Axe X",
            options=["hp", "melee_attack", "remote_attack", "defense", "rarity", "endurance", "d_total_4"],
            index=0
        )

    with col_select2:
        axe_y = st.selectbox(
            "Axe Y",
            options=["hp", "melee_attack", "remote_attack", "defense", "rarity", "endurance", "d_total_4"],
            index=1
        )

    fig, ax = plt.subplots(figsize=(8, 5))

    # Nuage de points
    ax.scatter(
        df_combat[axe_x],
        df_combat[axe_y],
        color="#378ADD",
        alpha=0.6,
        edgecolor="white",
        s=60
    )

    # Calcul de la droite de régression
    coeffs = np.polyfit(df_combat[axe_x], df_combat[axe_y], deg=1)
    # coeffs[0] = pente, coeffs[1] = ordonnée à l'origine
    droite = np.poly1d(coeffs)

    # Tracé de la droite
    x_range = np.linspace(df_combat[axe_x].min(), df_combat[axe_x].max(), 100)
    ax.plot(x_range, droite(x_range), color="#E05C2A", linewidth=2, label="Tendance")

    ax.set_xlabel(axe_x, fontsize=12)
    ax.set_ylabel(axe_y, fontsize=12)
    ax.set_title(f"Corrélation entre {axe_x} et {axe_y}", fontsize=14)
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)


# ─────────────────────────────────────────────
# Rarity vs Foodamount
# ─────────────────────────────────────────────

col1, col2 = st.columns(2)  # crée deux colonnes de largeur égale

with col1:  # ou col2 selon sa position dans la paire
    st.header("#**Parti pris**\n##Rareté vs Consommation alimentaire\n")

    df_food_rarity = run_query("""
        SELECT h.foodamount, ca.rarity
        FROM hidden_attribute h
        JOIN combat_attribute ca ON h.code_name = ca.codename
        WHERE ca.rarity < 20
    """)

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.scatter(
        df_food_rarity["rarity"],
        df_food_rarity["foodamount"],
        color="#378ADD",
        alpha=0.6,
        edgecolor="white",
        s=60
    )

    coeffs = np.polyfit(df_food_rarity["rarity"], df_food_rarity["foodamount"], deg=1)
    droite = np.poly1d(coeffs)
    x_range = np.linspace(df_food_rarity["rarity"].min(), df_food_rarity["rarity"].max(), 100)
    ax.plot(x_range, droite(x_range), color="#E05C2A", linewidth=2, label="Tendance")

    ax.set_xlabel("Rareté", fontsize=12)
    ax.set_ylabel("Consommation alimentaire", fontsize=12)
    ax.set_title("Rareté vs Consommation alimentaire", fontsize=14)
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)


# ─────────────────────────────────────────────
# Rarity vs Total_Skills
# ─────────────────────────────────────────────

with col2:  # ou col2 selon sa position dans la paire
    st.header("Rareté vs Total_skills")

    df_skill_rarity = run_query("""
        SELECT 
            h.code_name,
            h.rarity,
            j.total_skills
        FROM hidden_attribute h
        JOIN combat_attribute c ON h.code_name = c.codename
        JOIN job_skills j ON c.id = j.id
        WHERE h.rarity < 15
    """)

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.scatter(
        df_skill_rarity["rarity"],
        df_skill_rarity["total_skills"],
        color="#378ADD",
        alpha=0.6,
        edgecolor="white",
        s=60
    )

    coeffs = np.polyfit(df_skill_rarity["rarity"], df_skill_rarity["total_skills"], deg=1)
    droite = np.poly1d(coeffs)
    x_range = np.linspace(df_skill_rarity["rarity"].min(), df_skill_rarity["rarity"].max(), 100)
    ax.plot(x_range, droite(x_range), color="#E05C2A", linewidth=2, label="Tendance")

    ax.set_xlabel("Rareté", fontsize=12)
    ax.set_ylabel("Total des skills", fontsize=12)
    ax.set_title("Rareté vs total des skills", fontsize=14)
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)


# ─────────────────────────────────────────────
# Rarity vs Score Production
# ─────────────────────────────────────────────
col1, col2 = st.columns(2)  # crée deux colonnes de largeur égale

with col1:  # ou col2 selon sa position dans la paire
    st.header("Rareté vs Score de production")

    df_prod_rarity = run_query("""
        SELECT 
            ca.rarity,
            (h.breathing_fire + h.watering + h.planting + h.generate_electricity + 
            h.oilextraction + h.logging + h.mining + h.collection + h.manual) AS score_production
        FROM hidden_attribute h
        JOIN combat_attribute ca ON h.code_name = ca.codename
        WHERE ca.rarity < 15
    """)

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.scatter(
        df_prod_rarity["rarity"],
        df_prod_rarity["score_production"],
        color="#378ADD",
        alpha=0.6,
        edgecolor="white",
        s=60
    )

    coeffs = np.polyfit(df_prod_rarity["rarity"], df_prod_rarity["score_production"], deg=1)
    droite = np.poly1d(coeffs)
    x_range = np.linspace(df_prod_rarity["rarity"].min(), df_prod_rarity["rarity"].max(), 100)
    ax.plot(x_range, droite(x_range), color="#E05C2A", linewidth=2, label="Tendance")

    ax.set_xlabel("Rareté", fontsize=12)
    ax.set_ylabel("Score de production", fontsize=12)
    ax.set_title("Rareté vs Score de production", fontsize=14)
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)


# ─────────────────────────────────────────────
# Rarity vs Score Soin
# ─────────────────────────────────────────────
with col2:  # ou col2 selon sa position dans la paire
    st.header("Rareté vs Score de soin")

    df_soin_rarity = run_query("""
        SELECT 
            ca.rarity,
            (h.pharmaceutical + h.cool_down + h.carry + h.pasture) AS score_soin
        FROM hidden_attribute h
        JOIN combat_attribute ca ON h.code_name = ca.codename
        WHERE ca.rarity < 15
    """)

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.scatter(
        df_soin_rarity["rarity"],
        df_soin_rarity["score_soin"],
        color="#5DCAA5",
        alpha=0.6,
        edgecolor="white",
        s=60
    )

    coeffs = np.polyfit(df_soin_rarity["rarity"], df_soin_rarity["score_soin"], deg=1)
    droite = np.poly1d(coeffs)
    x_range = np.linspace(df_soin_rarity["rarity"].min(), df_soin_rarity["rarity"].max(), 100)
    ax.plot(x_range, droite(x_range), color="#E05C2A", linewidth=2, label="Tendance")

    ax.set_xlabel("Rareté", fontsize=12)
    ax.set_ylabel("Score de soin", fontsize=12)
    ax.set_title("Rareté vs Score de soin", fontsize=14)
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)