"""
Module principal : gestion des contacts (ajout, suppression, recherche, liste).
"""

import logging
from typing import List, Dict, Optional

from contacts.storage import load_contacts, save_contacts
from contacts.validator import validate_email, validate_phone, validate_name
from contacts.exceptions import ContactNotFoundError, DuplicateContactError

logger = logging.getLogger(__name__)


class ContactManager:
    """Gère les opérations CRUD sur les contacts."""

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.contacts: List[Dict[str, str]] = load_contacts(filepath)

    def _save(self):
        """Sauvegarde les contacts dans le fichier CSV."""
        save_contacts(self.filepath, self.contacts)

    def add_contact(self, nom: str, prenom: str, email: str, telephone: str = "") -> Dict[str, str]:
        """
        Ajoute un nouveau contact.
        Lève DuplicateContactError si l'email existe déjà.
        Lève InvalidEmailError ou InvalidPhoneError si les données sont invalides.
        """
        nom = validate_name(nom)
        prenom = validate_name(prenom)
        email = validate_email(email)
        telephone = validate_phone(telephone)

        # Vérification doublon
        if any(c["email"] == email for c in self.contacts):
            logger.warning("Tentative d'ajout d'un contact doublon : %s", email)
            raise DuplicateContactError(email)

        contact = {"nom": nom, "prenom": prenom, "email": email, "telephone": telephone}
        self.contacts.append(contact)
        self._save()
        logger.info("Contact ajouté : %s %s (%s)", prenom, nom, email)
        return contact

    def delete_contact(self, email: str) -> Dict[str, str]:
        """
        Supprime un contact par son email.
        Lève ContactNotFoundError si l'email n'existe pas.
        """
        email = email.strip().lower()
        for contact in self.contacts:
            if contact["email"] == email:
                self.contacts.remove(contact)
                self._save()
                logger.info("Contact supprimé : %s", email)
                return contact

        logger.warning("Contact introuvable pour suppression : %s", email)
        raise ContactNotFoundError(email)

    def search_contacts(self, query: str) -> List[Dict[str, str]]:
        """
        Recherche des contacts par nom, prénom ou email.
        Retourne une liste de correspondances (insensible à la casse).
        """
        query = query.strip().lower()
        results = [
            c for c in self.contacts
            if query in c["nom"].lower()
            or query in c["prenom"].lower()
            or query in c["email"].lower()
        ]
        logger.info("Recherche '%s' : %d résultat(s)", query, len(results))
        return results

    def list_contacts(self) -> List[Dict[str, str]]:
        """Retourne tous les contacts."""
        logger.info("Liste de tous les contacts (%d)", len(self.contacts))
        return self.contacts

    def get_contact_by_email(self, email: str) -> Optional[Dict[str, str]]:
        """
        Retourne un contact par son email exact.
        Lève ContactNotFoundError si introuvable.
        """
        email = email.strip().lower()
        for contact in self.contacts:
            if contact["email"] == email:
                return contact
        raise ContactNotFoundError(email)
