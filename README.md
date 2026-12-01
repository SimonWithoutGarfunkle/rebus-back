# Rébus — API

API REST qui transforme une courte phrase française en rébus illustré (PNG).
Reprise du projet `Rebus` : même moteur, même catalogue, même composition, mais
sans interface graphique, avec des comptes utilisateurs et un historique des
phrases en base PostgreSQL. Projet de formation, pas de mise en production.

## Démarrer avec Docker seulement

L'API et PostgreSQL, sans rien installer d'autre (eSpeak NG et le catalogue sont dans l'image) :

```sh
docker compose up -d --build
```

Puis ouvrir <http://localhost:8000/docs>.

## Prérequis pour développer

- [uv](https://docs.astral.sh/uv/) (gère Python 3.13 et les dépendances)
- eSpeak NG : `brew install espeak-ng` (macOS) ou `apt install espeak-ng` (Debian/Ubuntu)
- Sous Windows : `winget install eSpeak-NG.eSpeak-NG`, puis indiquer à Phonemizer où trouver la bibliothèque (une seule fois, puis rouvrir le terminal) :

  ```powershell
  [Environment]::SetEnvironmentVariable('PHONEMIZER_ESPEAK_LIBRARY', 'C:\Program Files\eSpeak NG\libespeak-ng.dll', 'User')
  ```

- Docker, pour la base PostgreSQL locale

## Installation

```sh
uv sync
docker compose up -d db   # PostgreSQL seul, sur localhost:5432 (base, utilisateur et mot de passe : rebus)
```

## Lancer en local

```sh
uv run rebus serve
```

L'API écoute sur <http://127.0.0.1:8000>, documentation interactive (Swagger) sur
<http://127.0.0.1:8000/docs>. Les tables sont créées au démarrage si elles
n'existent pas. Une autre base se choisit avec la variable `DATABASE_URL`
(format SQLAlchemy, par défaut `postgresql+psycopg://rebus:rebus@localhost:5432/rebus`).

## Utilisation

Pas de mot de passe : un nom d'utilisateur suffit pour s'inscrire puis se
connecter. La connexion renvoie un jeton à passer dans l'en-tête
`Authorization: Bearer <jeton>` (bouton « Authorize » dans Swagger).

| Méthode | Chemin | Rôle |
|---|---|---|
| `POST` | `/users` | Inscription : `{"username": "simon"}` → 201 |
| `POST` | `/sessions` | Connexion : `{"username": "simon"}` → `{"token": …, "user": …}` |
| `DELETE` | `/sessions` | Déconnexion : le jeton n'est plus valable → 204 |
| `GET` | `/users/me` | L'utilisateur connecté |
| `POST` | `/rebus` | Génère un rébus : `{"sentence": "chat lu"}` → 201, image PNG en data URL et étapes de construction, phrase ajoutée à l'historique |
| `GET` | `/users/me/history` | Historique des phrases, plus récentes d'abord (`?limit=50&offset=0`) |

Les images ne sont pas stockées : seule la phrase l'est. Renvoyer une phrase de
l'historique à `POST /rebus` régénère un rébus, éventuellement une autre
variante (le moteur tire au hasard parmi les meilleurs plans).

Le champ `steps` de la réponse détaille la construction du rébus, comme
l'accordéon « Étapes » de l'interface Gradio du projet d'origine : phonèmes,
unités sonores et leur graphie, plan avec le dictionnaire direct seul, puis
plan avec le dictionnaire approximatif (celui de l'image). Chaque segment
indique sa nature (`text`, `exact` ou `approximate`), les unités qu'il couvre
et, pour une approximation, son type (`coda ignorée`, `schwa élidé`) et le son
du mot de l'image.

Exemple :

```sh
curl -X POST localhost:8000/users -H "Content-Type: application/json" -d '{"username": "simon"}'
curl -X POST localhost:8000/sessions -H "Content-Type: application/json" -d '{"username": "simon"}'
curl -X POST localhost:8000/rebus -H "Authorization: Bearer <jeton>" -H "Content-Type: application/json" -d '{"sentence": "chat lu"}'
curl localhost:8000/users/me/history -H "Authorization: Bearer <jeton>"
```

## Commandes

```sh
uv run pytest        # tests (SQLite en mémoire par défaut, voir ci-dessous)
uv run ruff check .  # lint
uv run ruff format . # formatage
uv run rebus explain "j'ai lu"   # détail du moteur pour une phrase
uv run rebus sheet               # planche d'évaluation HTML (sheet/index.html)
```

Les tests de l'API tournent par défaut sur SQLite en mémoire, sans Docker. Pour
les lancer sur PostgreSQL, définir `TEST_DATABASE_URL` vers une base **dédiée
aux tests** (ses tables sont vidées à chaque test), par exemple :

```sh
docker compose exec db createdb -U rebus rebus_test
TEST_DATABASE_URL=postgresql+psycopg://rebus:rebus@localhost:5432/rebus_test uv run pytest
```
