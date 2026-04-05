#!/usr/bin/env python3
"""Point d'entrée du gestionnaire de contacts."""

import sys

from contact_manager.cli import run


if __name__ == "__main__":
    sys.exit(run())
