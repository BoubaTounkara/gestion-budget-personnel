# 🎯 MVP - Gestion de Budget Personnel

## 📋 Fonctionnalités MVP

### 🔐 Authentification
- ✅ **Créer un compte** (email + mot de passe sécurisé)
- ✅ **Se connecter** (email + mot de passe)
- ✅ **Se déconnecter** (intégré dans la navbar)

### 💰 Gestion des Budgets
- ✅ **Définir un budget mensuel** (montant + mois + année)
- ✅ **Consulter ses budgets** (liste + détails)
- ✅ **Ajuster un budget existant** (modifier le montant)
- ✅ **Supprimer un budget** (si nécessaire)

### 💸 Gestion des Dépenses
- ✅ **Ajouter une dépense** (montant + date + catégorie + description)
- ✅ **Consulter ses dépenses** (liste + filtres)
- ✅ **Modifier une dépense** (corriger montant/catégorie)
- ✅ **Supprimer une dépense** (annuler une erreur)

### 📊 Tableau de Bord
- ✅ **Vue d'ensemble** (budget mensuel + dépenses totales)
- ✅ **Calculs automatiques** (montant restant + pourcentage utilisé)
- ✅ **Alertes visuelles** (dépassement de budget)
- ✅ **Historique récent** (5 dernières dépenses)

## 🏗️ Architecture MVP

### Backend (Django)
```
📁 Backend/
├── 📁 User/           # Authentification
│   ├── models.py      # Modèle User personnalisé
│   ├── views.py       # Login + Register
│   ├── serializers.py # Validation
│   └── urls.py        # Routes auth
├── 📁 budget/         # Logique métier
│   ├── models.py      # Budget + Expense
│   ├── views.py       # CRUD API
│   ├── serializers.py # Validation
│   └── urls.py        # Routes budget/dépenses
└── 📁 Backend/        # Configuration
    ├── settings.py    # Config Django
    └── urls.py        # Routes principales
```

### Frontend (React)
```
📁 Frontend/src/
├── 📁 pages/          # Pages principales
│   ├── Dashboard.jsx  # Tableau de bord
│   ├── GestionBudget.jsx    # CRUD budgets
│   ├── GestionDepenses.jsx # CRUD dépenses
│   ├── Login.jsx      # Connexion
│   └── Register.jsx   # Inscription
├── 📁 components/     # Composants réutilisables
│   └── Navbar.jsx     # Navigation + déconnexion
├── 📁 services/       # API calls
│   ├── api.jsx        # Configuration Axios
│   ├── auth/          # Services auth
│   └── budget/        # Services budget/dépenses
└── 📁 context/        # État global
    └── UserAuth.jsx   # Gestion auth
```

## 📦 Dépendances MVP

### Backend - requirements.txt
```txt
# Core Django Framework
Django==5.1.6
djangorestframework==3.15.2
djangorestframework_simplejwt==5.4.0
django-cors-headers==4.7.0

# Tests (BDD + Unitaires)
behave==1.3.3
django-behave==0.1.0

# Utilitaires essentiels
python-dotenv==1.1.0
PyJWT==2.10.1
python-dateutil==2.9.0.post0
```

### Frontend - package.json
```json
{
  "dependencies": {
    "axios": "^1.12.2",
    "bootstrap": "^5.3.8",
    "bootstrap-icons": "^1.13.1",
    "react": "^19.1.1",
    "react-dom": "^19.1.1",
    "react-router-dom": "^7.9.4"
  }
}
```

## 🚀 Installation et Lancement

### Backend
```bash
cd Backend
python -m venv env
.\env\Scripts\Activate.ps1  # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend
```bash
cd Frontend
npm install
npm run dev
```

## 🧪 Tests

### Tests Backend
```bash
cd Backend
python manage.py test
```

### Tests BDD
```bash
cd Backend
behave budget/features/
```

## 📊 Résumé MVP

- **Backend** : 8 dépendances essentielles (vs 127 avant)
- **Frontend** : 5 pages principales (vs 8 avant)
- **Tests** : Conservés (BDD + unitaires)
- **Fonctionnalités** : MVP complet et fonctionnel

## 🎯 Objectif MVP

Un utilisateur peut :
1. S'inscrire avec email/mot de passe
2. Se connecter de manière sécurisée
3. Définir un budget mensuel
4. Ajouter des dépenses catégorisées
5. Voir son tableau de bord avec métriques
6. Modifier/supprimer budgets et dépenses
7. Suivre ses finances avec calculs automatiques

**Simple, efficace, fonctionnel !**
