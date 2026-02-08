```markdown
# 🚀 Inov CMS - Plateforme de Gestion de Contenus Sociaux

Une plateforme centralisée pour la gestion des réseaux sociaux de **Inov Cameroon**. 
Ce CMS permet aux départements (Inov CGA, Inov Tech, Inov Learn, Inov Agri) de générer des idées via l'IA, de planifier un calendrier éditorial et d'analyser les performances.

![Python](https://img.shields.io/badge/Python-3.12-blue.svg)
![Svelte](https://img.shields.io/badge/SvelteKit-Orange.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100-green.svg)

## ✨ Fonctionnalités

- **🤖 Génération d'Idées IA** : Intégration avec OpenRouter pour générer des posts via Llama 3, Gemma, etc.
- **📅 Calendrier Éditeur** : Planification visuelle des publications par semaine.
- **📝 Gestion des Contenus** : CRUD complet (Créer, Lire, Mettre à jour, Supprimer) des posts.
- **📊 Tableau de Bord & Analyse** : Statistiques de performance et graphiques.
- **👥 Multi-Départements** : Gestion séparée pour CGA, Tech, Learn et Agri.
- **🔐 Authentification Sécurisée** : Login/Logout avec JWT et Bcrypt.
- **⚙️ Centralisation des Paramètres** : Gestion des clés API et configuration des plateformes.

## 🛠️ Stack Technique

### Frontend
- **Framework** : SvelteKit
- **Styling** : TailwindCSS
- **Icônes** : Lucide Svelte
- **HTTP** : Fetch API

### Backend
- **Framework** : FastAPI
- **Base de données** : SQLite (via SQLAlchemy ORM)
- **Auth** : Python-Jose (JWT), Passlib (Bcrypt)
- **IA Client** : Requests

## 📋 Prérequis

Avant de commencer, assure-toi d'avoir installé :
- [Node.js](https://nodejs.org/) (v18 ou supérieur)
- [Python](https://www.python.org/) (v3.12 recommandé)
- [Git](https://git-scm.com/)

## 🚀 Installation et Démarrage

Ce projet est divisé en deux parties : le Backend (API) et le Frontend (Interface).

### 1. Cloner le projet

```bash
git clone <url-de-ton-repo>
cd inov-cms
```

### 2. Backend (Python)

Ouvre un terminal dans le dossier du projet.

```bash
# Créer l'environnement virtuel
python -m venv backend/.venv

# Activer l'environnement (Windows)
backend\.venv\Scripts\activate
# (Sur Mac/Linux : source backend/.venv/bin/activate)

# Installer les dépendances
pip install fastapi uvicorn sqlalchemy pydantic passlib[bcrypt] python-jose[cryptography] requests

# Lancer le serveur API (Il tournera sur http://localhost:8000)
uvicorn backend.main:app --reload
```

> **Note** : Au premier démarrage, l'application créera automatiquement la base de données SQLite (`cms.db`) et un utilisateur par défaut.

### 3. Frontend (Svelte)

Ouvre un **deuxième terminal** (garde le premier ouvert pour Python).

```bash
# Installer les dépendances
npm install

# Lancer le serveur de développement (Il tournera sur http://localhost:5173)
npm run dev
```

### 4. Accéder à l'application

1.  Ouvre ton navigateur sur [http://localhost:5173](http://localhost:5173).
2.  Connecte-toi avec le compte par défaut :
    *   **Email** : `admin@inov.cm`
    *   **Mot de passe** : `admin123`

## 📂 Structure du Projet

```text
inov-cms/
├── backend/                # API FastAPI
│   ├── .venv/             # Environnement virtuel Python
│   ├── cms.db             # Base de données SQLite (générée auto)
│   ├── main.py            # Point d'entrée de l'API
│   ├── routes.py          # Toutes les routes API (Login, IA, Contenus...)
│   ├── models.py          # Modèles de la Base de Données (User, Content, Settings)
│   └── database.py        # Configuration de la connexion BDD
│
├── src/                   # Application SvelteKit
│   ├── routes/            # Pages de l'application
│   │   ├── +page.svelte          # Page de Login
│   │   └── app/                  # Zone protégée (Dashboard, etc.)
│   │       ├── +layout.svelte    # Layout global (Sidebar + Topbar)
│   │       ├── dashboard/
│   │       ├── idees-ia/
│   │       ├── calendrier/
│   │       ├── contenus/
│   │       └── parametres/
│   ├── lib/               # Composants et utilitaires
│   │   └── components/
│   │       ├── Sidebar.svelte
│   │       └── Topbar.svelte
│   └── app.css           # Styles globaux et Tailwind
│
├── static/                # Fichiers statiques (Images, Favicon)
├── package.json          # Dépendances Node.js
└── README.md             # Ce fichier
```

## ⚙️ Configuration

### Clés API (OpenRouter)

Pour utiliser la génération d'idées IA :
1.  Connecte-toi à l'application.
2.  Va dans la page **Paramètres**.
3.  Entre ta clé API OpenRouter dans le champ prévu à cet effet.
4.  Clique sur sur "Sauvegarder".

Les clés sont stockées dans la base de données locale `cms.db`.

## 📚 Documentation API

Une fois le backend lancé, FastAPI génère automatiquement une documentation interactive :
- **Swagger UI** : [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc** : [http://localhost:8000/redoc](http://localhost:8000/redoc)

Tu peux tester toutes les routes (`/login`, `/generate-ideas`, `/contents`) directement depuis ces interfaces.

## 🐛 Dépannage

**Problème : Erreur `AttributeError: module 'datetime' has no attribute 'utcnow'`**
*Solution* : Ce projet est configuré pour Python 3.12. Si tu utilises une version plus ancienne, vérifie `models.py` et remplace `datetime.now(timezone.utc)` par `datetime.utcnow()`.

**Problème : Le CSS ne s'affiche plus**
*Solution* : Supprime le dossier `.svelte-kit` à la racine et relance `npm run dev`.

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour les changements majeurs, merci d'ouvrir une issue pour discuter d'abord.

## 📄 Licence

Ce projet est propriété d'Inov Cameroon.
```

### Conseils pour la suite
Ce fichier est vivant. N'hésite pas à le mettre à jour si tu ajoutes de nouvelles fonctionnalités (par exemple, si tu ajoutes la connexion à GetLate pour la publication réelle sur Facebook).