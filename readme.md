# **Palworld**   

### Préparation de la base de données   

1. **Exploration des CSV :**   
Dans un premier temps, nous explorons les différents fichiers CSV à disposition.    
Les fichiers csv seront nettoyés et organisés en prévision d'un import dans MySql. Ces premières modifications s'effectuent dans "LibreOffice Calc"   

Palworld_Data-comparison of ordinary BOSS attributes :        
Réunir les données dans un même tableau, via une manoeuvre de "unpivot" ou de "melt" : c'est une transformation des titres de colonnes en valeur.   

Palworld_Data-hide pallu attributes :    
Aucun changement à faire avant import.  

Palu combat attribute table :     
Aucun changement à faire avant import.  

Palworld_Data-Palu Job Skills Table :    
Aucun changement à faire avant import.  

Palworld_Data--Palu refresh level :    
Il y a 3 colonnes "name", il faut donc réunir les données dans un seul tableau.   

Palworld_Data-Tower BOSS attribute comparison :   
Transposer les lignes en colonnes.   

2. **Création de la base de données et des tables**   
Pour la création des tables, utilisation d'un outil permettant de générer les commandes MySql (pour les fichiers avec beaucoup de colonnes).    
Pour la vérification des données avant l'import, création d'un fichier texte grace à un code python, qui permet de voir tous les types de données qui sont disponibles dans le fichiers et comment elles sont organisées.     
En début de fichier, lors de la lecture Pandas du CSV, il y a la mention :     
encoding = utf8-sig. Cette mention permet de supprimer l'information du type d'encodage utilisé. Celle ci est automatiquement rajoutée dans Excel, donc les fichoier CSV peuvent être porteur de cette mention qui peut faire planetr l'import de données.


Après la création des tables, l'arborescence à faire  : 

pals-analysis/
├── data/
│   ├── raw/          # CSV sources originaux
│   └── import/       # CSV préparés pour l'import (préfixe IMPORT_)
├── sql/              # fichiers .sql générés
├── reports/          # rapports de validation .txt
├── utils/            # fichiers .py utilitaires
│   ├── CSV_clean.py
│   ├── CSV_clean_nan.py
│   ├── validation.py
│   └── mysql_import.py
├── notebook.ipynb
├── app.py
└── README.md





