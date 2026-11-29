"""Télécharger et contrôler la série officielle FRED, sans clé API."""

import csv
import hashlib
import io
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen


RACINE = Path(__file__).resolve().parents[1]
SERIE = "MRTSSM45112USN"
URL = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={SERIE}"
DESTINATION = RACINE / "data" / "raw" / f"{SERIE}.csv"


def telecharger():
    # Sous Windows, curl utilise la configuration réseau et TLS du système.
    curl = shutil.which("curl.exe") or shutil.which("curl")
    if curl:
        contenu = subprocess.run(
            [curl, "--fail", "--location", "--silent", "--show-error",
             "--max-time", "45", URL],
            capture_output=True, check=True,
        ).stdout
    else:
        requete = Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(requete, timeout=45) as reponse:
            contenu = reponse.read()
    lecteur = csv.DictReader(io.StringIO(contenu.decode("utf-8-sig")))
    if not lecteur.fieldnames or SERIE not in lecteur.fieldnames:
        raise ValueError("La réponse reçue n'est pas le CSV FRED attendu.")
    lignes = list(lecteur)
    if not lignes:
        raise ValueError("La source ne contient aucune observation.")
    colonne_date = lecteur.fieldnames[0]
    dates = []
    for ligne in lignes:
        date = datetime.strptime(ligne[colonne_date], "%Y-%m-%d")
        valeur = ligne[SERIE]
        if valeur in ("", ".") or float(valeur) < 0:
            raise ValueError(f"Valeur absente ou négative pour {date:%Y-%m-%d}.")
        dates.append(date)
    attendus = [(d.year * 12 + d.month) for d in dates]
    if attendus != list(range(attendus[0], attendus[-1] + 1)):
        raise ValueError("Mois manquants, doublons ou observations non triées.")

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(contenu)
    provenance = {
        "serie": SERIE,
        "titre": "Retail Sales: Hobby, Toy, and Game Stores",
        "producteur": "U.S. Census Bureau",
        "diffuseur": "FRED, Federal Reserve Bank of St. Louis",
        "page_source": f"https://fred.stlouisfed.org/series/{SERIE}",
        "url_csv": URL,
        "telecharge_le_utc": datetime.now(timezone.utc).isoformat(),
        "sha256": hashlib.sha256(contenu).hexdigest(),
        "frequence": "mensuelle",
        "unite": "millions de dollars courants des États-Unis",
        "correction_saisonniere": "aucune (Not Seasonally Adjusted)",
        "premier_mois": dates[0].strftime("%Y-%m-%d"),
        "dernier_mois": dates[-1].strftime("%Y-%m-%d"),
        "observations": len(lignes),
        "limites": [
            "Ventes des magasins de loisirs, jouets et jeux, pas seulement des jouets.",
            "Montants nominaux, non corrigés de l'inflation.",
            "Novembre et décembre entiers, pas de données quotidiennes.",
            "Série révisable : les données historiques reflètent la version téléchargée.",
        ],
    }
    (DESTINATION.parent / "source.json").write_text(
        json.dumps(provenance, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"{len(lignes)} mois téléchargés : {dates[0]:%Y-%m} à {dates[-1]:%Y-%m}.")
    print(DESTINATION)


if __name__ == "__main__":
    telecharger()
