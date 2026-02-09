"""
storage.py - Connexion et opérations MongoDB
C'est l'équivalent de database.py + crud.py du Projet product-manageent-api,
mais pour MongoDB au lieu de PostgreSQL.
"""

from pymongo import MongoClient
from datetime import datetime, timezone
import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "market_data_pipeline")

# === CONNEXION ===
# MongoClient = le câble vers MongoDB (comme create_engine pour PostgreSQL)
client = MongoClient(MONGODB_URI)
db = client[DATABASE_NAME]

# === COLLECTIONS ===
# En MongoDB, une "collection" = l'équivalent d'une "table" en SQL
# Mais sans schéma fixe — chaque document peut avoir des champs différents
crypto_collection = db["crypto_prices"]
forex_collection = db["forex_rates"]
news_collection = db["financial_news"]
logs_collection = db["pipeline_logs"]


def sauvegarder_crypto(data: dict):
    """
    Sauvegarde les données crypto dans MongoDB.

    En MongoDB, on fait .insert_one(document) au lieu de
    db.add() + db.commit() en SQLAlchemy.

    Le document est un simple dictionnaire Python — MongoDB
    le stocke tel quel en JSON. Pas besoin de définir une table !
    """
    data["timestamp"] = datetime.now(timezone.utc)
    data["type"] = "crypto"
    result = crypto_collection.insert_one(data)
    return result.inserted_id


def sauvegarder_forex(data: dict):
    """Sauvegarde les taux de change."""
    data["timestamp"] = datetime.now(timezone.utc)
    data["type"] = "forex"
    result = forex_collection.insert_one(data)
    return result.inserted_id


def sauvegarder_news(articles: list):
    """Sauvegarde une liste d'articles."""
    for article in articles:
        article["timestamp"] = datetime.now(timezone.utc)
        article["type"] = "news"
    if articles:
        result = news_collection.insert_many(articles)
        return len(result.inserted_ids)
    return 0


def log_pipeline(etape: str, statut: str, details: str = ""):
    """
    Enregistre chaque étape du pipeline dans MongoDB.
    C'est du LOGGING — essentiel en production pour debugger.
    """
    logs_collection.insert_one({
        "etape": etape,
        "statut": statut,
        "details": details,
        "timestamp": datetime.now(timezone.utc),
    })


def get_dernieres_cryptos(limit: int = 10):
    """Récupère les dernières données crypto."""
    return list(crypto_collection.find().sort("timestamp", -1).limit(limit))


def get_derniers_forex(limit: int = 10):
    """Récupère les derniers taux de change."""
    return list(forex_collection.find().sort("timestamp", -1).limit(limit))


def get_dernieres_news(limit: int = 10):
    """Récupère les dernières actualités."""
    return list(news_collection.find().sort("timestamp", -1).limit(limit))


def get_stats():
    """Statistiques globales de la base."""
    return {
        "crypto_records": crypto_collection.count_documents({}),
        "forex_records": forex_collection.count_documents({}),
        "news_records": news_collection.count_documents({}),
        "logs_records": logs_collection.count_documents({}),
    }