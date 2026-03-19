"""
Tests unitaires pour le module manager.
"""

import unittest
import sys
import os
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from contacts.manager import ContactManager
from contacts.exceptions import (
    ContactNotFoundError,
    DuplicateContactError,
    InvalidEmailError,
)


def make_manager():
    """Crée un ContactManager avec un fichier CSV temporaire."""
    f = tempfile.NamedTemporaryFile(suffix=".csv", delete=False)
    f.close()
    return ContactManager(f.name), f.name


class TestAddContact(unittest.TestCase):

    def setUp(self):
        self.manager, self.tmp = make_manager()

    def tearDown(self):
        os.unlink(self.tmp)

    def test_ajout_contact_valide(self):
        contact = self.manager.add_contact("Dupont", "Jean", "jean@example.com", "0612345678")
        self.assertEqual(contact["email"], "jean@example.com")
        self.assertEqual(contact["nom"], "Dupont")

    def test_ajout_doublon_leve_exception(self):
        self.manager.add_contact("Dupont", "Jean", "jean@example.com")
        with self.assertRaises(DuplicateContactError):
            self.manager.add_contact("Dupont", "Jean", "jean@example.com")

    def test_ajout_email_invalide_leve_exception(self):
        with self.assertRaises(InvalidEmailError):
            self.manager.add_contact("Dupont", "Jean", "pasunemail")

    def test_ajout_sans_telephone(self):
        contact = self.manager.add_contact("Martin", "Alice", "alice@example.com")
        self.assertEqual(contact["telephone"], "")


class TestDeleteContact(unittest.TestCase):

    def setUp(self):
        self.manager, self.tmp = make_manager()

    def tearDown(self):
        os.unlink(self.tmp)

    def test_suppression_contact_existant(self):
        self.manager.add_contact("Dupont", "Jean", "jean@example.com")
        deleted = self.manager.delete_contact("jean@example.com")
        self.assertEqual(deleted["email"], "jean@example.com")
        self.assertEqual(len(self.manager.contacts), 0)

    def test_suppression_contact_inexistant_leve_exception(self):
        with self.assertRaises(ContactNotFoundError):
            self.manager.delete_contact("inexistant@example.com")


class TestSearchContact(unittest.TestCase):

    def setUp(self):
        self.manager, self.tmp = make_manager()
        self.manager.add_contact("Dupont", "Jean", "jean@example.com")

    def tearDown(self):
        os.unlink(self.tmp)

    def test_recherche_par_nom(self):
        results = self.manager.search_contacts("dupont")
        self.assertEqual(len(results), 1)

    def test_recherche_par_email(self):
        results = self.manager.search_contacts("jean@")
        self.assertEqual(len(results), 1)

    def test_recherche_sans_resultat(self):
        results = self.manager.search_contacts("zzz_introuvable")
        self.assertEqual(results, [])

    def test_recherche_insensible_casse(self):
        results = self.manager.search_contacts("DUPONT")
        self.assertEqual(len(results), 1)


class TestListContacts(unittest.TestCase):

    def setUp(self):
        self.manager, self.tmp = make_manager()

    def tearDown(self):
        os.unlink(self.tmp)

    def test_liste_vide(self):
        self.assertEqual(self.manager.list_contacts(), [])

    def test_liste_avec_contacts(self):
        self.manager.add_contact("Dupont", "Jean", "jean@example.com")
        self.manager.add_contact("Martin", "Alice", "alice@example.com")
        self.assertEqual(len(self.manager.list_contacts()), 2)


if __name__ == "__main__":
    unittest.main()
