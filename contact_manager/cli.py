"""Interface en ligne de commande avec argparse."""

import argparse
import logging
import sys

from . import models
from .exceptions import ContactError

logger = logging.getLogger(__name__)


def setup_logging(verbose=False):
    """Configure le logging avec formattage date + niveau."""
    level = logging.DEBUG if verbose else logging.WARNING
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def build_parser():
    """Construit le parser argparse avec sous-commandes."""
    parser = argparse.ArgumentParser(
        prog="contact-manager",
        description="Gestionnaire de contacts en ligne de commande.",
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true", help="Active le mode verbose (logs détaillés)"
    )

    sub = parser.add_subparsers(dest="command", help="Commandes disponibles")

    # add
    p_add = sub.add_parser("add", help="Ajouter un contact")
    p_add.add_argument("name", help="Nom du contact")
    p_add.add_argument("phone", help="Numéro de téléphone")
    p_add.add_argument("email", help="Adresse email")

    # remove
    p_rm = sub.add_parser("remove", help="Supprimer un contact")
    p_rm.add_argument("name", help="Nom du contact à supprimer")

    # list
    sub.add_parser("list", help="Lister tous les contacts")

    # search
    p_search = sub.add_parser("search", help="Rechercher un contact")
    p_search.add_argument("query", help="Terme de recherche")

    # export
    p_export = sub.add_parser("export", help="Exporter les contacts en CSV")
    p_export.add_argument(
        "--output", "-o", default="contacts_export.csv", help="Fichier de sortie (défaut: contacts_export.csv)"
    )

    return parser


def _print_contacts(contacts):
    """Affiche une liste de contacts de manière formatée."""
    if not contacts:
        print("Aucun contact trouvé.")
        return
    for c in contacts:
        print(f"  {c['name']} | {c['phone']} | {c['email']}")


def run(argv=None):
    """Point d'entrée principal de la CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)
    setup_logging(args.verbose)

    if not args.command:
        parser.print_help()
        return 0

    try:
        if args.command == "add":
            contact = models.add_contact(args.name, args.phone, args.email)
            print(f"Contact ajouté : {contact['name']}")

        elif args.command == "remove":
            removed = models.remove_contact(args.name)
            print(f"Contact supprimé : {removed['name']}")

        elif args.command == "list":
            contacts = models.list_contacts()
            print(f"{len(contacts)} contact(s) :")
            _print_contacts(contacts)

        elif args.command == "search":
            results = models.search_contacts(args.query)
            print(f"{len(results)} résultat(s) :")
            _print_contacts(results)

        elif args.command == "export":
            count = models.export_contacts_csv(args.output)
            print(f"{count} contact(s) exporté(s) vers {args.output}")

    except ContactError as e:
        print(f"Erreur : {e}", file=sys.stderr)
        logger.error("%s", e)
        return 1

    return 0
