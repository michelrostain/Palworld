import pandas as pd
import re

def pre_import_validation(filepath):

    df = pd.read_csv(filepath, encoding="utf-8-sig")
    nom_fichier = filepath.split("/")[-1].replace(".csv", "")

    with open(f"rapports/Validation_{nom_fichier}.txt", "w", encoding="utf-8") as f:

        f.write(f"{'='*50}\n")
        f.write(f"FICHIER : {filepath}\n")
        f.write(f"Dimensions : {df.shape[0]} lignes x {df.shape[1]} colonnes\n")
        f.write(f"{'='*50}\n")

        # 1. VALEURS MANQUANTES
        f.write("\n>>> 1. VALEURS MANQUANTES\n")
        manquantes = df.isnull().sum()
        manquantes = manquantes[manquantes > 0]
        if manquantes.empty:
            f.write("Aucune valeur manquante.\n")
        else:
            f.write(manquantes.to_string() + "\n")

        # 2. COHERENCE DES TYPES
        f.write("\n>>> 2. COHERENCE DES TYPES\n")
        for col in df.columns:
            dtype = str(df[col].dtype)
            if dtype in ["int64", "float64"]:
                f.write(f"  OK  | {col} ({dtype})\n")
            else:
                nb_uniques = df[col].nunique()
                if nb_uniques <= 3:
                    f.write(f"  ??? | {col} ({dtype}) -> valeurs : {df[col].unique()}\n")
                else:
                    f.write(f"  OK  | {col} ({dtype}) -> {nb_uniques} valeurs uniques\n")

        # 3. CARACTERES SPECIAUX
        f.write("\n>>> 3. CARACTERES SPECIAUX\n")
        colonnes_texte = df.select_dtypes(include="object").columns
        for col in colonnes_texte:
            problemes = df[col].dropna().apply(
                lambda x: bool(re.search(r'[",\n]', str(x)))
            )
            nb_problemes = problemes.sum()
            if nb_problemes > 0:
                f.write(f"  /!\\ | {col} -> {nb_problemes} cellule(s) avec virgule/guillemet/saut de ligne\n")
        if not any(
            df[col].dropna().apply(lambda x: bool(re.search(r'[",\n]', str(x)))).any()
            for col in colonnes_texte
        ):
            f.write("Aucun caractère spécial problématique détecté.\n")

        # 4. DOUBLONS
        f.write("\n>>> 4. DOUBLONS\n")
        nb_doublons = df.duplicated().sum()
        if nb_doublons == 0:
            f.write("Aucun doublon détecté.\n")
        else:
            f.write(f"  /!\\ | {nb_doublons} ligne(s) dupliquée(s) détectée(s)\n")

        # Vérifie si des noms de colonnes commencent par un chiffre
        f.write("\n>>> 5. NOMS DE COLONNES INVALIDES\n")
        for col in df.columns:
            if col[0].isdigit():
                f.write(f"  /!\\ | '{col}' commence par un chiffre — possible décalage de données\n")


        f.write(f"\n{'='*50}\n")
        f.write("Validation terminée.\n")
        f.write(f"{'='*50}\n")

    # sys.stdout n'est jamais touché
    print(f"Rapport sauvegardé : Validation_{nom_fichier}.txt")
