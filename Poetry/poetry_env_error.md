# 🎶 Poetry 2.x Environment Management Cheat Sheet

------------------------------------------------------------------------

## 🔹 Old vs New

### ❌ Old (Poetry \<2.0)

``` bash
poetry shell
```

-   Directly spawned a subshell inside the project's virtual
    environment.

------------------------------------------------------------------------

### ✅ New (Poetry 2.0+)

-   `poetry shell` is **not included by default**.\
-   You now have **two choices**:

1️⃣ **Recommended:**

``` bash
poetry env activate
```

-   Activates the Poetry-managed venv.\
-   Use `deactivate` to exit.

2️⃣ **Bring back the old behavior:**

``` bash
poetry self add poetry-plugin-shell
poetry shell
```

-   Restores the classic `poetry shell` command.

------------------------------------------------------------------------

## 🔎 Useful Commands

``` bash
poetry env list           # show known environments
poetry env info           # show current env details
poetry env use python3.12 # set a specific Python version
poetry env remove <path>  # remove a virtual environment
```

------------------------------------------------------------------------

## 🛠️ Best Practices

-   Stick with `poetry env activate` if you want to follow Poetry 2.x
    defaults.\
-   Add the `poetry-plugin-shell` if you prefer the old shortcut.\
-   Use `poetry run <cmd>` to run commands without fully activating the
    venv.

Example:

``` bash
poetry run python main.py
poetry run pytest
```

------------------------------------------------------------------------

# ✅ TL;DR

-   🆕 Poetry 2.x dropped `poetry shell` by default.\
-   Use `poetry env activate` (recommended) OR add
    `poetry-plugin-shell`.\
-   Manage envs with `poetry env list/info/use/remove`.
