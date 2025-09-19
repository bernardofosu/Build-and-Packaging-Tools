# 🐍 Python Packaging: **init**.py & CLI Entry Points

------------------------------------------------------------------------

## ❓ Why is `__init__.py` Empty?

Every Python package must have an `__init__.py` (unless you're using
**namespace packages**).\
It marks the folder (**fasthello/**) as a real Python package.

👉 You left it empty --- which is fine ✅.\
It just means *"this is a package, but no special initialization."*

------------------------------------------------------------------------

## 3️⃣ What Can Go Into `__init__.py`?

Depends on your design. Some common uses:

### a) 🔢 Versioning info

``` python
__version__ = "0.1.0"
```

Then users can do:

``` python
import fasthello
print(fasthello.__version__)
```

------------------------------------------------------------------------

### b) 📦 Convenience imports

Expose key functions/classes so users don't need to dive into
submodules.

Instead of:

``` python
from fasthello.app import app
```

You can write in `__init__.py`:

``` python
from .app import app
```

Now users can simply do:

``` python
from fasthello import app
```

------------------------------------------------------------------------

### c) ⚙️ Package-level setup

You could run code automatically when the package is imported (not
recommended unless necessary).

Example:

``` python
print("fasthello package loaded")
```

------------------------------------------------------------------------

### d) ✨ All exports

Define what's visible with `from fasthello import *`:

``` python
__all__ = ["app", "main"]
```

------------------------------------------------------------------------

## ⚖️ Rule of Thumb

-   Keep `__init__.py` **small and clean**.\
-   Use it mostly for:
    -   Metadata (like version).\
    -   Shortcuts (re-export functions/classes).\
-   Put heavy logic in separate modules (`app.py`, `__main__.py`).

👉 In your project:\
- **`__main__.py`** → for CLI entry (launch server).\
- **`__init__.py`** → can stay empty, or hold metadata like version and
convenient imports.

------------------------------------------------------------------------

## 🛠️ Refactored Example

### 📄 `src/fasthello/__init__.py`

``` python
from importlib.metadata import PackageNotFoundError, version

# Re-export the FastAPI app
from .app import app  # noqa: F401

# Single-source version
try:
    __version__ = version("fasthello")
except PackageNotFoundError:
    __version__ = "0.0.0"
```

Now users can:

``` python
from fasthello import app
import fasthello
print(fasthello.__version__)
```

------------------------------------------------------------------------

### 📄 `src/fasthello/__main__.py`

``` python
import os
import uvicorn
from . import app  # re-exported in __init__.py

def main():
    host = os.getenv("APP_HOST", "127.0.0.1")
    port = int(os.getenv("APP_PORT", "8000"))
    uvicorn.run(app, host=host, port=port)

if __name__ == "__main__":
    main()
```

------------------------------------------------------------------------

## 🔗 CLI via setup.cfg

``` ini
[options.entry_points]
console_scripts =
    fasthello = fasthello.__main__:main
```

-   `fasthello` → the **command users type in the terminal**.\
-   `fasthello.__main__` → the **Python module**
    (`src/fasthello/__main__.py`).\
-   `main` → the **function** inside that module.

So after installing your package:

``` bash
pip install .
fasthello
```

...it runs:

``` python
from fasthello.__main__ import main
main()
```

------------------------------------------------------------------------

## 📝 Rename the Command

If you change it to:

``` ini
console_scripts =
    helloapp = fasthello.__main__:main
```

then users will type:

``` bash
helloapp
```

instead of `fasthello`.

⚖️ **In short:**\
- Left side = CLI name for users.\
- Right side = Python function that executes when typed.

------------------------------------------------------------------------
