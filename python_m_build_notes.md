# 🐍 Understanding `python -m build`

------------------------------------------------------------------------

## 1️⃣ What is **PEP 517-compliant, lightweight frontend**?

-   📝 **PEP 517**: defines a standard interface between *build
    frontends* (like `python -m build`) and *build backends* (like
    `setuptools`, `hatchling`, `poetry-core`, `flit_core`).\
-   🖥 **Frontend**: the CLI you run (`python -m build`).\
-   ⚙️ **Backend**: the actual tool that builds
    (`setuptools.build_meta`, `poetry.core.masonry.api`, etc.).

👉 The build frontend: 1. Reads `pyproject.toml → [build-system]`.\
- `requires`: build dependencies (PEP 518).\
- `build-backend`: which backend to use.\
2. Creates isolated build environments for deps.\
3. Calls standardized PEP 517 hooks to produce:\
- 📦 Wheel → `dist/mypkg-0.1.0-py3-none-any.whl`\
- 📦 Source → `dist/mypkg-0.1.0.tar.gz`

✅ **Why it's nice**\
- 🔄 Backend-agnostic: works with setuptools, Hatch, Poetry, Flit, etc.\
- 🧼 Clean builds: isolated from dev env.\
- ⏱ Simple: `python -m build` builds both wheel + sdist (add `--wheel`
or `--sdist` for one).

------------------------------------------------------------------------

## 2️⃣ What does `-m` mean?

-   `-m` = **run a module as a script**.\
-   Python looks up the module on `sys.path` and runs its `__main__.py`.

Example:

``` bash
python -m pip install requests
```

runs the `pip` module's `__main__.py`.

👉 Why use `-m`?\
- ✅ Ensures you use the same interpreter you invoked (no PATH
confusion).\
- ✅ Works even if the tool's script isn't on your PATH.\
- ✅ Best practice for Python tools installed as modules.

------------------------------------------------------------------------

## 3️⃣ `python -m build`

-   Runs the `build` module (PEP 517 frontend).\
-   Flow:
    1.  🕵️ Reads `pyproject.toml`.\
    2.  🔧 Calls backend (`setuptools`, `poetry-core`, etc.).\
    3.  📦 Creates `dist/` with:
        -   `mypkg-0.1.0.tar.gz` (sdist)\
        -   `mypkg-0.1.0-py3-none-any.whl` (wheel)

------------------------------------------------------------------------

## 4️⃣ Handy Examples

``` bash
python -m build                 # build wheel + sdist via backend  
python -m build --wheel         # only wheel  
python -m build --sdist         # only sdist  

python -m pip install -e .      # use pip tied to this interpreter  
python -m venv .venv            # create a virtual environment  
python -m http.server 8000      # tiny static web server  
python -m fasthello             # run fasthello/__main__.py if present  
```

------------------------------------------------------------------------

# ✅ TL;DR

-   **Frontend** = user-facing CLI (`python -m build`).\
-   **Backend** = actual builder (`setuptools`, `hatchling`,
    `poetry-core`, etc.).\
-   **`-m`** = run a module as a program with the active interpreter.\
-   **Result** = 📦 wheels + 📦 sdists in `dist/`.
