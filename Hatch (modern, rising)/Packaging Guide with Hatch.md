# 🐣 Packaging Guide with **Hatch** (Modern & Rising)

---

## 0️⃣ Prereqs
```bash
pip install hatch
hatch --version
👉 Install Hatch globally, check version.

1️⃣ Project Layout (src layout)
php
Copy code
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
👉 The src layout is recommended for Python packaging (your package lives under src/myapp).

📂 pyproject.toml = project config

📖 README.md = required for PyPI

🐍 src/myapp/__main__.py = allows running with python -m myapp or CLI

🧪 tests/ = test folder

2️⃣ Initialize Hatch Project
bash
Copy code
hatch new myapp
👉 Scaffolds a project with default pyproject.toml + structure.

3️⃣ Add Dependencies
toml
Copy code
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
👉 Key points:

📦 Dependencies (fastapi, uvicorn)

🎯 [project.scripts] defines a CLI command (myapp)

⚙️ [tool.hatch.build] = package config (says “build from src/myapp”)

4️⃣ Minimal App Code
src/myapp/api.py

python
Copy code
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"hello": "world"}
src/myapp/main.py

python
Copy code
import uvicorn

def main():
    uvicorn.run("myapp.api:app", host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
👉 You can now run:

bash
Copy code
myapp
# or
python -m myapp
5️⃣ Virtual Envs with Hatch
bash
Copy code
hatch env create
hatch env use default
hatch shell
🟢 Automatically creates & manages isolated environments

🔄 Switch envs easily with hatch env use <env>

6️⃣ Build the Package
bash
Copy code
hatch build
📦 Outputs:

pgsql
Copy code
dist/
  myapp-0.1.0-py3-none-any.whl
  myapp-0.1.0.tar.gz
7️⃣ Install Locally (test like a user)
bash
Copy code
pip install dist/myapp-0.1.0-py3-none-any.whl
myapp
👉 Test that your package installs and runs.

8️⃣ Versioning & Updates
bash
Copy code
hatch version patch   # 0.1.0 -> 0.1.1
hatch version minor   # 0.1.0 -> 0.2.0
hatch version major   # 0.1.0 -> 1.0.0
hatch build
🔄 Hatch can bump versions and rebuild automatically.

9️⃣ Publish (PyPI)
First configure token:

bash
Copy code
hatch config set publish.auth.pypi.token <YOUR_PYPI_TOKEN>
Then publish:

bash
Copy code
hatch publish
👉 Configure auth once, then publish directly.

🔟 Packaging Tips
📖 Add classifiers to [project] in pyproject.toml for metadata

📦 Use [tool.hatch.build] to include/exclude files

🧪 Run tests with hatch run pytest

⚡ Hatch supports matrix testing, dynamic versions, and CI/CD plugins

🚀 Quick Cheat-Sheet
bash
Copy code
hatch new myapp
hatch build
hatch run pytest
hatch version patch
hatch publish
👉 5-command workflow for most projects.

✅ This guide teaches: setup → dependencies → code → envs → build → publish.