# 🐍 Poetry + `src/` Layout — Common Errors & Fixes

## 1) Missing console script

**❌ Error (before)**
```bash
poetry run fasthello
# Command not found: fasthello
```

**✅ Fix**
```toml
[project.scripts]
fasthello = "fasthello.__main__:main"
```

**What it does**  
Tells Poetry to generate a CLI launcher named **`fasthello`** in the venv’s `bin/`.

After `poetry install` (or rebuilding/re-installing the wheel), you can run:
```bash
poetry run fasthello
```

---

## 2) Package not discovered with `src/` layout

**❌ Errors (typical symptoms before)**
```bash
poetry run python -m fasthello
# ModuleNotFoundError: No module named 'fasthello'
```
Or your wheel doesn’t contain your package:
```bash
poetry build
python -m zipfile -l dist/fasthello-0.1.0-py3-none-any.whl | grep fasthello
# (no files listed under fasthello/)
```

**✅ Fix**
```toml
[tool.poetry]
packages = [{ include = "fasthello", from = "src" }]
```

**What it does**  
Instructs Poetry to package `src/fasthello` as the distribution module.  
Ensures **`fasthello`** gets included in the wheel and is importable.

---

## 🔁 After adding both

Recreate/install so changes take effect:

```bash
poetry lock             # if prompted to refresh lock
poetry install          # installs deps + your project (creates the script)

# or:
poetry build
poetry run pip install --force-reinstall dist/fasthello-0.1.0-py3-none-any.whl
```

Verify:
```bash
poetry env info -p
ls "$(poetry env info -p)"/bin | grep fasthello   # script now exists
poetry run fasthello                               # starts Uvicorn
```

---

## 🤔 Why you must add these yourself

### Why `[project.scripts]` wasn’t there
- Scripts are **app-specific**. Poetry can’t guess you want a CLI named `fasthello` or which function to run.
- So the base file is minimal; you add:
  ```toml
  [project.scripts]
  fasthello = "fasthello.__main__:main"
  ```
  when (and only when) you want a console command.

### Why `packages = [{ include = "fasthello", from = "src" }]` wasn’t there
- The `src/` layout is **optional**; many projects use a flat layout (`fasthello/` at the repo root). Poetry doesn’t assume your layout.
- Declaring packages is **Poetry-specific** config, so it lives under **`[tool.poetry]`**, not `[project]` (PEP 621).

```toml
[tool.poetry]
packages = [{ include = "fasthello", from = "src" }]
```

### 🧰 Tip for next time
Start a project with the `src/` layout pre-wired:
```bash
poetry new --src fasthello
```
This creates `src/fasthello` and the proper package mapping. Then add your CLI via `[project.scripts]` when you need it.

---

## ⚡ TL;DR
The default `pyproject.toml` is intentionally minimal and layout-agnostic. You add:
- **`[project.scripts]`** → create your CLI command(s).
- **`[tool.poetry].packages`** → only if you use a **`src/` layout**.
