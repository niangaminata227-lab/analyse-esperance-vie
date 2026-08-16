# Analyse de l'évolution de l'espérance de vie mondiale (1950-2007)

Projet d'analyse de données utilisant Python (pandas, matplotlib) sur le
jeu de données public **Gapminder**, qui couvre l'espérance de vie, la
population et le PIB par habitant pour la majorité des pays du monde,
entre 1950 et 2007.

## Objectif

Répondre à une question concrète : **comment l'espérance de vie moyenne
a-t-elle évolué par continent sur cette période ?**

## Méthodologie

1. **Exploration des données** : vérification de la structure, des types
   de données et des valeurs manquantes (aucune valeur manquante trouvée).
2. **Nettoyage** : retrait de la catégorie "FSU" (ex-URSS), qui n'est pas
   un continent mais une catégorie technique du dataset d'origine.
3. **Analyse** : calcul de l'espérance de vie moyenne par continent, pour
   la première et la dernière année disponibles.
4. **Visualisation** : graphique de l'évolution par continent sur toute
   la période.

## Résultats clés

- L'**Afrique** progresse de 41,4 à 55,1 ans (+13,7 ans), mais reste la
  plus basse des continents.
- L'**Asie** connaît la progression la plus marquée : de 53,7 à 70,7 ans
  (+17 ans).
- L'**Europe** reste en tête sur toute la période (65,8 → 77,3 ans).

## Résultat visuel

![Évolution de l'espérance de vie](evolution_esperance_vie.png)

## Outils utilisés

- Python 3
- pandas (manipulation de données)
- matplotlib (visualisation)

## Données

Source : [Gapminder dataset (via plotly)](https://github.com/plotly/datasets)

## Auteure

[Aminata Niang] — Étudiante en bioinformatique
