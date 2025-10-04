# Instagram Data Insights

Un mini-projet **Data Engineering** qui extrait des informations publiques d'un profil Instagram (posts récents), calcule un **score d'engagement** (*likes + commentaires*) et identifie les **publications les plus engageantes**.

## 🚀 Fonctionnalités
- Extraction simple (HTML) depuis une page publique Instagram (*sans authentification*).
- Sauvegarde structurée au format CSV.
- Analyse des meilleurs posts selon l'engagement.
- Visualisation rapide (bar chart) des Top N posts.

> **Note légale & éthique** : Ce projet interroge des pages **publiques** et respecte un taux de requêtes très faible. Vérifiez toujours les **CGU d’Instagram** et la réglementation locale avant d'utiliser ce code en production. N'utilisez pas ce code pour contourner des mesures techniques, accéder à des données privées, ou pour de la collecte massive (*scraping agressif*).

## 🧱 Architecture
```
instagram-data-insights/
├── data/
│   └── sample_posts.csv
├── src/
│   ├── fetch_instagram.py
│   ├── analyze_engagement.py
│   └── visualize.py
├── notebooks/
├── outputs/
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## ▶️ Utilisation
1) **Extraction** (profil public, ex: `nasa`) :
```bash
python src/fetch_instagram.py --username nasa --out data/posts_data.csv
```
> Si l'extraction échoue (changements côté Instagram), utilisez le **fichier d'exemple** `data/sample_posts.csv` pour démonstration :
```bash
cp data/sample_posts.csv data/posts_data.csv
```

2) **Analyse (Top 5 par engagement)** :
```bash
python src/analyze_engagement.py --infile data/posts_data.csv --top_k 5 --out data/top_posts.csv
```

3) **Visualisation** (bar chart enregistré dans `outputs/top_posts.png`) :
```bash
python src/visualize.py --infile data/top_posts.csv --out outputs/top_posts.png
```

## 📝 Exemple de résultat (Top 5)
| caption | likes | comments | engagement |
|---|---:|---:|---:|
| « Space launch… » | 15200 | 240 | 15440 |
| « New photo from ISS » | 13300 | 180 | 13480 |

## 💡 Idées d'amélioration
- Pipeline **ETL** avec orchestration (Airflow / Prefect).
- Stockage **parquet** et schéma (pydantic) + validation.
- Dashboard **Streamlit** pour démo rapide.
- Ajout d’un **ratio d’engagement** (engagement / followers) si nb de followers disponible.

---
Auteur : **El Mehdi El Hammouti**
