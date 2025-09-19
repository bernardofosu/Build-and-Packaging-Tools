# 📦 FastAPI “fasthello” — **Poetry** Workflow (Poetry via **pipx**)

A clean, copy‑paste guide to build the same app using **Poetry** (installed globally with **pipx**), run it, build wheels, share/install them, and clean up. Includes EC2 host/port notes and a quick wheel verification step — all with emojis 😄

> **Important:** **Do NOT forget `src/fasthello/__init__.py`.** Without it, the folder isn’t a Python *package* and your wheel will be built **without** your code. See the **Troubleshooting** section at the end.

---

## 0) One‑time: Install Poetry with **pipx**
> Keeps Poetry isolated from your project deps.

```bash
# Install pipx (user)
python -m pip install --user pipx
python -m pipx ensurepath   # restart shell if needed

# Install Poetry via pipx
pipx install poetry

# Check
poetry --version
```

> Optional (Poetry 2.x): bring back `poetry shell`
```bash
poetry self add poetry-plugin-shell
```

---

## 1) Create the project (src layout)

### Option A — Use Poetry to scaffold
```bash
poetry new --src fasthello
cd fasthello
```
This creates:
```
fasthello/
├─ pyproject.toml
├─ README.rst
├─ src/
│  └─ fasthello/__init__.py   # ← exists by default
└─ tests/
```

### Option B — Start from empty folder (manual)
```bash
mkdir -p fasthello/src/fasthello && cd fasthello
echo '# fasthello' > README.md
python - <<'PY'
from pathlib import Path
pkg = Path('src/fasthello')
pkg.mkdir(parents=True, exist_ok=True)
# REQUIRED for packaging:
(Path(pkg / '__init__.py')).write_text('')
PY
```

---

## 2) Add dependencies (FastAPI + Uvicorn)
```bash
poetry add fastapi uvicorn
```

---

## 3) Configure `pyproject.toml`
Add/adjust these sections (keep other fields Poetry created):

```toml
[tool.poetry]
name = "fasthello"
version = "0.1.0"
description = "Tiny FastAPI hello world"
readme = "README.md"
# Tell Poetry that our package lives under src/
packages = [{ include = "fasthello", from = "src" }]

[tool.poetry.dependencies]
python = ">=3.9"
fastapi = ">=0.112"
uvicorn = ">=0.30"

[tool.poetry.scripts]
fasthello = "fasthello.__main__:main"

[build-system]
requires = ["poetry-core>=1.9.0"]
build-backend = "poetry.core.masonry.api"
```

---

## 4) App files

### `src/fasthello/app.py`
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"hello": "world", "message": "This is my first FastAPI program!"}
```

### `src/fasthello/__main__.py`
```python
import os
import uvicorn

def main():
    host = os.getenv("APP_HOST", "127.0.0.1")
    port = int(os.getenv("APP_PORT", "8000"))
    uvicorn.run("fasthello.app:app", host=host, port=port)

if __name__ == "__main__":
    main()
```

---

## 5) Install & run (Poetry venv)
```bash
poetry install          # creates/uses a venv and installs deps + your package
poetry run fasthello    # starts the server via entry point
# or:
poetry run uvicorn fasthello.app:app --reload
```
Open **http://127.0.0.1:8000/** → JSON 🥳  
Docs: **http://127.0.0.1:8000/docs**

Sanity check the module runner (needs `__main__.py`):
```bash
poetry run python -m fasthello
```

---

## 6) Build distributables (wheel + sdist)
```bash
poetry build
# dist/fasthello-0.1.0-py3-none-any.whl
# dist/fasthello-0.1.0.tar.gz
```

### Install what you built (any venv / system)
```bash
pip install dist/fasthello-0.1.0-py3-none-any.whl
# or:
pip install dist/fasthello-0.1.0.tar.gz
```

> 💡 pip prefers wheels when available (no build step). sdists need a build step first.

---

## 7) Quick wheel check (does it contain your code?)
```bash
python - <<'PY'
import zipfile
from pathlib import Path
whl = next(Path("dist").glob("fasthello-*-py3-none-any.whl"))
with zipfile.ZipFile(whl) as z:
    print(*[n for n in z.namelist() if n.startswith("fasthello/")], sep="\n")
PY
```
Expect to see:
```text
fasthello/__init__.py
fasthello/__main__.py
fasthello/app.py
```

> Windows PowerShell one‑liner:
```powershell
python -c "import zipfile,glob; w=glob.glob('dist/fasthello-*-py3-none-any.whl')[0]; z=zipfile.ZipFile(w); print('
'.join([n for n in z.namelist() if n.startswith('fasthello/')]))"
```

---

## 8) Optional: favicon & static mount
Add a favicon so `/favicon.ico` isn’t 404:

**Tree**
```
src/fasthello/static/favicon.ico
```

**`pyproject.toml`** (include package data)
```toml
# Poetry 1.8+ supports including non-code assets when building wheels.
# If this block doesn't work in your environment, you can alternatively
# use the older `include = [...]` array under [tool.poetry].
[tool.poetry.include]
"src/fasthello/static/*" = { format = "wheel" }
```

**`app.py` additions**
```python
from fastapi.responses import FileResponse
from starlette.staticfiles import StaticFiles
from pathlib import Path

pkg_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=pkg_dir / "static"), name="static")

@app.get("/favicon.ico")
def favicon():
    return FileResponse(pkg_dir / "static" / "favicon.ico")
```

Rebuild & reinstall:
```bash
poetry build
pip install -U dist/fasthello-0.1.0-py3-none-any.whl
```

---

## 9) EC2 / host & port (quick crib)
- Default is `127.0.0.1:8000` → local only.
- On EC2 (or Docker/LAN) bind all interfaces:
  ```bash
  APP_HOST=0.0.0.0 APP_PORT=8000 poetry run fasthello
  ```
- Ensure your **Security Group** allows the port.

---

## 🔁 Clean up

### Remove the Poetry project venv
```bash
poetry env list --full-path
poetry env remove --all
```

### Remove build artifacts
```bash
rm -rf dist build
```

### Uninstall your package from another venv (if installed there)
```bash
pip uninstall fasthello
```

### Remove the project folder (optional)
```bash
cd .. && rm -rf fasthello
```

### Uninstall Poetry itself (optional)
```bash
pipx uninstall poetry
```

---

## 🧠 pipx + Poetry + project venvs — how they relate
- **pipx** installs **Poetry** into its *own* isolated venv (global CLI).  
- **Poetry** creates a *per‑project* venv for your app/deps.  
- They **don’t share** site‑packages; commands only overlap via your PATH.

---

## 🛠 Troubleshooting (most common)

### 1) Wheel has only `.dist-info` (no `fasthello/`)
**Cause:** Missing `src/fasthello/__init__.py` → folder isn’t a package.  
**Fix:**
```bash
touch src/fasthello/__init__.py
poetry build
python - <<'PY'
import zipfile, glob
whl = sorted(glob.glob('dist/fasthello-*-py3-none-any.whl'))[-1]
with zipfile.ZipFile(whl) as z:
    print([n for n in z.namelist() if n.startswith('fasthello/')])
PY
```

### 2) `python -m fasthello` says “package cannot be directly executed”
**Cause:** Missing `src/fasthello/__main__.py`.  
**Fix:** Add the `__main__.py` file from step 4 and reinstall/rebuild.

### 3) Entry point exists but command fails to import
**Cause:** `packages = [...]` mis‑configured or wrong package path.  
**Fix:** Ensure `packages = [{ include = "fasthello", from = "src" }]` and
your code lives at `src/fasthello/`.
