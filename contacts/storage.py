"""
Module de stockage : lecture et écriture des contacts dans un fichier CSV.
"""

import csv
import logging
import os
from typing import List, Dict

logger = logging.getLogger(__name__)

FIELDNAMES = ["nom", "prenom", "email", "telephone"]


def load_contacts(filepath: str) -> List[Dict[str, str]]:
    """
    Charge les contacts depuis un fichier CSV.
    Retourne une liste de dictionnaires.
    Retourne une liste vide si le fichier n'existe pas encore.
    """
    if not os.path.exists(filepath):
        logger.info("Fichier CSV introuvable, démarrage avec une liste vide : %s", filepath)
        return []

    contacts = []
    try:
        with open(filepath, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                contacts.append(dict(row))
        logger.info("%d contact(s) chargé(s) depuis %s", len(contacts), filepath)
    except Exception as e:
        logger.error("Erreur lors de la lecture du fichier CSV : %s", e)
        raise

    return contacts


def save_contacts(filepath: str, contacts: List[Dict[str, str]]) -> None:
    """
    Sauvegarde la liste de contacts dans un fichier CSV.
    Crée le dossier parent si nécessaire.
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    try:
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(contacts)
        logger.info("%d contact(s) sauvegardé(s) dans %s", len(contacts), filepath)
    except Exception as e:
        logger.error("Erreur lors de l'écriture du fichier CSV : %s", e)
        raise
