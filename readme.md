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

### Nettoyage de la base de données SQL   

1) Table combat_attribute     

Le rapport de validation me dit que le document possède 138 lignes et 50 colonnes.
Pour les valeurs manquantes : 

* Les colonnes avec 138 valeurs manquantes peuvent être supprimées : NamePrefixID, AISightResponse.
* Les colonnes avec 137 valeurs manquantes doivent être considérées : est ce que cette valeur unique dans une ligne a un réel impact sur le pal concerné ? : OverrideNameTextID, OverridePartnerSkillTextID, 
* Les colonnes avec peu de valeurs  : Must bring entry 1 : 121 valeurs manquantes et  Must bring entry 2 : 134. On dirait des colonnées destinées à un futur ajout (comme des notres) avec le mot "must" ?
* Nocturnal : la colonne variant peux  avoir les cellules vides remplacées par "no" au lien de NaN
* Riding sprint speed : est ce qu'on peut remplacer les cellules vides par la valeur des cellules de la colonne running_speed ?
* Element2 : les cases vides peuvent rester vides ou  être remplacées par None (ou NaN)
* Variant : la colonne variant peux  avoir les cellules vides remplacées par "no" au lien de NaN

Cohérence des types :

* Les colonnes possédant une seule valeur unique dans toutes les cellules seront supprimées : IsPal, organization, weapon, weaponequip, speed of work, experience_multiplier
* Reformater la colonne Tribe pour supprimer "EPalTribeID::" de toutes les cellules (c'est dans 100% des cellules)
* Reformater la colonne genuscategorie pour supprimer "EPalGenusCategoryType::" de toutes les cellules (c'est dans 100% des cellules)

TOutes les autres tablkes sont nettoyées.   


### Les jointures   

combat_attribute : ID, chinese_name, name    
hidden_attribute : code_name (avec GYM et BOSS extrait dans une autre colonne)
job_skills : ID, english_name, chinese_name

