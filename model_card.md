---
license: mit
language:
- en
datasets:
- iris
metrics:
- accuracy
- f1
pipeline_tag: tabular-classification
---

## Model Details
<!-- Complete after section B.1 -->
Model name : RandomForest
Author : satrgarnet
Date : 09/12/2026
Version : 1.0
Model type : RandomForestClassifier (scikit-learn)
License : MIT

## Intended Use
### Intended Use Cases

Ce modèle est conçu pour classifier les fleurs Iris
en trois espèces : Setosa, Versicolor et Virginica,
à partir de quatre caractéristiques : 
Longueur du sépale, Largeur du sépale, Longueur du pétale et Largeur du pétale

Il est destiné aux étudiants, développeurs et
data scientists dans un contexte pédagogique,
d'expérimentation et d'apprentissage du Machine Learning.

### Out-of-scope Use

Ce modèle n'est pas conçu pour :

- Une utilisation en production sans validation supplémentaire.
- La classification d'autres espèces de fleurs.
- La classification de fleurs à partir d'images.
- La prise de décisions à fort enjeu.
- Une utilisation sur des données différentes de celles
  pour lesquelles il a été entraîné, sans évaluation préalable.

## Factors (Facteurs)
Les performances du modèle peuvent être influencées par la
distribution des variables d'entrée (longueur et largeur
des sépales et des pétales). Des mesures incorrectes ou
éloignées des valeurs observées lors de l'entraînement
peuvent réduire la fiabilité des prédictions.

L'équilibre des classes est également un facteur important.
Le dataset Iris contient 50 observations pour chacune des
trois espèces. Un déséquilibre des classes dans les données
d'entraînement pourrait favoriser la prédiction de certaines
espèces au détriment des autres.

## Metrics (Métriques)
weighted avg       1.00      1.00      1.00        30
Taille du jeu d'entraînement : 120 exemples
Taille du jeu de test        : 30 exemples

## Training Data (Données d'entraînement)
- Nom du dataset : Iris flower dataset
- Source : sklearn.datasets.load_iris
- Provenance : dataset historique publié par Ronald Fisher en 1936.
- Taille totale du dataset : 150 observations
- Taille du jeu d'entraînement : à vérifier dans train.py
- Nombre de variables d'entrée : 4
- Nombre de classes : 3
- Distribution des classes : 50 observations par espèce
  dans le dataset complet.
- Valeurs manquantes : aucune

### Features

Les quatre variables d'entrée sont des mesures exprimées
en centimètres :

- sepal length : longueur du sépale
- sepal width : largeur du sépale
- petal length : longueur du pétale
- petal width : largeur du pétale

### Target

La variable cible correspond à l'espèce de la fleur :

- 0 : Iris Setosa
- 1 : Iris Versicolor
- 2 : Iris Virginica

### Limitations

Le dataset est de petite taille et ne représente que trois
espèces d'Iris. Il ne couvre pas toute la diversité des
fleurs ni l'ensemble des conditions de mesure possibles.

## Evaluation Data (Données d'évaluation)
- Nom du dataset : Iris flower dataset
- Source : sklearn.datasets.load_iris
- Jeu de données : sous-ensemble de test du dataset Iris
- Taille du jeu de test : 30 observations
- Méthode de séparation : train_test_split
- Ratio : 80 % entraînement / 20 % test
- Random state : 42
- Prétraitements : aucun prétraitement spécifique appliqué.

### Justification du choix

Le jeu de test provient du même dataset que celui utilisé
pour l'entraînement, mais contient des observations non
utilisées pendant l'apprentissage.

Cette séparation permet d'évaluer la capacité du modèle
à généraliser sur des données qu'il n'a jamais rencontrées.

## Quantitative Analyses (Analyses quantitatives)
| Classe | Precision | Recall | F1-score |
|---|---|---|---|
| Setosa | ... | ... | ... |
| Versicolor | ... | ... | ... |
| Virginica | ... | ... | ... |

Les performances sont comparées pour chaque espèce afin
d'identifier les classes les moins bien prédites.

## Ethical Considerations (Considérations éthiques)

### Risques d'usage

Ce modèle présente peu de risques éthiques.
Il est destiné à un usage pédagogique et ne doit pas
être utilisé pour des décisions à fort enjeu.

### Biais potentiels

Le dataset est équilibré avec 50 observations par espèce.
Cependant, sa petite taille et sa diversité limitée
ne garantissent pas une bonne représentativité des fleurs
dans les conditions réelles.

## Caveats and Recommendations (Limites et recommandations)

- Dataset de petite taille (150 observations) :
  effectuer des tests supplémentaires avant toute
  utilisation en production.

- Données peu représentatives du monde réel :
  tester le modèle sur des données collectées dans
  des conditions variées.

- Classification limitée à trois espèces d'Iris :
  ne pas utiliser le modèle pour identifier d'autres
  espèces de fleurs.

## Reproductibility
- Git commit (git_sha) : 3b4f551cbb98d5b360a28e22d5149809848fe262
- MLflow run_id : N/A (non utilisé dans ce chapitre)
- Dataset hash : N/A (non utilisé dans ce chapitre)
