# Reconnaître papier et plastique sur image

Projet académique de classification binaire. Le notebook entraîne deux CNN Keras sur des images redimensionnées en 128 × 128 pixels. Le modèle final combine trois blocs convolutifs et un pooling global. Le dépôt inclut ses poids et le script utilisé pour les réévaluer.

## Résultat de la réévaluation

Sur les 96 images de test du projet, 59 sont correctement classées au seuil de 0,5. Le F1 macro atteint 0,6142 et l’exactitude 61,46 %. Une prédiction constante atteint 50 % d’exactitude sur ce test équilibré.

| Classe réelle | Prédit papier | Prédit plastique |
|---|---:|---:|
| Papier | 31 | 17 |
| Plastique | 20 | 28 |

Aucune image identique octet pour octet n’est commune aux dossiers train et test. Ce contrôle laisse ouverte la présence de vues similaires du même objet. Le test reste trop petit pour conclure à une robustesse en conditions industrielles.

## Essayer le modèle sur une image

Après installation des dépendances de ce dossier, exécuter `python predict.py photo.jpg`. Le script applique le redimensionnement de l’évaluation et le seuil de 0,5. Le score de sortie est celui du réseau. Sa calibration sur des photos prises dans d’autres conditions reste à évaluer.

## Reproduire

Environnement d’évaluation : TensorFlow 2.21.0, Keras 3.14.0, NumPy 2.4.4 et scikit-learn 1.8.0. Chaque dossier fourni doit contenir paper/ et plastic/. Les images du cours sont nécessaires pour reproduire exactement la matrice. Seuls le modèle et le code sont distribués ici.

~~~sh
python -m pip install -r requirements.txt
python evaluate.py --train chemin/train --test chemin/test
~~~

[Notebook d’entraînement](entrainement.ipynb). Pour le relancer, installer également pandas, matplotlib, seaborn et Jupyter, puis définir PAPER_PLASTIC_TRAIN et PAPER_PLASTIC_TEST. Le fichier du modèle permet d’exécuter l’évaluation indépendamment de l’entraînement.

