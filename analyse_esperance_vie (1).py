"""
Projet portfolio : Analyse de l'évolution de l'espérance de vie par continent
Données : Gapminder (1950-2007) - dataset public bien connu en data science

Ce script fait 3 choses :
1. Charge et explore les données (structure, valeurs manquantes)
2. Calcule l'évolution de l'espérance de vie par continent
3. Crée un graphique clair pour présenter les résultats

Comment l'utiliser sur Google Colab :
1. Va sur https://colab.research.google.com
2. Crée un nouveau notebook
3. Copie-colle ce code dans une cellule
4. Remplace la ligne "df = pd.read_csv(...)" par le lien direct du fichier
   (ou uploade le fichier gapminder.csv dans Colab avec l'icône dossier à gauche)
5. Exécute avec Shift+Entrée
"""

import pandas as pd
import matplotlib.pyplot as plt

# ============================================
# ÉTAPE 1 : Charger et explorer les données
# ============================================

# Le fichier peut être téléchargé directement depuis cette source publique
url = "https://raw.githubusercontent.com/plotly/datasets/master/gapminder_unfiltered.csv"
df = pd.read_csv(url)

print("=== Aperçu des données ===")
print(df.head())
print(f"\nNombre de lignes : {df.shape[0]}, colonnes : {df.shape[1]}")
print(f"\nValeurs manquantes par colonne :\n{df.isnull().sum()}")
print(f"\nContinents présents : {df['continent'].unique()}")

# On retire "FSU" (ex-URSS) qui n'est pas un vrai continent, juste une
# catégorie technique du dataset d'origine
df = df[df['continent'] != 'FSU']

# ============================================
# ÉTAPE 2 : Répondre à une question concrète
# ============================================
# Question : comment l'espérance de vie moyenne a-t-elle évolué
# par continent entre le début et la fin de la période ?

first_year = df['year'].min()
last_year = df['year'].max()

debut = df[df['year'] == first_year].groupby('continent')['lifeExp'].mean().round(1)
fin = df[df['year'] == last_year].groupby('continent')['lifeExp'].mean().round(1)

print(f"\n=== Espérance de vie moyenne en {first_year} ===")
print(debut)
print(f"\n=== Espérance de vie moyenne en {last_year} ===")
print(fin)

# ============================================
# ÉTAPE 3 : Visualisation
# ============================================

evolution = df.groupby(['year', 'continent'])['lifeExp'].mean().reset_index()

plt.figure(figsize=(10, 6))
for continent in evolution['continent'].unique():
    data = evolution[evolution['continent'] == continent]
    plt.plot(data['year'], data['lifeExp'], marker='o', markersize=3,
              label=continent, linewidth=2)

plt.title("Évolution de l'espérance de vie par continent (1950-2007)",
          fontsize=13, fontweight='bold')
plt.xlabel("Année")
plt.ylabel("Espérance de vie (années)")
plt.legend(title="Continent", loc='upper left')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("evolution_esperance_vie.png", dpi=150)
plt.show()

print("\nGraphique sauvegardé sous 'evolution_esperance_vie.png'")
