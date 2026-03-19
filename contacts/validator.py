"""
Module de validation des données d'un contact.
"""

import re
import logging

from contacts.exceptions import InvalidEmailError, InvalidPhoneError

logger = logging.getLogger(__name__)

# Regex email standard
EMAIL_REGEX = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$")

# Accepte formats : 0612345678 / +33612345678 / 06 12 34 56 78
PHONE_REGEX = re.compile(r"^(\+?\d[\d\s\-]{7,14}\d)$")


def validate_email(email: str) -> str:
    """
    Valide et retourne l'email nettoyé.
    Lève InvalidEmailError si le format est incorrect.
    """
    email = email.strip().lower()
    if not EMAIL_REGEX.match(email):
        logger.error("Email invalide détecté : %s", email)
        raise InvalidEmailError(email)
    logger.debug("Email valide : %s", email)
    return email


def validate_phone(phone: str) -> str:
    """
    Valide et retourne le téléphone nettoyé.
    Lève InvalidPhoneError si le format est incorrect.
    Le téléphone est optionnel : si vide, on retourne une chaîne vide.
    """
    phone = phone.strip()
    if phone == "":
        return ""
    if not PHONE_REGEX.match(phone):
        logger.error("Téléphone invalide détecté : %s", phone)
        raise InvalidPhoneError(phone)
    logger.debug("Téléphone valide : %s", phone)
    return phone


def validate_name(name: str) -> str:
    """
    Valide que le nom n'est pas vide.
    Lève ValueError si le nom est vide.
    """
    name = name.strip()
    if not name:
        raise ValueError("Le nom du contact ne peut pas être vide.")
    return name
