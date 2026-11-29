# Fiche de choix du projet

**Groupe :** à compléter  
**Membres :** à compléter

## Thème

Prévoir les ventes des magasins de jouets, jeux et loisirs aux États-Unis pendant les fêtes de fin d'année.

## Intérêt du sujet

Comprendre les variations saisonnières et étudier comment un modèle simple peut aider à anticiper les ventes. Chaque membre peut ajouter ici une phrase personnelle sur son intérêt pour le thème.

## Dataset

[U.S. Census Bureau / FRED — Retail Sales: Hobby, Toy, and Game Stores](https://fred.stlouisfed.org/series/MRTSSM45112USN).

Série `MRTSSM45112USN`, mensuelle depuis 1992, en millions de dollars courants, non corrigée des variations saisonnières. Le fichier `data/raw/source.json` précise la date de téléchargement et la couverture du fichier conservé.

## Question

Peut-on prévoir le chiffre d'affaires de ces magasins en novembre et décembre à partir des années précédentes ?

## Tâche et modèle

- Régression : la cible est un montant de ventes.
- Un seul modèle appris : une régression linéaire.
- Variables : mois encodé, tendance temporelle et ventes du même mois de l'année précédente.
- Métrique : MAE, l'erreur absolue moyenne, en millions de dollars.
- Test : années 2024 et 2025, entièrement séparées de l'apprentissage, avec une lecture spécifique de novembre et décembre.
- Horizon de projection : quatre saisons de Noël, de 2026 à 2029, soit huit mois prévus et quatre totaux novembre–décembre.
- Simulation à quatre ans : prévisions des fêtes 2022–2025 depuis une date antérieure à novembre 2022, sans réintroduire les ventes réelles intermédiaires.

## Limites annoncées

Les données décrivent un secteur aux États-Unis et non les ventes d'un magasin français. Novembre et décembre sont étudiés en entier. Le modèle n'identifie pas un effet causal de Noël. Les prix, l'inflation, les promotions et les changements économiques peuvent modifier les ventes. Un test chronologique sur une extraction actuelle ne reproduit pas les anciennes versions des statistiques publiées à l'époque.

À partir de la deuxième année prévue, les ventes du même mois de l'année précédente sont elles-mêmes des prévisions. Cette approche récursive peut propager les erreurs ; les projections à quatre ans ne sont pas présentées comme aussi fiables que celles à quelques mois.
