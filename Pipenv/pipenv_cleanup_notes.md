# 🧹 FastAPI “fasthello” — **Full Cleanup Notes** (Pipenv + pipx + build artifacts)

Use these steps to remove **everything** you set up for the Pipenv workflow — packages, virtualenv, CLI shims, build outputs, and optional PATH edits.

> Tip: Run from your project root (`fasthello/`) unless stated otherwise.

---

## 0) 🛑 Stop any running server
```bash
# If uvicorn/fasthello is running in another terminal, stop it with CTRL+C.
# Or force-kill any leftover uvicorn:
pkill -f "uvicorn .*fasthello" || true

# Optional: see PIDs first
ps aux | grep uvicorn | grep -v grep
```

---

## 1) 📦 Uninstall package(s) from the Pipenv environment
If you installed **fasthello** into Pipenv’s venv:
```bash
pipenv run pip show fasthello || echo "fasthello not installed in Pipenv env"
pipenv run pip uninstall -y fasthello || true
```

If you installed tools (dev) in Pipenv as well:
```bash
pipenv run pip uninstall -y build wheel setuptools twine || true
```

Remove **all** currently installed packages (safest bulk remove):
```bash
pipenv run pip freeze > requirements.txt
pipenv run pip uninstall -y -r requirements.txt || true
rm -f requirements.txt
python -m pip uninstall -y twine
```

> Alternative (Pipenv native):  
> ```sh
> pipenv uninstall --all        # remove all default packages from Pipfile
> pipenv uninstall --all-dev    # remove all dev packages from Pipfile
> ```

---

## 2) 🧪 Remove the Pipenv **virtual environment**
```bash
pipenv --venv || echo "No Pipenv venv found"
pipenv --rm   || true
```

If you used **in-project venv** (`.venv/`), Pipenv usually removes it. If anything remains:
```bash
rm -rf .venv
```

---

## 3) 🧹 Delete build artifacts and Python caches
```bash
rm -rf dist build *.egg-info src/*.egg-info
find . -type d -name "__pycache__" -prune -exec rm -rf {} +
rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage htmlcov
```

---

## 4) 🔗 Remove any **symlink** you created for the CLI
If you linked `fasthello` into `~/.local/bin/`:
```bash
rm -f "$HOME/.local/bin/fasthello"
```

Confirm it’s gone:
```bash
command -v fasthello || echo "fasthello not found (good)"
```

---

## 5) 🌐 Remove the **Pipenv tool** (installed via pipx)
If you installed Pipenv with pipx:
```bash
pipx list | sed -n '1,200p'            # see installed pipx apps
pipx uninstall pipenv                  # remove the Pipenv CLI & its pipx venv
```

(Optional) Remove other pipx-installed tools (only if you’re sure):
```bash
# example only:
# pipx uninstall build
# pipx uninstall twine
```

> **Note:** pipx stores shims in `~/.local/bin`. If you manually added a symlink, remove it as shown in Step 4.

---

## 6) 🧭 (Optional) Revert PATH edits you added
If you earlier added `~/.local/bin` or the project’s `.venv/bin` to PATH:
```bash
# View lines you may want to remove
grep -n 'local/bin' ~/.bashrc || true
grep -n '\.venv/bin' ~/.bashrc || true

# You can manually edit ~/.bashrc and remove those export lines, then:
source ~/.bashrc
```

> ⚠️ Keep `~/.local/bin` if you still use pipx or user-installed CLIs. Remove only if you’re sure.

---

## 7) 🧪 (Optional) Clear pip caches
```bash
pipenv run pip cache purge 2>/dev/null || true  # if the env still exists
pip cache purge || true                        # your global/user pip cache
```

---

## 8) 🧽 Final project cleanup (if you want to remove the repo too)
```bash
cd .. && rm -rf fasthello
```

---

## ✅ Sanity checks
```bash
# No Pipenv venv remains (should error):
pipenv --venv || echo "No Pipenv venv (good)"

# fasthello not on PATH:
command -v fasthello || echo "fasthello not found (good)"

# pipx no longer lists pipenv:
pipx list | grep -i pipenv || echo "pipenv not in pipx (good)"
```

---

## 🧠 Notes & Gotchas
- If you installed the wheel **outside** Pipenv (e.g., in a different venv or system Python), you must activate that environment and run:
  ```bash
  pip uninstall fasthello
  ```
- If you used **pipx install .** for a global CLI, remove it via:
  ```bash
  pipx uninstall fasthello
  ```
- If you run into “Permission denied,” you likely need `sudo` for system-wide locations (e.g., `/usr/local/bin`).

---

Happy cleaning! 🧼✨
