# fasthello CLI packaging — quick diagnosis & fix (setuptools, src layout)

> **Main error in your case:** missing `__init__.py` (the package directory wasn’t recognized as a package).

You’re 95% there — the install worked, but the console script `fasthello` can’t import your package. Two common causes:

- the package wasn’t actually included in the wheel (src-layout misconfigured or missing `__init__.py`), or
- your console entry points to `fasthello.__main__:main`, but there’s no `__main__.py` in the package.

Your log also shows:

```
python -m fasthello
... 'fasthello' is a package and cannot be directly executed
```

—that specific message happens when the package doesn’t have `__main__.py`.

Below is a quick diagnosis + a known-good fix.

---

## 🔍 Diagnose in 30 seconds

```bash
# 1) See what files actually installed:
pip show -f fasthello

# Expect to see something like:
#   site-packages/fasthello/__init__.py
#   site-packages/fasthello/__main__.py   <-- MUST exist for `fasthello` CLI target
#   site-packages/fasthello/api.py
#   dist-info/...

# 2) Peek at the generated console script to confirm its target:
head -n 1 .venv/bin/fasthello  # on Windows: .venv\Scripts\fasthello
# It will import: from fasthello.__main__ import main
```

If `fasthello/__main__.py` is missing, or there is no `site-packages/fasthello/` folder at all, fix your packaging config.

---

## ✅ Known-good setuptools config (src layout)

**pyproject.toml**

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "fasthello"
version = "0.1.0"
description = "Demo FastAPI app packaged with setuptools"
requires-python = ">=3.10"
dependencies = [
  "fastapi>=0.112",
  "uvicorn>=0.30"
]

# This creates the CLI 'fasthello'
[project.scripts]
fasthello = "fasthello.__main__:main"

[tool.setuptools]
package-dir = {"" = "src"}     # <-- tell setuptools we use src/

[tool.setuptools.packages.find]
where = ["src"]                 # <-- and to find packages under src/
```

**Project tree**

```
fasthello/
├─ pyproject.toml
└─ src/
   └─ fasthello/
      ├─ __init__.py
      ├─ __main__.py      # <-- REQUIRED for your console script target
      └─ api.py
```

**src/fasthello/api.py**

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"hello": "world"}
```

**src/fasthello/__main__.py**

```python
import uvicorn

def main():
    # Import lazily to keep CLI startup snappy
    uvicorn.run("fasthello.api:app", host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
```

**src/fasthello/__init__.py**

```python
__all__ = []
__version__ = "0.1.0"
```

---

## 🔁 Rebuild & reinstall cleanly

```bash
pip uninstall -y fasthello
python -m build                      # creates dist/*.whl + *.tar.gz
pip install dist/fasthello-0.1.0-py3-none-any.whl

# Now these should work:
fasthello
python -m fasthello
```

---

## 🧠 Why it failed before

The entry point script tries `from fasthello.__main__ import main`.
If `__main__.py` isn’t in the installed package, you’ll get:

```
ModuleNotFoundError: No module named 'fasthello'
```

(or, if the package exists without `__main__`, `python -m fasthello` says it’s a package that can’t be executed.)

If you use a `src/` layout but don’t declare:

```toml
[tool.setuptools]
package-dir = {"" = "src"}
[tool.setuptools.packages.find]
where = ["src"]
```

setuptools won’t include your package at all → the wheel contains only `dist-info`, not your code.

**And in your specific case:** missing `__init__.py` means the directory isn’t a package → also excluded.

---

## 🧪 Quick sanity checks after build

```python
# List files inside the wheel
import zipfile, glob
whl = sorted(glob.glob("dist/*.whl"))[-1]
with zipfile.ZipFile(whl) as z:
    for f in z.namelist():
        if f.startswith("fasthello") or f.endswith(".dist-info/entry_points.txt"):
            print(f)
```

```python
# Show entry points pip installed
from importlib.metadata import distribution
d = distribution("fasthello")
print("\n".join(str(p) for p in d.files if "entry_points.txt" in str(p)))
print(d.read_text("entry_points.txt"))
```
