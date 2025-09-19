# 📦 Python Packages, `__init__.py`, and Error Handling

------------------------------------------------------------------------

## 📂 Organizing Sub-Packages

Example structure:

    mypkg/
    ├── __init__.py
    ├── core/
    │   ├── __init__.py
    │   └── engine.py   (class Engine)
    ├── models/
    │   ├── __init__.py
    │   └── user.py     (class User)
    ├── utils/
    │   ├── __init__.py
    │   └── tools.py    (def helper())
    └── api/
        ├── __init__.py
        └── app.py      (FastAPI app)

### 🔹 Internal structure

-   `engine.py` → `class Engine`\
-   `user.py` → `class User`\
-   `tools.py` → `def helper()`\
-   `app.py` → `app = FastAPI()`

So the real locations are:\
- `mypkg.core.engine.Engine`\
- `mypkg.models.user.User`\
- `mypkg.utils.tools.helper`\
- `mypkg.api.app.app`

### 🔹 Public API (`__init__.py`)

If you want users to import simply:

``` python
from mypkg import Engine, User, helper, app
```

Top-level `__init__.py`:

``` python
from .core.engine import Engine
from .models.user import User
from .utils.tools import helper
from .api.app import app

__all__ = ["Engine", "User", "helper", "app"]
```

✅ Result: users see a **clean interface**, while code stays organized
internally.

------------------------------------------------------------------------

## 📂 Subpackage `__init__.py`

Each subpackage can also define its own public API.

Example `core/__init__.py`:

``` python
from .engine import Engine
from .task import Task

__all__ = ["Engine", "Task"]
```

Now users can:

``` python
from mypkg.core import Engine, Task
```

⚖️ Rule of Thumb:\
- Subpackage `__init__.py` → local API for that folder.\
- Top-level `__init__.py` → global API for the whole package.

------------------------------------------------------------------------

## 🆕 Namespace Packages (PEP 420)

-   Python ≥3.3 doesn't require `__init__.py`.\
-   Without it, a folder is still a package (namespace package).

But:\
- ❌ Can't run initialization code.\
- ❌ Can't define `__all__`.\
- ❌ Can't expose a clean top-level API.

✅ Best practice: **still use `__init__.py`** for professional projects.

------------------------------------------------------------------------

## 🛡️ Error Handling with `try ... except`

Example in `__init__.py`:

``` python
from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("fasthello")
except PackageNotFoundError:
    __version__ = "0.0.0"
```

### 🔎 What it does:

-   `try` → attempt to read the installed package version.\
-   `except` → if not installed, catch the error and set a safe fallback
    (`"0.0.0"`).

### ✅ Benefits:

-   Works when installed from a wheel → gets real version.\
-   Works in editable mode / from source → uses fallback.\
-   Prevents crashes (`PackageNotFoundError`).

⚖️ Summary:\
- `try` = *attempt a risky operation*.\
- `except` = *handle failure gracefully instead of crashing*.

------------------------------------------------------------------------
