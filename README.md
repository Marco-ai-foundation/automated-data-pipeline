# 📡 Pipeline de Collecte de Données Financières

> Pipeline automatisé qui collecte en temps réel des données de cryptomonnaies,
> taux de change et actualités financières, les stocke dans MongoDB
> et génère des rapports visuels.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![MongoDB](https://img.shields.io/badge/MongoDB-7.0-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 🎯 Contexte métier

**Scénario** : En tant que Data Engineer dans une fintech, l'équipe data a besoin
de données de marché fraîches et structurées chaque jour pour alimenter ses analyses
et ses modèles prédictifs.

**Solution** : Un pipeline automatisé qui collecte, stocke et rapporte — sans
intervention humaine.

## 📊 Sources de données

| Source | API | Données collectées | Fréquence |
|--------|-----|-------------------|-----------|
| CoinGecko | Gratuite | Top 10 cryptos (prix, variation, market cap) | Toutes les 30 min |
| ExchangeRate | Gratuite | 9 taux de change EUR → devises | Toutes les 30 min |
| GNews | Gratuite | Actualités financières en français | Toutes les 30 min |

## 🏗️ Architecture du pipeline
```
APIs externes → Collecteurs (collector.py) → MongoDB (storage.py)
                                                    ↓
Scheduler (scheduler.py) → Pipeline (pipeline.py) → Reporter (reporter.py)
                                                          ↓
                                                    reports/*.png
```

## 🖼️ Rapports générés

### Top cryptomonnaies
![Crypto](reports/rapport_crypto.png)

### Taux de change EUR
![Forex](reports/rapport_forex.png)

### État du pipeline
![Pipeline](reports/rapport_pipeline.png)

## 🛠️ Stack technique

- **Langage** : Python 3.14
- **Base de données** : MongoDB (NoSQL)
- **Collecte** : requests (APIs REST)
- **Visualisation** : Matplotlib, Pandas
- **Automatisation** : schedule
- **Logging** : MongoDB (collection dédiée)

## 📁 Structure du projet
```
automated-data-pipeline/
├── README.md
├── requirements.txt
├── .env                    # Config MongoDB (non versionné)
├── src/
│   ├── __init__.py
│   ├── collector.py        # Collecteurs (CoinGecko, ExchangeRate, GNews)
│   ├── storage.py          # Opérations MongoDB
│   ├── pipeline.py         # Orchestrateur principal
│   ├── reporter.py         # Génération de rapports visuels
│   └── scheduler.py        # Automatisation (toutes les 30 min)
├── reports/                # Graphiques générés
├── data/
└── logs/
```

## 🚀 Installation & Utilisation
```bash
git clone https://github.com/Marco-ai-foundation/automated-data-pipeline.git
cd automated-data-pipeline
pip install -r requirements.txt

# Configurer MongoDB dans .env
# MONGODB_URI=mongodb://localhost:27017

# Exécution unique
python -m src.pipeline       # Collecte les données
python -m src.reporter       # Génère les rapports

# Exécution automatique (toutes les 30 min)
python -m src.scheduler
```

## 🔄 SQL vs NoSQL — Pourquoi MongoDB ?

| Critère | SQL (PostgreSQL) | NoSQL (MongoDB) |
|---------|-----------------|-----------------|
| Structure | Schéma fixe (colonnes) | Schéma flexible (documents JSON) |
| Cas d'usage | Données relationnelles | Données d'API, logs, IoT |
| Requêtes | SQL standard | Queries MongoDB |
| Ce projet | ❌ Trop rigide pour des APIs aux formats variés | ✅ Parfait pour stocker des réponses JSON |

## 📚 Ce que j'ai appris

- **Consommation d'APIs REST** : requests, gestion des erreurs, timeouts
- **MongoDB** : connexion, CRUD, collections, requêtes
- **Architecture pipeline** : séparation collecte / stockage / reporting
- **Résilience** : try/except par étape, fallback si API indisponible
- **Automatisation** : scheduling de tâches récurrentes
- **Logging** : traçabilité de chaque exécution du pipeline
- **SQL vs NoSQL** : comprendre quand utiliser l'un ou l'autre

## 🔮 Améliorations possibles

- [ ] Alertes email si un collecteur échoue
- [ ] Dashboard temps réel avec Streamlit
- [ ] Historique des prix pour analyse de tendances
- [ ] Déploiement sur un serveur cloud (AWS Lambda / cron)
- [ ] Ajout de nouvelles sources (météo, bourse, immobilier)
- [ ] Tests unitaires avec mocking des APIs

## 👤 Auteur

**Marco** — Étudiant en ingénierie informatique (ESIEA), future spécialisation IA & Data Science.
En recherche d'alternance Data Analyst / Data Scientist.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://www.linkedin.com/in/marc-olivier-rhamdi-emaleu-kakanou-44a954301/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black)](https://github.com/Marco-ai-foundation)