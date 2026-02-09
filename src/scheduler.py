"""
scheduler.py - Automatisation du pipeline
Exécute le pipeline à intervalles réguliers.
En production, on utiliserait cron (Linux) ou Task Scheduler (Windows).
"""

import schedule
import time
from datetime import datetime
from src.pipeline import executer_pipeline
from src.reporter import generer_rapport


def job_complet():
    """Exécute le pipeline + génère le rapport."""
    print(f"\n{'🔄' * 30}")
    print(f"⏰ Exécution programmée — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'🔄' * 30}")

    executer_pipeline()
    generer_rapport()


if __name__ == "__main__":
    print("=" * 60)
    print("📅 SCHEDULER — Pipeline automatisé")
    print("=" * 60)
    print("Le pipeline va s'exécuter :")
    print("  • Immédiatement (premier lancement)")
    print("  • Puis toutes les 30 minutes")
    print("  • Ctrl+C pour arrêter")
    print("=" * 60)

    # Exécution immédiate
    job_complet()

    # Planification : toutes les 30 minutes
    schedule.every(30).minutes.do(job_complet)

    # Boucle infinie — le script tourne en permanence
    while True:
        schedule.run_pending()
        time.sleep(60)  # Vérifie chaque minute s'il y a un job à lancer