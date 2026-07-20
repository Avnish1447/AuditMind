# Contributing

Thanks for helping build the Multi-Agent Recommendation System.

## Development Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
pip install -r ml/requirements.txt
pip install -r llm/requirements.txt

cd frontend/react-app
npm install
```

Copy `.env.example` to `.env` and fill in local credentials as needed.

## Branch Naming

Use short, descriptive branch names:

- `feature/<short-description>`
- `fix/<short-description>`
- `docs/<short-description>`
- `chore/<short-description>`

## Commit Messages

Use conventional commit style:

- `feat: add opportunity ranking endpoint`
- `fix: handle missing transaction amount`
- `docs: update dataset setup steps`
- `test: add life stage agent tests`

## Running Tests

```bash
pytest
```

Run formatting before opening a pull request:

```bash
black backend ml llm tests
isort backend ml llm tests
cd frontend/react-app && npm run format
```

## Opening a Pull Request

1. Keep pull requests focused.
2. Include a clear summary and testing notes.
3. Link related issues.
4. Add or update tests for changed behavior.
5. Request review once CI passes.

## Adding a New Agent

1. Create a new module in `ml/agents/`.
2. Add a class with a short docstring describing the ML approach.
3. Implement a `predict()` method with typed inputs and outputs.
4. Wire the agent into the backend only after the interface is stable.
5. Add focused tests under `tests/ml/`.

## Code Style

- Python: `black` and `isort`
- Frontend: `prettier`
- Keep functions small and names domain-specific.
- Prefer explicit schemas for API boundaries.

