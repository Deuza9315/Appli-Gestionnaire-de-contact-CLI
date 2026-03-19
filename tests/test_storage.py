"""
Tests unitaires pour le module storage.
"""

import unittest
import sys
import os
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from contacts.storage import load_contacts, save_contacts


class TestStorage(unittest.TestCase):

    def test_load_fichier_inexistant_retourne_liste_vide(self):
        result = load_contacts("/tmp/fichier_qui_nexiste_pas_vraiment_xyz.csv")
        self.assertEqual(result, [])

    def test_save_puis_load(self):
        contacts = [
            {"nom": "Dupont", "prenom": "Jean", "email": "jean@example.com", "telephone": "0600000000"},
            {"nom": "Martin", "prenom": "Alice", "email": "alice@example.com", "telephone": ""},
        ]
        with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
            filepath = f.name
        try:
            save_contacts(filepath, contacts)
            loaded = load_contacts(filepath)
            self.assertEqual(len(loaded), 2)
            self.assertEqual(loaded[0]["email"], "jean@example.com")
            self.assertEqual(loaded[1]["prenom"], "Alice")
        finally:
            os.unlink(filepath)

    def test_save_liste_vide(self):
        with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
            filepath = f.name
        try:
            save_contacts(filepath, [])
            loaded = load_contacts(filepath)
            self.assertEqual(loaded, [])
        finally:
            os.unlink(filepath)

    def test_save_cree_dossier_si_absent(self):
        tmp_dir = tempfile.mkdtemp()
        filepath = os.path.join(tmp_dir, "sous_dossier", "contacts.csv")
        try:
            save_contacts(filepath, [{"nom": "Test", "prenom": "T", "email": "t@t.com", "telephone": ""}])
            self.assertTrue(os.path.exists(filepath))
        finally:
            import shutil
            shutil.rmtree(tmp_dir)

    def test_donnees_integres_apres_sauvegarde(self):
        contacts = [
            {"nom": "Durand", "prenom": "Paul", "email": "paul@example.com", "telephone": "0699999999"},
        ]
        with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
            filepath = f.name
        try:
            save_contacts(filepath, contacts)
            loaded = load_contacts(filepath)
            self.assertEqual(loaded[0]["nom"], "Durand")
            self.assertEqual(loaded[0]["telephone"], "0699999999")
        finally:
            os.unlink(filepath)


if __name__ == "__main__":
    unittest.main()
