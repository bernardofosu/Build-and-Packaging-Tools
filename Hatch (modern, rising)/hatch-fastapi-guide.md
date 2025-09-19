# 🐣 Packaging Guide with **Hatch** (Modern & Rising)

---

## 0️⃣ Prereqs
```bash
pip install hatch
hatch --version
```

---

## 1️⃣ Project Layout (src layout)
```
myapp/
├─ pyproject.toml
├─ README.md
├─ LICENSE
├─ src/
│  └─ myapp/
│     ├─ __init__.py
│     ├─ __main__.py        # optional: entrypoint for CLI
│     ├─ api.py             # FastAPI app
│     ├─ templates/         # if you ship HTML
│     └─ static/            # if you ship CSS/JS/images
└─ tests/
   └─ test_smoke.py
```

---

## 2️⃣ Initialize Hatch Project
From the project root:
```bash
hatch new myapp
```
👉 Creates `pyproject.toml` and starter structure.

---

## 3️⃣ Add Dependencies
Edit `pyproject.toml`:
```toml
[project]
name = "myapp"
version = "0.1.0"
description = "A packaged FastAPI app with Hatch"
readme = "README.md"
requires-python = ">=3.10"
license = "MIT"
authors = [{ name = "Your Name", email = "you@example.com" }]
dependencies = [
  "fastapi>=0.115.0",
  "uvicorn[standard]>=0.30.0"
]

[project.optional-dependencies]
dev = ["pytest", "black", "ruff"]

[project.scripts]
myapp = "myapp.__main__:main"

[tool.hatch.build.targets.wheel]
packages = ["src/myapp"]
```

---

## 4️⃣ Minimal App Code

**src/myapp/api.py**
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"hello": "world"}
```

**src/myapp/__main__.py**
```python
import uvicorn

def main():
    uvicorn.run("myapp.api:app", host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
```

👉 After install:
```bash
myapp
# or
python -m myapp
```
- Hatch: Default = package mode if `[tool.hatch.build]` exists.
---

## 5️⃣ Virtual Envs with Hatch
```bash
hatch env create
hatch env use default
hatch shell
```
- 🟢 Automatically creates & manages isolated environments.  
- 🔄 Switch envs easily: `hatch env use <env>`.

---

## 6️⃣ Build the Package
```bash
hatch build
```
Outputs:
```
dist/
  myapp-0.1.0-py3-none-any.whl
  myapp-0.1.0.tar.gz
```

---

## 7️⃣ Install Locally (test like a user)
```bash
pip install dist/myapp-0.1.0-py3-none-any.whl
myapp
```

---

## 8️⃣ Versioning & Updates
Bump versions:
```bash
hatch version patch   # 0.1.0 -> 0.1.1
hatch version minor   # 0.1.0 -> 0.2.0
hatch version major   # 0.1.0 -> 1.0.0
```
Rebuild:
```bash
hatch build
```

---

## 9️⃣ Publish (PyPI)
First configure token:
```bash
hatch config set publish.auth.pypi.token <YOUR_PYPI_TOKEN>
```
Publish:
```bash
hatch publish
```

---

## 🔟 Packaging Tips
- 📖 Add classifiers to `[project]` in pyproject.toml for metadata.  
- 📦 Use `[tool.hatch.build]` to include/exclude files.  
- 🧪 Use `hatch run pytest` for testing in managed env.  
- ⚡ Hatch supports **matrix testing**, **dynamic versions**, and plugins for CI/CD.  

---

## 🚀 Quick Cheat-Sheet
```bash
hatch new myapp
hatch build
hatch run pytest
hatch version patch
hatch publish
```
