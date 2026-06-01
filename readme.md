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





