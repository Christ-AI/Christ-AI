# Christ OGUIAMAH

Étudiant en intelligence artificielle, je travaille sur le traitement du langage, l’explicabilité des modèles et l’évaluation expérimentale. Une question traverse mes projets : qu’apprend réellement le modèle, et quelle expérience permet de le vérifier ?

## Trois expériences à découvrir

| Question | Expérience | Résultat observé |
|---|---|---|
| Un classifieur reconnaît-il le contenu d’un forum ou sa mise en forme ? | [TF-IDF et SVM sur 20 Newsgroups](etudes/nlp.ipynb) | Sur 7 532 textes de test, le F1 macro passe de 0,856 à 0,690 après retrait des en-têtes, signatures et citations. |
| Deux méthodes expliquent-elles la même prédiction de la même façon ? | [TreeSHAP et LIME sur la réadmission](etudes/xai.ipynb) | Sur 30 observations, environ 40 % des trois premières variables sont communes aux deux méthodes. |
| Un modèle linéaire améliore-t-il une prévision à un jour ? | [Consommation électrique d’un foyer](etudes/energie.ipynb) | Sur 145 jours évaluables, la MAE de Ridge atteint 0,183 kW contre 0,186 kW pour la valeur de la veille. |

## Projets appliqués

- **[Vision par ordinateur : papier ou plastique ?](vision-tri/README.md)** — Deux CNN entraînés en cours, un modèle téléchargeable et une réévaluation sur 96 images avec matrice de confusion.
- **[Interroger un catalogue CSV avec MCP](data-query-mcp/README.md)** — Un client découvre le schéma, envoie une requête SQL et reçoit des agrégats calculés localement.
- **[Segmentation des marchés immobiliers](etudes/marches.ipynb)** — Comparer les profils de 1 104 observations département-trimestre de 2022 à 2024 à partir d’un export DVF agrégé inclus dans le dépôt.

- **[Speech-to-Plot](https://github.com/Christ-AI/data-viz-speech-to-plot)** — Transformer une demande en français en graphique sur un tableau de données.
- **[Évaluation de l’anglais oral](https://github.com/Christ-AI/Evaluation-Niveau-Anglais)** — Transcrire un enregistrement et produire un retour linguistique structuré selon le CECRL.
- **[Clustering de mesures cytologiques](https://github.com/Christ-AI/Reduction-de-dimension-et-Clustering)** — Explorer 569 observations par ACP et comparer cinq partitions K-means. [Lire l’expérience exécutée](etudes/clustering.ipynb).
- **[Transactions immobilières en France et au Royaume-Uni](etudes/immobilier.ipynb)** — Auditer près de deux millions de lignes pour déterminer si les dates disponibles permettent d’étudier la liquidité.
- **[Indice de sentiment de marché](etudes/sentiment.ipynb)** — Recalculer un indicateur à partir de son export archivé et documenter un écart de 3,07 points.

## Autres travaux du cursus

[Représentations BERT et lexicales, TP historique](etudes/tp8-bert.ipynb) · [Commande d’un bras KUKA simulé](etudes/robotique.ipynb) · [Simulation brownienne et contrôles de moments](etudes/brownien.ipynb) · [Laboratoires réseau](https://github.com/Christ-AI/Projet-reseau) · [Atelier Docker](https://github.com/Christ-AI/tp3-docker-project)

## Rejouer les études

Les notebooks contiennent le protocole, le code, la sortie numérique et ses limites. Le TP BERT est conservé comme archive du cours. Les neuf autres études ont été exécutées lors de la préparation de ce portfolio.

Pour les études statistiques, installer les dépendances dans un environnement Python 3.13 puis ouvrir le notebook voulu avec Jupyter. Pour TreeSHAP et LIME, utiliser le fichier requirements-xai.txt. Le TP BERT et la simulation PyBullet utilisent leurs propres environnements, décrits dans leurs notebooks.

~~~sh
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab
~~~

Les études XAI et immobilière utilisent des exports préparés localement. Le protocole et les résultats agrégés sont consultables sur GitHub. Les chemins attendus pour relancer le calcul figurent dans chaque notebook.

