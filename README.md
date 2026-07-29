# Gestion de Budget Personnel

Application web full-stack de gestion de budget personnel : l'utilisateur définit des budgets mensuels, enregistre ses dépenses catégorisées et suit sa situation financière via un tableau de bord avec calculs automatiques et alertes de dépassement.

**Stack :** Django REST Framework (API) · React + Vite (SPA) · JWT (SimpleJWT) pour l'authentification.

## Fonctionnalités

- 🔐 **Authentification** — inscription (email + mot de passe), connexion et déconnexion sécurisées par jetons JWT
- 💰 **Budgets mensuels** — créer, consulter, ajuster et supprimer un budget (montant / mois / année)
- 💸 **Dépenses** — ajouter, filtrer, modifier et supprimer des dépenses (montant, date, catégorie, description)
- 📊 **Tableau de bord** — vue d'ensemble budget vs dépenses, montant restant et pourcentage utilisé, alertes visuelles de dépassement, historique des dernières dépenses

## Stack technique

| Couche | Technologies |
|---|---|
| **Backend** | Python, Django 5.1, Django REST Framework, SimpleJWT, django-cors-headers |
| **Frontend** | React 19, Vite, React Router, Axios, Bootstrap 5 |
| **Auth** | JWT (access / refresh) via `djangorestframework-simplejwt` |
| **Base de données** | SQLite (développement) — PostgreSQL possible en production |
| **Tests** | Django `unittest`, BDD avec `behave` |

## Prérequis

- Python 3.11+
- Node.js 18+ (recommandé 20/22) et npm

## Configuration des variables d'environnement

⚠️ **Aucun secret n'est versionné.** La clé secrète Django est lue depuis l'environnement (avec repli non sécurisé en développement uniquement) :

```python
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-insecure-key")
```

| Variable | Description | Obligatoire |
|---|---|---|
| `DJANGO_SECRET_KEY` | Clé secrète Django (sert aussi de clé de signature JWT). **Obligatoire hors développement.** | Recommandé |

Définir la variable avant de lancer le serveur :

```bash
# PowerShell (Windows)
$env:DJANGO_SECRET_KEY = "votre-cle-secrete-longue-et-aleatoire"

# Bash (Linux/macOS)
export DJANGO_SECRET_KEY="votre-cle-secrete-longue-et-aleatoire"
```

> Générer une clé : `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`

## Installation et lancement

### Backend (Django)

```bash
cd Backend
python -m venv env
# Windows :
.\env\Scripts\Activate.ps1
# Linux/macOS :
# source env/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver          # http://localhost:8000
```

### Frontend (React)

```bash
cd Frontend
npm install
npm run dev                         # http://localhost:5173
```

## Tests

```bash
cd Backend
python manage.py test               # tests unitaires
behave budget/features/             # tests BDD (behave)
```

## Structure du projet

```
gestion-budget-personnel/
├── Backend/                 # API Django REST
│   ├── Backend/             # Configuration (settings, urls)
│   ├── User/                # Authentification (modèle User personnalisé)
│   ├── budget/              # Budgets + dépenses (models, views, serializers)
│   └── requirements.txt
└── Frontend/                # SPA React (Vite)
    └── src/
        ├── pages/           # Dashboard, GestionBudget, GestionDepenses, Login, Register
        ├── components/      # Navbar, ...
        ├── services/        # Appels API (Axios)
        └── context/         # État d'authentification
```

## Licence

Distribué sous licence MIT. Voir [LICENSE](LICENSE).
