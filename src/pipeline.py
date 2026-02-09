"""
pipeline.py - Pipeline principal de collecte de données
Orchestre les collecteurs et le stockage.
C'est le chef d'orchestre : il appelle chaque musicien dans le bon ordre.
"""

from datetime import datetime, timezone
from src.collector import collecter_crypto, collecter_forex, collecter_news
from src.storage import (
    sauvegarder_crypto, sauvegarder_forex, sauvegarder_news,
    log_pipeline, get_stats
)


def executer_pipeline():
    """
    Exécute le pipeline complet de collecte.

    Chaque étape est dans un try/except séparé.
    Pourquoi ? Si la collecte crypto échoue, on veut quand même
    collecter le forex et les news. Un échec partiel vaut mieux
    qu'un échec total.
    """
    print("\n" + "=" * 60)
    print(f"🚀 PIPELINE DE COLLECTE — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    resultats = {
        "crypto": {"statut": "⏳", "count": 0},
        "forex": {"statut": "⏳", "count": 0},
        "news": {"statut": "⏳", "count": 0},
    }

    # === ÉTAPE 1 : Cryptomonnaies ===
    print("\n📦 Étape 1/3 : Cryptomonnaies")
    try:
        cryptos = collecter_crypto()
        for crypto in cryptos:
            sauvegarder_crypto(crypto)
        resultats["crypto"] = {"statut": "✅", "count": len(cryptos)}
        log_pipeline("crypto", "success", f"{len(cryptos)} cryptos collectées")
    except Exception as e:
        resultats["crypto"] = {"statut": "❌", "count": 0}
        log_pipeline("crypto", "error", str(e))
        print(f"    ❌ Erreur : {e}")

    # === ÉTAPE 2 : Taux de change ===
    print("\n📦 Étape 2/3 : Taux de change")
    try:
        forex = collecter_forex()
        if forex:
            sauvegarder_forex(forex)
            nb_taux = len(forex.get("taux", {}))
            resultats["forex"] = {"statut": "✅", "count": nb_taux}
            log_pipeline("forex", "success", f"{nb_taux} taux collectés")
    except Exception as e:
        resultats["forex"] = {"statut": "❌", "count": 0}
        log_pipeline("forex", "error", str(e))
        print(f"    ❌ Erreur : {e}")

    # === ÉTAPE 3 : Actualités ===
    print("\n📦 Étape 3/3 : Actualités financières")
    try:
        news = collecter_news()
        nb_saved = sauvegarder_news(news)
        resultats["news"] = {"statut": "✅", "count": nb_saved}
        log_pipeline("news", "success", f"{nb_saved} articles collectés")
    except Exception as e:
        resultats["news"] = {"statut": "❌", "count": 0}
        log_pipeline("news", "error", str(e))
        print(f"    ❌ Erreur : {e}")

    # === RÉSUMÉ ===
    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ DU PIPELINE")
    print("=" * 60)
    for source, info in resultats.items():
        print(f"  {info['statut']} {source.upper()} : {info['count']} enregistrements")

    # Stats globales de la base
    stats = get_stats()
    print(f"\n📈 État de la base MongoDB :")
    print(f"  • Crypto : {stats['crypto_records']} enregistrements totaux")
    print(f"  • Forex  : {stats['forex_records']} enregistrements totaux")
    print(f"  • News   : {stats['news_records']} enregistrements totaux")
    print(f"  • Logs   : {stats['logs_records']} entrées de log")

    log_pipeline("pipeline", "completed", str(resultats))
    print(f"\n✅ Pipeline terminé à {datetime.now().strftime('%H:%M:%S')}")

    return resultats


if __name__ == "__main__":
    executer_pipeline()