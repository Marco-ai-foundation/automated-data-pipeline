"""
collector.py - Collecte de données depuis des APIs publiques gratuites
Chaque fonction appelle une API et renvoie les données formatées.
"""

import requests
from datetime import datetime, timezone


# ============================================================
# SOURCE 1 : CoinGecko — Prix des cryptomonnaies (gratuit, sans clé)
# ============================================================
def collecter_crypto():
    """
    Collecte les prix des top cryptomonnaies via CoinGecko.

    requests.get() = fait un GET HTTP vers l'API externe
    C'est exactement comme quand ton navigateur appelait
    GET /produits sur ton API du Projet 3 — sauf que là,
    c'est TON code qui appelle l'API de quelqu'un d'autre.
    """
    print("  📡 Collecte des prix crypto (CoinGecko)...")

    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "eur",  # Prix en euros
        "order": "market_cap_desc",  # Triées par capitalisation
        "per_page": 10,  # Top 10
        "page": 1,
        "sparkline": False,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        # .raise_for_status() lève une erreur si le code HTTP n'est pas 200
        response.raise_for_status()

        cryptos = response.json()  # Convertit la réponse JSON en liste Python

        resultats = []
        for crypto in cryptos:
            resultats.append({
                "nom": crypto["name"],
                "symbole": crypto["symbol"].upper(),
                "prix_eur": crypto["current_price"],
                "variation_24h": crypto.get("price_change_percentage_24h", 0),
                "market_cap_eur": crypto.get("market_cap", 0),
                "volume_24h": crypto.get("total_volume", 0),
                "rang": crypto.get("market_cap_rank", 0),
            })

        print(f"    ✅ {len(resultats)} cryptos collectées")
        return resultats

    except requests.exceptions.RequestException as e:
        print(f"    ❌ Erreur crypto : {e}")
        return []


# ============================================================
# SOURCE 2 : ExchangeRate API — Taux de change (gratuit)
# ============================================================
def collecter_forex():
    """
    Collecte les taux de change EUR vers les principales devises.
    """
    print("  📡 Collecte des taux de change (ExchangeRate)...")

    url = "https://api.exchangerate-api.com/v4/latest/EUR"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        # On ne garde que les devises principales
        devises_cibles = ["USD", "GBP", "JPY", "CHF", "CAD", "AUD", "CNY", "MAD", "XAF"]

        taux = {}
        for devise in devises_cibles:
            if devise in data["rates"]:
                taux[devise] = data["rates"][devise]

        resultat = {
            "base": "EUR",
            "taux": taux,
            "date_source": data.get("date", ""),
        }

        print(f"    ✅ {len(taux)} taux de change collectés")
        return resultat

    except requests.exceptions.RequestException as e:
        print(f"    ❌ Erreur forex : {e}")
        return {}


# ============================================================
# SOURCE 3 : NewsData — Actualités financières (gratuit avec limite)
# ============================================================
def collecter_news():
    """
    Collecte les dernières actualités financières.
    On utilise une API gratuite avec un fallback si le quota est atteint.
    """
    print("  📡 Collecte des actualités financières...")

    # Option 1 : API gratuite sans clé (GNews)
    url = "https://gnews.io/api/v4/search"
    params = {
        "q": "finance OR crypto OR economy",
        "lang": "fr",
        "max": 5,
        "token": "demo",  # Token de démonstration
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()
            articles = []
            for article in data.get("articles", []):
                articles.append({
                    "titre": article.get("title", ""),
                    "description": article.get("description", ""),
                    "source": article.get("source", {}).get("name", "Inconnu"),
                    "url": article.get("url", ""),
                    "date_publication": article.get("publishedAt", ""),
                })
            print(f"    ✅ {len(articles)} articles collectés")
            return articles
        else:
            # Fallback : données simulées si l'API est limitée
            print("    ⚠️ API news limitée, utilisation de données de secours")
            return _news_fallback()

    except requests.exceptions.RequestException as e:
        print(f"    ⚠️ Erreur news : {e}, utilisation de données de secours")
        return _news_fallback()


def _news_fallback():
    """Données de secours si l'API news est indisponible."""
    return [
        {
            "titre": "Les marchés européens en hausse",
            "description": "Les principales bourses européennes affichent des gains.",
            "source": "Données de secours",
            "url": "",
            "date_publication": datetime.now(timezone.utc).isoformat(),
        },
        {
            "titre": "Bitcoin dépasse les 90 000€",
            "description": "La cryptomonnaie phare continue sa progression.",
            "source": "Données de secours",
            "url": "",
            "date_publication": datetime.now(timezone.utc).isoformat(),
        },
    ]


# ============================================================
# TEST RAPIDE
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("TEST DES COLLECTEURS")
    print("=" * 60)

    cryptos = collecter_crypto()
    if cryptos:
        print(f"\n  Top 3 crypto :")
        for c in cryptos[:3]:
            print(f"    {c['symbole']} : {c['prix_eur']:,.2f}€ ({c['variation_24h']:+.1f}%)")

    forex = collecter_forex()
    if forex:
        print(f"\n  Taux EUR → :")
        for devise, taux in forex.get("taux", {}).items():
            print(f"    EUR → {devise} : {taux}")

    news = collecter_news()
    if news:
        print(f"\n  Dernières actus :")
        for n in news[:3]:
            print(f"    📰 {n['titre'][:60]}...")