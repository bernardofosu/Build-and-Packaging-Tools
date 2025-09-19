## 🧹 Full cleanup

Remove just the package from the Poetry env:
```bash
deactivate

poetry run pip uninstall -y fasthello || true
```

Remove **all** deps from the Poetry env:
```bash
# Poetry manages deps via lockfile; normally you'd remove groups via 'poetry remove'
# For a full wipe of what's currently installed:
poetry run pip freeze > requirements.txt
poetry run pip uninstall -y -r requirements.txt || true
rm -f requirements.txt
```

Remove the Poetry environment completely:
```bash
poetry env info -p || echo "No Poetry env found"
poetry env remove --all || true
```

Remove build artifacts & caches:
```bash
rm -rf dist build *.egg-info src/*.egg-info
find . -type d -name "__pycache__" -prune -exec rm -rf {} +
rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage htmlcov
```

Optional: remove a global CLI you may have installed with **pipx**:
```bash
pipx uninstall poetry   # removes the Poetry tool itself
```

Remove the project (optional):
```bash
cd .. && rm -rf fasthello
```

---

## 🧠 Poetry + pipx: “double isolation” (by design)

- **pipx layer** → `pipx install poetry` keeps the **Poetry CLI** isolated (lives in `~/.local/pipx/venvs/poetry`, shim in `~/.local/bin`).  
- **Poetry layer** → per‑project venv (we forced `.venv/`), where your **app deps** live.  
- They don’t conflict; tools stay clean, projects stay reproducible.

---

Happy shipping with Poetry! 🚀
