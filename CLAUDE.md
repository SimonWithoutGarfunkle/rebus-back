# Rébus — API

API REST qui génère des rébus illustrés (PNG) à partir de courtes phrases françaises, avec des comptes utilisateurs (nom seul, sans mot de passe) et l'historique de leurs phrases en PostgreSQL. Projet de formation, aucune mise en production.

Reprise du projet `../Rebus` : le moteur, le catalogue, la composition et la planche d'évaluation en sont repris à l'identique. L'interface Gradio est remplacée par l'API.

- Décisions transverses (conventions phonétiques, résultats des spikes) : `docs/decisions.md`
- Utilisation de l'API : `README.md`

## Commandes

- Build : aucun
- Base locale : `docker compose up -d db` (`docker compose up -d --build` lance aussi l'API)
- Lancer l'API : `uv run rebus serve` (Swagger sur http://127.0.0.1:8000/docs)
- Tests : `uv run pytest` (SQLite en mémoire ; `TEST_DATABASE_URL` pour PostgreSQL)
- Test ciblé : `uv run pytest tests/<fichier>.py::<test>`
- Lint / format : `uv run ruff check . && uv run ruff format --check .`

eSpeak NG doit être installé sur la machine (voir README).

## Conventions

- Code en anglais : identifiants et noms de tests. Messages d'erreur de l'API et commits en français.
- Trois parties indépendantes, qui ne communiquent que par un plan de rébus (suite ordonnée de segments, image ou texte) :
  - moteur (`engine.py`, `catalogue.py`) : phrase → plan de rébus ;
  - composition (`compose.py`) : plan de rébus → PNG, sans aucune connaissance de la phonétique ;
  - interfaces (`api.py`, CLI dans `__init__.py`) : elles enchaînent moteur et composition, sans logique métier.
- Persistance (`db.py`, SQLAlchemy) : utilisateurs et historique des phrases uniquement. Les images ne sont jamais stockées, et le moteur ne connaît pas la base.
- Le schéma est créé au démarrage (`create_all`), sans migrations.
- Le catalogue (associations sonores et illustrations) est un ensemble de fichiers statiques locaux, pas en base.
- Aucun service distant à l'exécution : ni IA, ni phonétisation en ligne, ni recherche d'images.
- Toute nouvelle dépendance est un choix à soumettre.
