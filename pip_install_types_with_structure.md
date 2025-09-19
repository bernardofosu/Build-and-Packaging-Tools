# 📦 Python Packaging: Wheel vs Editable Install (Full Structure)

------------------------------------------------------------------------

## 📂 site-packages Overview

Anything that ends up in `lib/python3.12/site-packages/` is treated as
an **installed package**.

Example from your install:

    site-packages/
    ├── fasthello/        👈 your installed package
    │   ├── __init__.py
    │   ├── __main__.py
    │   └── app.py
    ├── fasthello-0.1.0.dist-info/   👈 metadata (dependencies, version, entry points)

### ✅ This means:

-   Python knows `fasthello` is an importable module.\
-   Pip knows about it because of the `fasthello-0.1.0.dist-info`
    folder.

------------------------------------------------------------------------

## ⚙️ With Wheel Install

``` bash
pip install dist/fasthello-0.1.0-py3-none-any.whl
```

-   📦 The wheel is a **frozen snapshot** of your code.\
-   📂 Pip **unpacks** it into `site-packages/`.\
-   ✅ Works great for production or sharing.\
-   ❌ If you change your code in `src/fasthello/`, the installed one in
    `site-packages/` does **not** update automatically.\
-   🔄 You must **rebuild the wheel** (`python -m build`) and reinstall
    with pip.

### 🗂️ Directory Tree (Wheel Install)

    site-packages/
    ├── fasthello/
    │   ├── __init__.py
    │   ├── __main__.py
    │   └── app.py
    ├── fasthello-0.1.0.dist-info/
    │   ├── METADATA
    │   ├── RECORD
    │   ├── WHEEL
    │   └── entry_points.txt

------------------------------------------------------------------------

## 🛠️ With Editable Install

``` bash
pip install -e .
```

-   📂 Instead of copying, pip drops a **link (pointer)** in
    `site-packages/`.\
-   That pointer says: "Load this package from `src/fasthello/` on your
    disk."\
-   ✅ If you edit your source code, imports immediately reflect
    changes.\
-   ❌ Not suitable for shipping, because users would need your local
    folder.

### 🗂️ Directory Tree (Editable Install)

    site-packages/
    ├── fasthello.egg-info/   👈 metadata only
    │   ├── PKG-INFO
    │   ├── SOURCES.txt
    │   ├── dependency_links.txt
    │   └── top_level.txt
    ├── easy-install.pth or fasthello.pth   👈 pointer back to src/fasthello/

➡️ Notice: **no `fasthello/` folder here** --- instead, imports are
redirected to your local `src/fasthello/`.

------------------------------------------------------------------------

## ⚖️ Side-by-Side Comparison

  --------------------------------------------------------------------------------------
  Install Type                Where does Python run from?  What's in `site-packages/`?
  --------------------------- ---------------------------- -----------------------------
  `pip install dist/...whl`   ✅ A **copy** in             Full package files
                              site-packages                (`fasthello/__init__.py`,
                                                           etc.)

  `pip install -e .`          ✅ Your **source folder**    Just a pointer + `.egg-info`
                              (`src/fasthello/`)           metadata
  --------------------------------------------------------------------------------------

------------------------------------------------------------------------

## 🔄 Updates

-   **Wheel Install** → must **rebuild + reinstall** to see updates.\
-   **Editable Install** → updates in `src/fasthello/` show up
    instantly.

------------------------------------------------------------------------

## ✅ Best Practice

-   During **development** → use `pip install -e .` (edit & test
    instantly).\
-   For **distribution/production** → build a wheel and install it.

------------------------------------------------------------------------
