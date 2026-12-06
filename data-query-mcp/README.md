# Interroger un catalogue CSV avec MCP

Version de démonstration issue d’un atelier sur le Model Context Protocol. Un client MCP peut découvrir le schéma et interroger le catalogue par SQL. Le serveur lit le CSV fourni, convertit les champs numériques et construit une base SQLite en mémoire pour chaque requête.

Installer Python et mcp==1.26.0. Dans le client MCP, choisir le transport stdio, le chemin du Python de cet environnement comme commande, puis le chemin absolu de server.py comme argument. La variable facultative CATALOG_CSV permet de désigner un autre catalogue avec les mêmes colonnes.

1. Appeler describe_schema.
2. Appeler run_query avec la requête ci-dessous.

~~~sql
SELECT region, SUM(quantity) AS units FROM catalog GROUP BY region ORDER BY region
~~~

Les résultats sont plafonnés à 100 lignes. Le jeu d’exemple contient des produits fictifs. La reconstruction en mémoire à chaque appel convient à une démonstration sur petit fichier.

## Démonstration locale

Depuis ce dossier, lancer les commandes suivantes. Le client démarre le serveur, lit le schéma et vérifie les trois totaux du jeu fourni.

~~~sh
python -m pip install mcp==1.26.0
python demo.py
~~~

| Région | Unités |
|---|---:|
| East | 120 |
| North | 450 |
| South | 125 |
