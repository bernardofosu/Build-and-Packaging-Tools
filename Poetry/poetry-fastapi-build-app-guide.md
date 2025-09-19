# 🎵 Poetry Packaging Guide (FastAPI Example)

---

## 0️⃣ Prereqs
```bash
pip install poetry
poetry --version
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

## 2️⃣ Initialize Poetry
From the project root:
```bash
poetry init
```
- Fill in prompts (name, version, description, license, authors, python >=3.10).  
- You can skip deps here and add later with `poetry add`.

---

## 3️⃣ Add Dependencies
```bash
poetry add fastapi uvicorn
poetry add --group dev pytest black ruff
```

- 🟢 Runtime deps → default group.  
- 🛠️ Dev deps → `--group dev`.  

---

## 4️⃣ Wire up `pyproject.toml`
```toml
[tool.poetry]
name = "myapp"
version = "0.1.0"
description = "A packaged FastAPI app"
authors = ["Your Name <you@example.com>"]
readme = "README.md"
license = "MIT"
packages = [{ include = "myapp", from = "src" }]

include = [
  { path = "src/myapp/templates/**", format = "wheel" },
  { path = "src/myapp/static/**",    format = "wheel" },
  "README.md",
  "LICENSE"
]

[tool.poetry.dependencies]
python = ">=3.10,<4.0"
fastapi = "^0.115.0"
uvicorn = { extras = ["standard"], version = "^0.30.0" }

[tool.poetry.group.dev.dependencies]
pytest = "^8.0.0"
black = "^24.0.0"
ruff = "^0.5.0"

[tool.poetry.scripts]
myapp = "myapp.__main__:main"
```

📝 **Notes**  
- `packages` → tells Poetry where your code lives.  
- `include` → ensures templates/static get packaged.  
- `scripts` → creates CLI command `myapp`.  

---

## 5️⃣ Minimal App Code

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

---

## 6️⃣ Build the Package
```bash
poetry build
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
pipx install dist/myapp-0.1.0-py3-none-any.whl
# or
python -m venv .venv && . .venv/bin/activate
pip install dist/myapp-0.1.0-py3-none-any.whl
myapp
```

---

## 8️⃣ Versioning & Updates
```bash
poetry version patch   # 0.1.0 -> 0.1.1
poetry version minor   # 0.1.0 -> 0.2.0
poetry version major   # 0.1.0 -> 1.0.0
poetry build
```

---

## 9️⃣ Publish (TestPyPI → PyPI)

**TestPyPI**
```bash
poetry config repositories.testpypi https://test.pypi.org/legacy/
poetry config pypi-token.testpypi <TOKEN>
poetry publish -r testpypi --build
```

Verify:
```bash
python -m venv .t && . .t/bin/activate
pip install -i https://test.pypi.org/simple/ myapp
myapp
```

**PyPI**
```bash
poetry config pypi-token.pypi <REAL_TOKEN>
poetry publish --build
```

---

## 🔟 Packaging Tips
- 📖 `readme = "README.md"` for PyPI description.  
- 🏷 Add classifiers (Python versions, license, etc.).  
- 📦 Exclude large files with `exclude = [...]`.  
- 📂 Use `importlib.resources` for templates/static.  
- ⚙️ CI/CD: `poetry install --no-root` for tests.  
- 🔒 Reproducibility: `poetry lock` + `poetry install`.  

---

## 🚀 Quick Cheat-Sheet
```bash
poetry init
poetry add fastapi uvicorn
poetry add --group dev pytest black ruff
poetry build
poetry publish --build
poetry version patch
```
