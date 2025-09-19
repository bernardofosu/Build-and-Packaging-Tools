# ⚙️ Packaging Guide with **Setuptools** (Classic Approach)

---

## 0️⃣ Prereqs
```bash
pip install setuptools wheel
python --version
```

---

## 1️⃣ Project Layout
```
myapp/
├─ setup.py
├─ setup.cfg
├─ README.md
├─ LICENSE
├─ requirements.txt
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

## 2️⃣ Write `setup.py`
```python
from setuptools import setup, find_packages

setup(
    name="myapp",
    version="0.1.0",
    description="A packaged FastAPI app using Setuptools",
    author="Your Name",
    author_email="you@example.com",
    license="MIT",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    include_package_data=True,
    install_requires=[
        "fastapi>=0.115.0",
        "uvicorn[standard]>=0.30.0",
    ],
    extras_require={
        "dev": ["pytest", "black", "ruff"]
    },
    entry_points={
        "console_scripts": [
            "myapp=myapp.__main__:main",
        ],
    },
)
```

---

## 3️⃣ Optional: `setup.cfg` (metadata in config)
```ini
[metadata]
name = myapp
version = 0.1.0
description = A packaged FastAPI app using Setuptools
author = Your Name
author_email = you@example.com
license = MIT

[options]
packages = find:
package_dir =
    = src
include_package_data = True
install_requires =
    fastapi>=0.115.0
    uvicorn[standard]>=0.30.0

[options.extras_require]
dev =
    pytest
    black
    ruff

[options.packages.find]
where = src

[options.entry_points]
console_scripts =
    myapp = myapp.__main__:main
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

---

## 5️⃣ Requirements File (classic)
```bash
fastapi==0.115.0
uvicorn[standard]==0.30.0
pytest==8.0.0
black==24.0.0
ruff==0.5.0
```

Install all:
```bash
pip install -r requirements.txt
```

---

## 6️⃣ Build the Package
```bash
python setup.py sdist bdist_wheel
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
- Update version in `setup.py` or `setup.cfg`.  
- Rebuild:
```bash
python setup.py sdist bdist_wheel
```

---

## 9️⃣ Publish (PyPI)

Install Twine:
```bash
pip install twine
```

Upload:
```bash
twine upload dist/*
```

---

## 🔟 Packaging Tips
- 📖 Add `long_description=open("README.md").read()` in setup.py for PyPI page.  
- 📦 Include templates/static via `include_package_data=True` + `MANIFEST.in`.  
- ⚙️ Many legacy projects still use Setuptools → good for compatibility.  

---

## 🚀 Quick Cheat-Sheet
```bash
pip install setuptools wheel twine
python setup.py sdist bdist_wheel
twine upload dist/*
pip install dist/myapp-0.1.0-py3-none-any.whl
```
