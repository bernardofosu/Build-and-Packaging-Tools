# 🧭 Where Stuff Gets Installed (Typical Defaults)

Use these commands to see your exact paths:

```bash
# Linux/macOS
which python && which pip
# Windows (CMD)
where python

# Show site-packages and other info
python -m site

# Show interpreter path
python -c "import sys; print(sys.executable)"
```

---

## 1) 🐍 Plain `pip` (no venv)
- **Packages** → system/user site-packages  
  - Linux: `/usr/lib/pythonX.Y/site-packages` or `$HOME/.local/lib/pythonX.Y/site-packages`
- **Console scripts** →  
  - Linux/mac: `$HOME/.local/bin` (if `--user`) or `/usr/bin`  
  - Windows: `%APPDATA%\Python\PythonXY\Scripts`
- **Notes:** Pollutes global Python; version conflicts likely.

---

## 2) 🧪 `pip` inside a virtualenv (`python -m venv .venv`)
- **Packages** →  
  - Linux/mac: `.venv/lib/pythonX.Y/site-packages`  
  - Windows: `.venv\Lib\site-packages`
- **Console scripts** →  
  - Linux/mac: `.venv/bin`  
  - Windows: `.venv\Scripts`
- **Activate** →  
  - Linux/mac: `. .venv/bin/activate`  
  - Windows: `.venv\Scripts\activate`

---

## 3) 📦 `pipx` (for global CLI tools, not project deps)
- **Tool venvs** →  
  - Linux/mac: `~/.local/pipx/venvs/<tool>`  
  - Windows: `%USERPROFILE%\.local\pipx\venvs\<tool>`
- **Shims on PATH** →  
  - Linux/mac: `~/.local/bin`  
  - Windows: `%USERPROFILE%\.local\bin`
- **Example:** `pipx install poetry` puts the **poetry CLI** in its own venv; your projects still use their own envs.

---

## 4) 📁 Pipenv
- **Install tool via pipx** → `pipx install pipenv`
- **Project envs:**  
  - Default (Linux/mac): `~/.local/share/virtualenvs/<project>-<hash>`  
  - Default (Windows): `%USERPROFILE%\.virtualenvs\<project>-<hash>`  
  - **In-project (recommended):** set `PIPENV_VENV_IN_PROJECT=1` → `.venv/`
- **Show path** → `pipenv --venv`

---

## 5) 📝 Poetry
- **Install tool via pipx** → `pipx install poetry`
- **Project envs:**  
  - Default: Poetry cache venvs (varies by OS) — use `poetry env info -p` to see exact path  
  - **In-project (nice & explicit):** `poetry config virtualenvs.in-project true` → `.venv/`
- **Show path** → `poetry env info -p`

---

## 6) 📦 PDM
- **Install tool via pipx** → `pipx install pdm`
- **Envs (two modes):**  
  - **Virtualenv mode (common):** `pdm venv create` → PDM-managed venv (path via `pdm info --env`)  
  - **PEP 582 mode:** puts deps under `__pypackages__/X.Y/` in your project (no activation needed), enable with `pdm config python.use_venv false` *(varies by version)*
- **Show path** → `pdm info --env`

---

## 7) 🐣 Hatch
- **Install tool via pipx** → `pipx install hatch`
- **Envs:**  
  - Managed per-project **envs** defined in `pyproject.toml` → created in Hatch’s store (OS-specific) or inline; find with `hatch env find` / `hatch env show`  
  - Can also use `.venv/` if you prefer
- **List envs** → `hatch env list`

---

## ✅ What Each Tool Is Best At

| Use case | Good choices | Why |
|---|---|---|
| Quick script / throwaway | `venv` + `pip` | Minimal, fast, no extra tooling. |
| App development (web, CLI, services) | `venv` + `pip-tools` **or** Poetry **or** PDM | Lock deps, reproducible installs; Poetry/PDM give nice UX. |
| Library to publish to PyPI | **Hatch (hatchling)** **or** Poetry **or** setuptools + `python -m build` | Modern PEP 621 metadata; clean builds; easy sdist/wheel. |
| Global CLI tools (build, twine, black, mypy…) | **pipx** | Keeps tools isolated and always on PATH. |
| Monorepo / multiple envs per project | **Hatch** | First-class multi-env workflows, matrices, versioning. |
| No-venv workflow | **PDM (PEP 582)** | Optional `__pypackages__` mode avoids venv activation. |

---

## ➕ Pros / ➖ Cons (short and honest)

### `venv` + `pip`
- ➕ Built-in, simple, universal  
- ➖ No lockfile by default (use **pip-tools** to pin)

### `pipx`
- ➕ Zero-conf global CLIs; no pollution  
- ➖ Not for project deps

### Pipenv
- ➕ Simple UX; `Pipfile`/lock  
- ➖ Slower/more fragile in big projects; less popular lately

### Poetry
- ➕ Great UX; lockfile; publishes libs easily; scripts  
- ➖ “Poetry envs” abstraction can confuse paths unless you set **in-project = true**

### PDM
- ➕ PEP 621 by default; fast; can do PEP 582; good for apps  
- ➖ PEP 582 not universal in all tooling; team must agree on mode

### Hatch
- ➕ Excellent for libraries; multi-env/test matrices; versioning; super fast builds (**hatchling**)  
- ➖ Smaller mental model shift; app workflows need a tiny bit of setup vs Poetry

### setuptools + wheel + build + twine (classic stack)
- ➕ Industry standard, boring & solid; integrates everywhere  
- ➖ More manual (you add extras like **pip-tools** for locking)

---

## 🏭 “Best for Prod” Guidance

### For deploying **applications** (FastAPI, Django, CLIs)
- Prefer **container images** or **.venv with pinned requirements**.
- Use a lock: **pip-tools** (`requirements.in` → pinned `requirements.txt`) **or** Poetry/PDM lockfiles.
- Build a **wheelhouse** for air‑gapped/fast installs:
  ```bash
  pip wheel -r requirements.txt -w wheels/
  pip install --no-index --find-links wheels -r requirements.txt
  ```
- Keep runtime lean: only what the app needs. Tooling stays in **pipx** (build, twine, black, mypy).

### For publishing **libraries** to PyPI
- Use **Hatch** (or Poetry) with **PEP 621** metadata and `python -m build`:
  ```bash
  python -m build         # produces dist/*.whl, *.tar.gz
  twine upload dist/*     # or: hatch publish  /  poetry publish
  ```
- CI: test on matrix (py versions + platforms), sign wheels if required.

### Paths for sanity in prod
- Prefer **in-project envs**: `.venv/`  
  - Poetry: `poetry config virtualenvs.in-project true`  
  - Pipenv: `PIPENV_VENV_IN_PROJECT=1`
- Print paths in CI:
  ```bash
  python -c "import sys; print(sys.executable)"
  python -m site
  ```
- Tool-specific:
  ```bash
  poetry env info -p
  pipenv --venv
  pdm info --env
  hatch env show
  ```

---

## 🧪 Quick “Where Am I?” Cheat Sheet

```bash
# Which Python & pip am I using?
which python && which pip         # Linux/mac
where python                      # Windows

# Where will packages install?
python -m site

# venv activate/deactivate
. .venv/bin/activate              # Linux/mac
.venv\Scriptsctivate            # Windows
deactivate

# Tool env locations
pipenv --venv
poetry env info -p
pdm info --env
hatch env list
```
