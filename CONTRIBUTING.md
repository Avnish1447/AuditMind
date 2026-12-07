# Contributing

AuditMind is an internal project of the **AI Innovators Hub at VIT Bhopal**. The repository is public so that others can read it, but **we do not accept contributions from outside the club**. Issues are for club members to claim, and pull requests or issue claims from non-members will be closed.

If you are a club member, thanks for helping build AuditMind. The rest of this guide is for you.

## Finding work

Pick an open issue labelled `good first issue` (beginner-friendly) or any issue for your area (`frontend`, `backend`, `ml`). Comment "I'll take this" and wait for it to be assigned to you before starting. Check the issue's **Depends on** line first. One open issue per person is plenty.

## Development Setup

**ML service (Python 3.12)**

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r ml/requirements-dev.txt
PYTHONPATH=. pytest
```

**Backend (Java 21, Gradle)** and **frontend (Node 22)**: see `backend/README.md` and `frontend/README.md` once scaffolded.

Copy `.env.example` to `.env` for local settings.

## Branch Naming

- `feature/<short-description>`
- `fix/<short-description>`
- `docs/<short-description>`
- `chore/<short-description>`

## Commit Messages

Conventional commits: `feat: add opportunity ranking endpoint`, `fix: handle missing transaction amount`, `docs: update dataset setup steps`, `test: add life stage agent tests`.

## Before opening a pull request

```bash
black ml llm tests && isort ml llm tests      # Python
pytest                                         # Python tests
./gradlew build                                # backend (once scaffolded)
npm run lint && npm run build                  # frontend (once scaffolded)
```

1. Keep pull requests focused on one issue and link it (`Closes #123`).
2. Add or update tests for changed behavior.
3. If you change an API field, update `ml/service/schemas.py` (or the Spring DTO) **and** `docs/READMEs/api_reference.md` in the same PR.
4. Request review once CI passes.

## Adding a New Agent

1. Create a module in `ml/agents/` with a class that follows the `Agent` protocol in `ml/agents/base.py`.
2. Handle missing (`None`) features without raising.
3. Add focused tests under `tests/ml/`.
4. Wire it into `/score` only after the interface is stable.

## Code Style

- Python: `black` and `isort`; type hints on public functions.
- Java: Spotless / Google Java Format (set up by the backend issues).
- Frontend: ESLint and Prettier, TypeScript strict.
- Keep functions small and names domain-specific. Prefer explicit schemas at service boundaries.
