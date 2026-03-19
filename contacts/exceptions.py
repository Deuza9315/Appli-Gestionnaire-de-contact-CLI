"""
Exceptions personnalisées pour le gestionnaire de contacts.
"""


class InvalidEmailError(Exception):
    """Levée quand l'adresse email fournie est invalide."""
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"L'adresse email '{email}' est invalide.")


class InvalidPhoneError(Exception):
    """Levée quand le numéro de téléphone fourni est invalide."""
    def __init__(self, phone: str):
        self.phone = phone
        super().__init__(f"Le numéro de téléphone '{phone}' est invalide.")


class ContactNotFoundError(Exception):
    """Levée quand un contact est introuvable."""
    def __init__(self, identifier: str):
        self.identifier = identifier
        super().__init__(f"Aucun contact trouvé pour : '{identifier}'.")


class DuplicateContactError(Exception):
    """Levée quand on essaie d'ajouter un contact qui existe déjà."""
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"Un contact avec l'email '{email}' existe déjà.")
