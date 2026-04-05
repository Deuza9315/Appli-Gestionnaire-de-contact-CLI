# Gestionnaire de Contacts

Application CLI en Python pour gérer une liste de contacts (ajout, suppression, recherche, export).

## Structure

```
Contact/
├── main.py
├── contact_manager/
│   ├── cli.py          # Interface CLI (argparse)
│   ├── models.py       # Logique métier et stockage JSON
│   └── exceptions.py   # Exceptions personnalisées
├── tests/
│   └── test_contacts.py
└── README.md
```

## Utilisation

```bash
python3 main.py add "Prenom Non" "Numero" "email"
python3 main.py list
python3 main.py search "Prenom Nom"
python3 main.py remove "Prenom Nom"
python3 main.py export --output contacts.csv
python3 main.py -v list   # mode verbose
```

## Tests

```bash
python3 -m unittest discover tests/ -v
```
