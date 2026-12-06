# Christ OGUIAMAH

Étudiant en intelligence artificielle, je développe et j’évalue des modèles en Python. Mes projets portent sur le traitement du langage, la vision et l’analyse de données. J’accorde une attention particulière au choix du jeu de test et à ce qu’une comparaison permet vraiment de conclure.

## Études expérimentales

| Projet | Question et résultat | À consulter |
|---|---|---|
| Classification de textes | Que reconnaît un SVM dans un message de forum ? Sur 7 532 textes de test, retirer les en-têtes ramène le F1 macro de 0,856 à 0,819. Retirer aussi les signatures et les citations le ramène à 0,690. | [Cinq expériences sur 20 Newsgroups](https://github.com/Christ-AI/Christ-AI/blob/main/etudes/nlp.ipynb) |
| Vision par ordinateur | Un CNN entraîné en cours reconnaît correctement 59 des 96 images papier/plastique du test équilibré. Les erreurs sont détaillées par classe et les poids peuvent être essayés sur une nouvelle photo. | [Modèle, inférence et matrice de confusion](https://github.com/Christ-AI/Christ-AI/tree/main/vision-tri) |
| Clustering exploratoire | Sur 569 observations cytologiques, deux groupes maximisent la silhouette parmi cinq candidats. Deux modèles ajustés séparément retrouvent des partitions proches sur les observations réservées, avec un ARI médian de 0,895 sur 30 répétitions. | [Protocole, notebook et résultats](https://github.com/Christ-AI/Reduction-de-dimension-et-Clustering) |
| Prévision électrique à un jour | Sur 145 jours évaluables, Ridge réduit la MAE de 0,0022 kW face à la valeur de la veille. L’intervalle à 95 % par blocs hebdomadaires inclut zéro. Le gain reste incertain pour ce foyer. | [Série UCI, références et mesure d’incertitude](https://github.com/Christ-AI/Christ-AI/blob/main/etudes/energie.ipynb) |

## Deux applications à essayer

**[Speech-to-Plot](https://github.com/Christ-AI/data-viz-speech-to-plot)** transforme une demande en français en spécification de graphique. La démonstration locale génère une comparaison de moyennes à partir du CSV fourni. Quatre tests vérifient les trois types de tracés et la gestion d’une colonne inconnue. Les modes texte libre et voix utilisent des services externes.

**[Data Query MCP](https://github.com/Christ-AI/Christ-AI/tree/main/data-query-mcp)** relie un client MCP à un catalogue CSV via SQLite. La démonstration démarre le serveur, consulte le schéma et vérifie les quantités agrégées pour trois régions. Elle fonctionne localement.

## Reproduire les résultats

Pour les notebooks NLP et énergie, installer les dépendances dans un environnement Python 3.13 puis ouvrir Jupyter depuis ce dépôt.

~~~sh
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab
~~~

Le notebook NLP charge le corpus public au premier lancement. L’étude énergie indique le fichier UCI à télécharger. Les données de clustering sont intégrées à scikit-learn. Le modèle de vision est fourni avec son environnement dédié et accepte une image personnelle. La reproduction de sa matrice de confusion nécessite les images de test du cours.
