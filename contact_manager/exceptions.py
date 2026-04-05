"""Exceptions personnalisées pour le gestionnaire de contacts."""


class ContactError(Exception):
    """Exception de base pour les erreurs liées aux contacts."""
    pass


class ContactNotFoundError(ContactError):
    """Levée quand un contact recherché n'existe pas."""

    def __init__(self, name):
        self.name = name
        super().__init__(f"Contact '{name}' introuvable.")


class InvalidEmailError(ContactError):
    """Levée quand une adresse email est invalide."""

    def __init__(self, email):
        self.email = email
        super().__init__(f"Adresse email invalide : '{email}'.")


class DuplicateContactError(ContactError):
    """Levée quand on tente d'ajouter un contact qui existe déjà."""

    def __init__(self, name):
        self.name = name
        super().__init__(f"Le contact '{name}' existe déjà.")
