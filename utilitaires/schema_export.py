import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

conn = mysql.connector.connect(
    host="localhost",
    user="palworld",
    password="Inca77",
    database="palworld_database"
)

cursor = conn.cursor()

# Récupère la liste de toutes les tables
cursor.execute("SHOW TABLES;")
tables = [row[0] for row in cursor.fetchall()]

# Pour chaque table, écrit un fichier txt avec les colonnes et types
for table in tables:
    cursor.execute(f"DESCRIBE {table};")
    colonnes = cursor.fetchall()
    
    with open(f"rapports/{table}_schema.txt", "w") as f:
        f.write(f"Table : {table}\n")
        f.write("=" * 40 + "\n")
        f.write(f"{'Colonne':<30} {'Type':<20} {'Null':<6} {'Clé':<6}\n")
        f.write("-" * 40 + "\n")
        for col in colonnes:
            # col = (nom, type, null, key, default, extra)
            f.write(f"{col[0]:<30} {col[1]:<20} {col[2]:<6} {col[3]:<6}\n")

cursor.close()
conn.close()

print("Fichiers générés dans rapports/")