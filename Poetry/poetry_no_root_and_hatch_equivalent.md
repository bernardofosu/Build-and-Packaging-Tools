# 🔎 Meaning of `--no-root` (Poetry) & Hatch Equivalent  

---

## 🐍 Poetry

By default, when you run:

```bash
poetry install
```

Poetry does two things:

1) 📥 Installs all dependencies from `pyproject.toml` / `poetry.lock`.  
2) 📦 Installs **your current project** itself as a package (the “root” package).

### 📌 Example

If your `pyproject.toml` says:

```toml
[tool.poetry]
name = "coding-practice"
version = "0.1.0"
```

Then Poetry tries to install a package named `coding-practice`, so you can:

```python
import coding_practice
```

✅ This is useful if you’re building a **library** to publish on PyPI.

---

## ⚡ What `--no-root` Does

```bash
poetry install --no-root
```

👉 **Skips installing your project** as a package.

- ✅ Installs **dependencies only** (e.g., FastAPI, Uvicorn).  
- ❌ Does **not** install your project (so no `import coding_practice`).

### 🧭 When to Use It

- 🧑‍💻 Learning / app projects (FastAPI, Django, etc.)  
- ⚡ Quick setups where you only need dependencies  
- 🔄 CI/CD pipelines that don’t require packaging the app itself

### ✅ TL;DR (Poetry)

- 📦 `poetry install` → installs **deps + your project** as a package.  
- 🗑️ `poetry install --no-root` → installs **deps only**, **skips packaging**.  
- 👉 For app-style projects (not libraries), `--no-root` is often ideal.

---

## 🐣 Hatch (Equivalent Concept)

Hatch is **package-first** by design, but:

- 📦 If `[tool.hatch.build]` exists → Hatch assumes **package mode**.  
- 🗑️ If **no build config** → it behaves like Poetry’s **`--no-root`** automatically (installs dependencies for an env, but doesn’t try to build/install a root package).

### 📌 Example: Dependency-Only (FastAPI app)

```toml
[project]
name = "my-fastapi-app"
version = "0.1.0"
dependencies = [
  "fastapi",
  "uvicorn",
]
# ✅ No [tool.hatch.build] section
```

Run:

```bash
hatch env create
hatch run uvicorn main:app --reload
```

👉 Installs just **dependencies**, no “root project” installed as a package.

### 📌 Example: Package Mode (Library)

```toml
[project]
name = "my-library"
version = "0.1.0"

[tool.hatch.build.targets.wheel]
packages = ["src/my_library"]
```

Run:

```bash
hatch build
```

👉 Builds/installs **`my-library`** itself as a package (similar to Poetry in package mode).

---

## 📊 Final Comparison

| Tool    | Default Mode                                  | Dependency-Only Mode                       | Package Mode                                |
|---------|-----------------------------------------------|--------------------------------------------|---------------------------------------------|
| Poetry  | 📦 Package mode (tries to install your project) | 🗑️ `poetry install --no-root`               | ✅ `poetry install` (and `poetry build` if needed) |
| Hatch   | 📦 If `[tool.hatch.build]` exists → package    | 🗑️ Omit `[tool.hatch.build]` (acts like no-root) | ✅ Define `[tool.hatch.build]` + `packages` and `hatch build` |

---

## ✅ TL;DR

- **Poetry** → use `--no-root` (or set package mode off) if you only want **dependencies**.  
- **Hatch** → **skips root install by default** unless you define a build section, in which case it becomes **package mode**.

---

_Optionally want a diagram (📊) that visualizes: “Poetry install → deps + root” vs “Poetry install --no-root → deps only” vs “Hatch with/without build section”? I can add it._
