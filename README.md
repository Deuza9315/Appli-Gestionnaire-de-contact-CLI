# 📒 Contacts Manager

Un gestionnaire de contacts en ligne de commande (CLI) développé en Python.  
Permet d'ajouter, lister, rechercher et supprimer des contacts, avec validation des données et sauvegarde dans un fichier CSV.

---

## 📁 Structure du projet

```
contacts_manager/
│
├── main.py                    # Point d'entrée CLI
│
├── contacts/
│   ├── __init__.py
│   ├── manager.py             # Logique CRUD des contacts
│   ├── validator.py           # Validation email, téléphone, nom
│   ├── storage.py             # Lecture / écriture CSV
│   └── exceptions.py          # Exceptions personnalisées
│
├── data/
│   └── contacts.csv           # Fichier de stockage (créé automatiquement)
│
├── tests/
│   ├── test_manager.py
│   ├── test_validator.py
│   └── test_storage.py
│
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

```bash
# Cloner / télécharger le projet
cd contacts_manager

# Installer les dépendances (pytest uniquement)
pip install -r requirements.txt
```

---

## 🚀 Utilisation

### Ajouter un contact

```bash
python main.py add --nom Dupont --prenom Jean --email jean.dupont@gmail.com
python main.py add --nom Martin --prenom Alice --email alice@example.com --telephone 0612345678
```

### Lister tous les contacts

```bash
python main.py list
```

### Rechercher un contact

```bash
python main.py search --query jean
python main.py search -q dupont
```

### Supprimer un contact

```bash
python main.py delete --email jean.dupont@gmail.com
```

### Mode verbose (logs détaillés)

```bash
python main.py --verbose list
python main.py -v add --nom Test --prenom Dev --email dev@test.com
```

---

## 🧪 Lancer les tests

```bash
pytest tests/
```

Ou avec plus de détails :

```bash
pytest tests/ -v
```

---

## 🛡️ Exceptions personnalisées

| Exception | Déclenchée quand |
|---|---|
| `InvalidEmailError` | L'email fourni a un format invalide |
| `InvalidPhoneError` | Le téléphone fourni a un format invalide |
| `ContactNotFoundError` | Le contact recherché/supprimé est introuvable |
| `DuplicateContactError` | Un contact avec le même email existe déjà |

---

## 📋 Dépendances

- Python 3.8+
- `pytest` (pour les tests uniquement)

---

## 🛠️ Aide

Pour voir toutes les options disponibles :

```bash
python main.py --help
```

Ou pour une commande spécifique :

```bash
python main.py add --help
```
