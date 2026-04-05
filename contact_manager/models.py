"""Modèle de données et gestion du stockage des contacts."""

import csv
import json
import logging
import os
import re

from .exceptions import (
    ContactNotFoundError,
    DuplicateContactError,
    InvalidEmailError,
)

logger = logging.getLogger(__name__)

EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "contacts.json")


def _resolve_path():
    return os.path.abspath(DATA_FILE)


def validate_email(email):
    """Valide le format d'une adresse email."""
    if not EMAIL_REGEX.match(email):
        raise InvalidEmailError(email)


def load_contacts():
    """Charge les contacts depuis le fichier JSON."""
    path = _resolve_path()
    if not os.path.exists(path):
        logger.info("Aucun fichier de contacts trouvé, liste vide.")
        return []
    with open(path, "r", encoding="utf-8") as f:
        contacts = json.load(f)
    logger.info("%d contact(s) chargé(s).", len(contacts))
    return contacts


def save_contacts(contacts):
    """Sauvegarde les contacts dans le fichier JSON."""
    path = _resolve_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)
    logger.info("%d contact(s) sauvegardé(s).", len(contacts))


def add_contact(name, phone, email):
    """Ajoute un nouveau contact."""
    validate_email(email)
    contacts = load_contacts()
    for c in contacts:
        if c["name"].lower() == name.lower():
            raise DuplicateContactError(name)
    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    save_contacts(contacts)
    logger.info("Contact '%s' ajouté.", name)
    return contact


def remove_contact(name):
    """Supprime un contact par nom."""
    contacts = load_contacts()
    for i, c in enumerate(contacts):
        if c["name"].lower() == name.lower():
            removed = contacts.pop(i)
            save_contacts(contacts)
            logger.info("Contact '%s' supprimé.", name)
            return removed
    raise ContactNotFoundError(name)


def search_contacts(query):
    """Recherche des contacts par nom, téléphone ou email."""
    contacts = load_contacts()
    query_lower = query.lower()
    results = [
        c for c in contacts
        if query_lower in c["name"].lower()
        or query_lower in c["phone"]
        or query_lower in c["email"].lower()
    ]
    logger.info("%d résultat(s) pour '%s'.", len(results), query)
    return results


def list_contacts():
    """Retourne tous les contacts."""
    return load_contacts()


def export_contacts_csv(output_path):
    """Exporte les contacts au format CSV."""
    contacts = load_contacts()
    header_map = {"name": "Nom", "phone": "Téléphone", "email": "Email"}
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header_map.values())
        for c in contacts:
            writer.writerow([c["name"], c["phone"], c["email"]])
    logger.info("Contacts exportés vers '%s'.", output_path)
    return len(contacts)
