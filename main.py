"""
Point d'entrée de l'application CLI — Gestionnaire de Contacts.

Utilisation :
    python main.py add --nom Dupont --prenom Jean --email jean@example.com
    python main.py list
    python main.py search --query jean
    python main.py delete --email jean@example.com
"""

import argparse
import logging
import sys
import os

# Ajout du dossier racine au path pour les imports
sys.path.insert(0, os.path.dirname(__file__))

from contacts.manager import ContactManager
from contacts.exceptions import (
    InvalidEmailError,
    InvalidPhoneError,
    ContactNotFoundError,
    DuplicateContactError,
)

# ──────────────────────────────────────────────
# Constantes
# ──────────────────────────────────────────────
DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "contacts.csv")


# ──────────────────────────────────────────────
# Configuration du logging
# ──────────────────────────────────────────────
def setup_logging(verbose: bool) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    formatter = logging.Formatter(
        fmt="[%(asctime)s] %(levelname)-8s %(name)s — %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)
    logging.basicConfig(level=level, handlers=[handler])


# ──────────────────────────────────────────────
# Affichage d'un contact
# ──────────────────────────────────────────────
def display_contact(contact: dict) -> None:
    tel = contact["telephone"] if contact["telephone"] else "—"
    print(f"  👤  {contact['prenom']} {contact['nom']}")
    print(f"      📧  {contact['email']}")
    print(f"      📞  {tel}")
    print()


# ──────────────────────────────────────────────
# Handlers des sous-commandes
# ──────────────────────────────────────────────
def handle_add(args, manager: ContactManager) -> None:
    try:
        contact = manager.add_contact(
            nom=args.nom,
            prenom=args.prenom,
            email=args.email,
            telephone=args.telephone or "",
        )
        print(f"✅  Contact ajouté : {contact['prenom']} {contact['nom']} ({contact['email']})")
    except InvalidEmailError as e:
        logging.error(str(e))
        print(f"❌  {e}")
        sys.exit(1)
    except InvalidPhoneError as e:
        logging.error(str(e))
        print(f"❌  {e}")
        sys.exit(1)
    except DuplicateContactError as e:
        logging.warning(str(e))
        print(f"⚠️   {e}")
        sys.exit(1)
    except ValueError as e:
        logging.error(str(e))
        print(f"❌  {e}")
        sys.exit(1)


def handle_list(args, manager: ContactManager) -> None:
    contacts = manager.list_contacts()
    if not contacts:
        print("📭  Aucun contact enregistré.")
        return
    print(f"📋  {len(contacts)} contact(s) :\n")
    for c in contacts:
        display_contact(c)


def handle_search(args, manager: ContactManager) -> None:
    results = manager.search_contacts(args.query)
    if not results:
        print(f"🔍  Aucun résultat pour '{args.query}'.")
        return
    print(f"🔍  {len(results)} résultat(s) pour '{args.query}' :\n")
    for c in results:
        display_contact(c)


def handle_delete(args, manager: ContactManager) -> None:
    try:
        contact = manager.delete_contact(args.email)
        print(f"🗑️   Contact supprimé : {contact['prenom']} {contact['nom']} ({contact['email']})")
    except ContactNotFoundError as e:
        logging.warning(str(e))
        print(f"⚠️   {e}")
        sys.exit(1)


# ──────────────────────────────────────────────
# Construction du parser argparse
# ──────────────────────────────────────────────
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="contacts",
        description="📒  Gestionnaire de contacts en ligne de commande.",
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Activer le mode verbose (logs détaillés)",
    )

    subparsers = parser.add_subparsers(dest="command", help="Commandes disponibles")
    subparsers.required = True

    # ── add ──
    p_add = subparsers.add_parser("add", help="Ajouter un nouveau contact")
    p_add.add_argument("--nom",       required=True,  help="Nom de famille")
    p_add.add_argument("--prenom",    required=True,  help="Prénom")
    p_add.add_argument("--email",     required=True,  help="Adresse email")
    p_add.add_argument("--telephone", required=False, help="Numéro de téléphone (optionnel)")

    # ── list ──
    subparsers.add_parser("list", help="Lister tous les contacts")

    # ── search ──
    p_search = subparsers.add_parser("search", help="Rechercher un contact")
    p_search.add_argument("--query", "-q", required=True, help="Texte à rechercher (nom, prénom, email)")

    # ── delete ──
    p_delete = subparsers.add_parser("delete", help="Supprimer un contact par email")
    p_delete.add_argument("--email", required=True, help="Email du contact à supprimer")

    return parser


# ──────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────
def main():
    parser = build_parser()
    args = parser.parse_args()

    setup_logging(args.verbose)

    manager = ContactManager(DATA_FILE)

    dispatch = {
        "add":    handle_add,
        "list":   handle_list,
        "search": handle_search,
        "delete": handle_delete,
    }

    dispatch[args.command](args, manager)


if __name__ == "__main__":
    main()
