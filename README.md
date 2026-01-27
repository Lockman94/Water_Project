# 💧 Prédiction de l’état d’hydratation

Projet de **machine learning** visant à prédire l’état d’hydratation d’une personne à partir de données physiologiques, comportementales et environnementales.

---

## 📌 Présentation du projet

Une bonne hydratation est essentielle pour la santé et les performances physiques.  
Ce projet propose un **modèle de classification binaire** permettant de déterminer si une personne est :

- **0 → Bien hydratée**
- **1 → Mal hydratée**

---

## 🎯 Objectif

Développer un modèle capable de prédire l’état d’hydratation à partir de données quotidiennes telles que :
- l’âge
- le poids
- la consommation d’eau
- l’activité physique
- les conditions météorologiques

---

## 📊 Données et variables

Chaque observation est décrite par les variables suivantes :

| Variable | Description |
|--------|------------|
| Age | Âge de la personne |
| Weight_kg | Poids (en kg) |
| Water_Intake_Liters | Consommation d’eau par jour (en litres) |
| Physical_Activity | Niveau d’activité physique (0 = faible, 1 = modéré, 2 = élevé) |
| Weather | Conditions météo (0 = froid, 1 = tempéré, 2 = chaud) |

### Format d’entrée
[Age, Weight_kg, Water_Intake_Liters, Physical_Activity, Weather]


---

## 🧪 Exemple de données

```python
X = [
    [30, 75, 3.8, 1, 0],  # bonne hydratation
    [45, 90, 2.0, 2, 2],  # mauvaise hydratation
    [22, 65, 3.2, 1, 1],  # bonne hydratation
    [60, 100, 1.5, 0, 2]  # mauvaise hydratation
]

y = [0, 1, 0, 1]


