"""Tests unitaires pour le gestionnaire de contacts."""

import json
import os
import tempfile
import unittest

from contact_manager import models
from contact_manager.exceptions import (
    ContactNotFoundError,
    DuplicateContactError,
    InvalidEmailError,
)


class TestContactManager(unittest.TestCase):

    def setUp(self):
        """Crée un fichier temporaire pour chaque test."""
        self.tmp = tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False
        )
        self.tmp.write("[]")
        self.tmp.close()
        self._orig = models.DATA_FILE
        models.DATA_FILE = self.tmp.name

    def tearDown(self):
        models.DATA_FILE = self._orig
        os.unlink(self.tmp.name)

    # --- Tests principaux ---

    def test_add_and_list(self):
        """Test ajout et listage de contacts."""
        models.add_contact("Rayane", "0655554444", "rayane@yahoo.com")
        models.add_contact("Sayf", "0788998899", "Sayf@gmail.com")
        contacts = models.list_contacts()
        self.assertEqual(len(contacts), 2)
        self.assertEqual(contacts[0]["name"], "Rayane")

    def test_remove_contact(self):
        """Test suppression d'un contact existant."""
        models.add_contact("Rayane", "0655554444", "rayane@yahoo.com")
        removed = models.remove_contact("Rayane")
        self.assertEqual(removed["name"], "Rayane")
        self.assertEqual(len(models.list_contacts()), 0)

    def test_search_contacts(self):
        """Test recherche par nom, téléphone et email."""
        models.add_contact("Rayane", "0655554444", "rayane@yahoo.com")
        models.add_contact("Sayf", "0788998899", "sayf@gmail.com")
        self.assertEqual(len(models.search_contacts("Rayane")), 1)
        self.assertEqual(len(models.search_contacts("07")), 1)
        self.assertEqual(len(models.search_contacts("yahoo")), 1)

    # --- Tests d'erreur ---

    def test_invalid_email(self):
        """Test rejet d'un email invalide."""
        with self.assertRaises(InvalidEmailError):
            models.add_contact("Test", "0600000000", "pas-un-email")

    def test_duplicate_contact(self):
        """Test rejet d'un contact en doublon."""
        models.add_contact("Rayane", "0655554444", "ayane@yahoo.com")
        with self.assertRaises(DuplicateContactError):
            models.add_contact("Rayane", "0699999999", "rayane2@yahoo.com")

    def test_remove_nonexistent(self):
        """Test suppression d'un contact inexistant."""
        with self.assertRaises(ContactNotFoundError):
            models.remove_contact("Fantôme")

    def test_export_csv(self):
        """Test export CSV."""
        models.add_contact("Rayane", "0655554444", "rayane@yahoo.com")
        csv_path = self.tmp.name + ".csv"
        try:
            count = models.export_contacts_csv(csv_path)
            self.assertEqual(count, 1)
            with open(csv_path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("Rayane", content)
        finally:
            if os.path.exists(csv_path):
                os.unlink(csv_path)


if __name__ == "__main__":
    unittest.main()
