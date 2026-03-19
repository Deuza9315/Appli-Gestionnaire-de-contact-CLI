"""
Tests unitaires pour le module validator.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from contacts.validator import validate_email, validate_phone, validate_name
from contacts.exceptions import InvalidEmailError, InvalidPhoneError


class TestValidateEmail(unittest.TestCase):

    def test_email_valide(self):
        self.assertEqual(validate_email("jean.dupont@gmail.com"), "jean.dupont@gmail.com")

    def test_email_en_majuscules_normalise(self):
        self.assertEqual(validate_email("Jean.DUPONT@Gmail.COM"), "jean.dupont@gmail.com")

    def test_email_sans_arobase_leve_exception(self):
        with self.assertRaises(InvalidEmailError):
            validate_email("pasunemail.com")

    def test_email_sans_domaine_leve_exception(self):
        with self.assertRaises(InvalidEmailError):
            validate_email("test@")

    def test_email_vide_leve_exception(self):
        with self.assertRaises(InvalidEmailError):
            validate_email("")


class TestValidatePhone(unittest.TestCase):

    def test_telephone_valide_10_chiffres(self):
        self.assertEqual(validate_phone("0612345678"), "0612345678")

    def test_telephone_vide_accepte(self):
        self.assertEqual(validate_phone(""), "")

    def test_telephone_invalide_leve_exception(self):
        with self.assertRaises(InvalidPhoneError):
            validate_phone("abc123")

    def test_telephone_trop_court_leve_exception(self):
        with self.assertRaises(InvalidPhoneError):
            validate_phone("123")


class TestValidateName(unittest.TestCase):

    def test_nom_valide(self):
        self.assertEqual(validate_name("  Dupont  "), "Dupont")

    def test_nom_vide_leve_exception(self):
        with self.assertRaises(ValueError):
            validate_name("")

    def test_nom_espaces_seulement_leve_exception(self):
        with self.assertRaises(ValueError):
            validate_name("   ")


if __name__ == "__main__":
    unittest.main()
