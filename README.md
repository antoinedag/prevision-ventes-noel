# Prévoir les ventes de Noël

Projet de Machine Learning sur les ventes mensuelles des magasins de jouets, jeux et loisirs aux États-Unis. La période de Noël correspond à **novembre et décembre entiers**.

## Installer après avoir récupéré le dépôt

Prérequis : **Python 3.12**, Git et VS Code. Cloner ce dépôt (bouton **Code** sur GitHub), puis ouvrir son dossier dans VS Code. L'environnement `.venv` n'est pas publié : chaque collègue doit le créer sur son PC.

Dans le terminal PowerShell du dossier :

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
```

Sur macOS ou Linux :

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
```

Les données et les résultats sont inclus. Aucune clé API ni connexion à FRED n'est nécessaire pour exécuter le notebook.

## Démarrer dans VS Code

Pour une lecture plus courte adaptée au projet B2, ouvrir **`02_ventes_noel_simplifie.ipynb`** et cliquer sur **Exécuter tout** avec le noyau `.venv`. Cette version conserve la méthode et les résultats essentiels en 24 cellules ; ses exports sont enregistrés dans `resultats/simplifie/`. Le notebook `01_ventes_noel.ipynb` conserve les explications détaillées.

1. Ouvrir ce dossier dans VS Code.
2. Installer les extensions recommandées **Python** et **Jupyter**, si elles ne sont pas déjà présentes.
3. Ouvrir `01_ventes_noel.ipynb`.
4. En haut à droite, choisir **Sélectionner le noyau → Environnements Python → .venv**.
5. Cliquer sur **Exécuter tout**. Les données sont déjà enregistrées localement ; le notebook fonctionne sans téléchargement.

Si VS Code ne propose pas l'environnement créé, choisir l'interpréteur `.venv\Scripts\python.exe` sous Windows, ou `.venv/bin/python` sous macOS/Linux.

Pour vérifier le projet sans ouvrir VS Code, après installation :

```powershell
.\.venv\Scripts\python.exe scripts\executer_notebook.py
```

Le script exécute toutes les cellules et enregistre les sorties dans le notebook et le dossier `resultats/`. Sous macOS/Linux, utiliser `.venv/bin/python scripts/executer_notebook.py`.

## Organisation

```text
projet/
├── 01_ventes_noel.ipynb          Notebook principal expliqué et exécuté
├── Projet Final.docx            Consignes du cours
├── README.md                    Point d'entrée
├── requirements.txt             Dépendances Python
├── requirements-lock.txt        Versions exactes utilisées pour la vérification
├── .vscode/                     Interpréteur et extensions conseillées
├── data/
│   ├── raw/                     CSV officiel et provenance
│   └── processed/               Table avec les variables du modèle
├── docs/
│   ├── fiche_choix.md           Fiche du sujet à compléter
│   └── plan_oral.md             Trame pour les huit minutes
├── scripts/
│   ├── telecharger_donnees.py   Actualiser la série officielle
│   └── executer_notebook.py     Exécuter le notebook de bout en bout
└── resultats/                   Graphiques, erreurs et prévisions exportées
```

## Méthode

- **Cible :** ventes mensuelles en millions de dollars courants des États-Unis.
- **Données :** [U.S. Census Bureau, diffusées par FRED](https://fred.stlouisfed.org/series/MRTSSM45112USN), série `MRTSSM45112USN`, non corrigée des variations saisonnières.
- **Modèle unique :** régression linéaire avec mois encodé, tendance et ventes du même mois de l'année précédente.
- **Apprentissage :** observations exploitables jusqu'à décembre 2023.
- **Test :** années 2024 et 2025 ; la MAE est aussi calculée sur leurs quatre mois de novembre–décembre.
- **Repère :** la règle « mêmes ventes que le même mois de l'année précédente » ne fait aucun apprentissage. Elle permet de juger si le modèle apporte quelque chose.
- **Prévisions futures :** novembre et décembre de **2026 à 2029**, soit quatre saisons de Noël et huit mois prévus. Le même type de modèle est réentraîné avec les observations disponibles avant novembre 2026, puis ses coefficients restent fixes.
- **Prévisions récursives :** pour 2026, la valeur à un an est observée en 2025. Pour 2027–2029, elle provient de la prévision du même mois de l'année précédente. Les erreurs peuvent donc se propager.
- **Test sur quatre ans :** une simulation séparée prévoit les huit mois de fêtes 2022–2025 en n'utilisant que les observations antérieures à novembre 2022. La MAE est calculée globalement et pour chaque horizon ; chaque horizon ne contient que deux mois.

Le test à plusieurs mois utilise uniquement le calendrier et des ventes de l'année précédente déjà connues avant le début de chaque année test. Les résultats restent conditionnés à l'extraction actuelle : FRED peut réviser l'historique. La MAE de test n'est ni une garantie de précision future, ni un intervalle de confiance.

## Choisir les années à prévoir

Modifier ces paramètres dans la première cellule de code du notebook, puis **Exécuter tout** :

```python
ANNEE_DEBUT_PREVISION = 2026
NB_ANNEES_PREVISION = 4  # 2026, 2027, 2028 et 2029
ANNEE_DEBUT_BACKTEST = 2022  # quatre saisons historiques déjà observées
```

L'année précédant la première saison prévue doit être connue pour novembre et décembre. Si le nombre d'années augmente, choisir aussi un début de test assez ancien pour disposer de toutes les ventes réelles à comparer.

Les fichiers `resultats/previsions_noel_2026_2029.csv` et `resultats/totaux_noel_2026_2029.csv` contiennent respectivement les huit prévisions mensuelles et les quatre totaux novembre–décembre. La colonne `origine_ventes_an_precedent` distingue les entrées observées des entrées prédites. Les prévisions concernent uniquement novembre–décembre, pas le chiffre d'affaires annuel complet.

Le test annuel 2024–2025 et le test récursif 2022–2025 utilisent des informations différentes : le premier actualise le repère annuel avec des ventes réelles, le second n'introduit aucune vente réelle après sa date de départ. Leurs MAE ne doivent pas être confondues.

## Recréer l'environnement sur un autre PC

Avec Python 3.12 installé, dans le terminal PowerShell du dossier :

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
```

Alternative avec `uv` :

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements-lock.txt
```

## Actualiser les données

La version conservée permet de reproduire les résultats. Une actualisation peut changer l'historique et donc les résultats :

```powershell
.\.venv\Scripts\python.exe scripts\telecharger_donnees.py
```

Relancer ensuite toutes les cellules. Aucun identifiant FRED ni clé API n'est nécessaire pour ce téléchargement CSV. La source, la date d'extraction et l'empreinte SHA-256 figurent dans `data/raw/source.json`.

