"""
reporter.py - Génération de rapports visuels automatiques
Produit des graphiques à partir des données stockées dans MongoDB.
"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
from datetime import datetime, timezone
import os

from src.storage import get_dernieres_cryptos, get_derniers_forex, get_stats

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_PATH = os.path.join(PROJECT_ROOT, "reports")
os.makedirs(REPORTS_PATH, exist_ok=True)


def generer_rapport():
    """Génère un rapport complet avec graphiques."""
    print("\n" + "=" * 60)
    print("📊 GÉNÉRATION DU RAPPORT")
    print("=" * 60)

    # === GRAPHIQUE 1 : Top cryptos par prix ===
    print("\n[1/3] Top cryptomonnaies...")
    cryptos = get_dernieres_cryptos(limit=10)

    if cryptos:
        # Dédupliquer : garder la dernière entrée par crypto
        seen = {}
        for c in cryptos:
            symbole = c.get("symbole", "?")
            if symbole not in seen:
                seen[symbole] = c
        cryptos_uniques = list(seen.values())

        fig, axes = plt.subplots(1, 2, figsize=(16, 7))

        # Graphique prix
        noms = [c.get("symbole", "?") for c in cryptos_uniques]
        prix = [c.get("prix_eur", 0) for c in cryptos_uniques]
        colors = ["#2563EB" if p > 1000 else "#10B981" if p > 10 else "#F59E0B" for p in prix]

        axes[0].barh(noms[::-1], prix[::-1], color=colors[::-1], edgecolor="white")
        axes[0].set_title("Top cryptomonnaies par prix (EUR)", fontweight="bold")
        axes[0].set_xlabel("Prix (€)")

        # Graphique variation 24h
        variations = [c.get("variation_24h", 0) for c in cryptos_uniques]
        colors_var = ["#10B981" if v >= 0 else "#EF4444" for v in variations]

        axes[1].barh(noms[::-1], variations[::-1], color=colors_var[::-1], edgecolor="white")
        axes[1].set_title("Variation 24h (%)", fontweight="bold")
        axes[1].set_xlabel("Variation (%)")
        axes[1].axvline(x=0, color="black", linewidth=0.8)

        fig.suptitle(f"Rapport Crypto — {datetime.now().strftime('%d/%m/%Y %H:%M')}",
                     fontsize=16, fontweight="bold", y=1.02)
        plt.tight_layout()
        fig.savefig(os.path.join(REPORTS_PATH, "rapport_crypto.png"),
                    dpi=300, bbox_inches="tight", facecolor="white")
        plt.close()
        print("  ✅ rapport_crypto.png")

    # === GRAPHIQUE 2 : Taux de change ===
    print("[2/3] Taux de change...")
    forex_data = get_derniers_forex(limit=1)

    if forex_data:
        dernier_forex = forex_data[0]
        taux = dernier_forex.get("taux", {})

        if taux:
            fig, ax = plt.subplots(figsize=(12, 6))

            devises = list(taux.keys())
            valeurs = list(taux.values())

            colors = ["#2563EB"] * len(devises)
            bars = ax.bar(devises, valeurs, color=colors, edgecolor="white")

            for bar, val in zip(bars, valeurs):
                ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05,
                        f"{val:.2f}", ha="center", fontweight="bold", fontsize=10)

            ax.set_title(f"Taux de change EUR → Devises\n{datetime.now().strftime('%d/%m/%Y')}",
                         fontsize=14, fontweight="bold")
            ax.set_ylabel("Taux")
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            fig.savefig(os.path.join(REPORTS_PATH, "rapport_forex.png"),
                        dpi=300, bbox_inches="tight", facecolor="white")
            plt.close()
            print("  ✅ rapport_forex.png")

    # === GRAPHIQUE 3 : Résumé du pipeline ===
    print("[3/3] Résumé du pipeline...")
    stats = get_stats()

    fig, ax = plt.subplots(figsize=(10, 6))

    categories = ["Crypto", "Forex", "News", "Logs"]
    valeurs = [
        stats["crypto_records"],
        stats["forex_records"],
        stats["news_records"],
        stats["logs_records"],
    ]
    colors = ["#2563EB", "#10B981", "#F59E0B", "#8B5CF6"]

    bars = ax.bar(categories, valeurs, color=colors, edgecolor="white", width=0.5)
    for bar, val in zip(bars, valeurs):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                str(val), ha="center", fontweight="bold", fontsize=14)

    ax.set_title("État de la base MongoDB\nNombre d'enregistrements par collection",
                 fontsize=14, fontweight="bold")
    ax.set_ylabel("Nombre d'enregistrements")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.savefig(os.path.join(REPORTS_PATH, "rapport_pipeline.png"),
                dpi=300, bbox_inches="tight", facecolor="white")
    plt.close()
    print("  ✅ rapport_pipeline.png")

    print(f"\n✅ Rapport complet généré dans : {REPORTS_PATH}")


if __name__ == "__main__":
    generer_rapport()