import pandas as  pd
import re

def clean_column_names(df):
    """
    Nettoie les noms de colonnes pour les rendre compatibles avec MySQL :
    - Minuscules
    - Espaces remplacés par des underscores
    - Parenthèses et leur contenu supprimés
    - Underscores multiples fusionnés
    - Underscores en début/fin supprimés
    """
    new_columns = []
    for col in df.columns:
        col_clean = col.strip().lower()
        col_clean = re.sub(r'\(.*?\)', '', col_clean)  # supprime les parenthèses
        col_clean = col_clean.replace(" ", "_")
        col_clean = re.sub(r'_+', '_', col_clean)      # fusionne les underscores multiples
        col_clean = col_clean.strip("_")               # supprime les underscores en début/fin

        # Si le nom commence par un chiffre, on le déplace à la fin
        if col_clean[0].isdigit():
            # Sépare le chiffre du reste et inverse l'ordre
            col_clean = re.sub(r'^(\d+)(.*)', r'\2_\1', col_clean)
        new_columns.append(col_clean)

    df.columns = new_columns
    return df

def clean_whitespace(df):
    """
    Supprime les espaces en début/fin dans les cellules texte.
    Evite les erreurs de correspondance lors des jointures SQL.
    """
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()
    return df

# def clean_duplicates(df):
#     """
#     Supprime les lignes entièrement dupliquées.
#     """
#     nb_avant = len(df)
#     df = df.drop_duplicates()
#     nb_apres = len(df)
#     if nb_avant != nb_apres:
#         print(f"{nb_avant - nb_apres} doublon(s) supprimé(s).")
#     return df

def clean_all(df):
    """
    Applique toutes les fonctions de nettoyage dans l'ordre.
    Fonction principale à appeler avant chaque import.
    """
    df = clean_column_names(df)
    df = clean_whitespace(df)
    # df = clean_duplicates(df)
    return df