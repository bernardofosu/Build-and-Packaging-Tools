# 🧰 Using `pipx` to Keep Your Base Python Clean

`pipx` installs **Python CLI apps** into their **own isolated virtualenvs** and puts small *shims* on your PATH. That means no more polluting your global Python — perfect for tools like **Poetry, Pipenv, Hatch, Black, Ruff, uv, virtualenv**, etc.

---

## 🌟 Why `pipx`?

* 🧼 Keeps your **base Python clean** (each tool gets its own venv)
* 🔒 Safe upgrades/rollbacks per tool
* 🧪 Try tools temporarily with `pipx run`
* 🧭 Works great alongside project venvs (venv/Poetry/Hatch)

> Rule of thumb: **Use `pipx` for global CLI tools**. Use **Poetry/Hatch/Pipenv** for per‑project dependencies.

---

## 🧩 Install `pipx`

**Windows (PowerShell)**

```powershell
py -m pip install --user pipx
py -m pipx ensurepath
# restart shell after this
```

**macOS**

```bash
python3 -m pip install --user pipx
pipx ensurepath
```

**Linux**

```bash
python3 -m pip install --user pipx
pipx ensurepath
```

Verify:

```bash
pipx --version
```

> If `pipx` isn’t found after `ensurepath`, **close/reopen** your terminal.

---

## 📦 Install Core Tools with `pipx`

Install once, usable in every project:

```bash
pipx install poetry
pipx install pipenv
pipx install hatch
pipx install virtualenv
pipx install ruff
pipx install black
pipx install uv           # ultra‑fast installer/runner (optional, modern)
```

Upgrade later:

```bash
pipx upgrade poetry pipenv hatch virtualenv ruff black uv
# or everything:
pipx upgrade-all
```

List what you’ve installed:

```bash
pipx list
```

Uninstall a tool:

```bash
pipx uninstall hatch
```

### ▶️ Using the tools (examples)

* **Poetry**: `poetry env activate`, `poetry add fastapi`, `poetry install --no-root`
* **Pipenv**: `pipenv install`, `pipenv run uvicorn main:app --reload`
* **Hatch**: `hatch env create`, `hatch build`, `hatch run pytest`
* **virtualenv**: `virtualenv .venv && source .venv/bin/activate`
* **Ruff/Black**: `ruff check .`, `black .`

---

## ⚡ One‑off Runs (no install) — `npx` style

Try a tool/version without installing it permanently:

```bash
pipx run black --version
pipx run --spec black==24.10.0 black --check .
```

---

## 🧩 Plugins & Extras (Poetry example)

Install a plugin **into the Poetry pipx venv**:

```bash
pipx inject poetry poetry-plugin-shell
```

Remove something injected:

```bash
pipx inject --include-apps poetry --force ''
# (or recreate the tool venv: pipx reinstall poetry)
```

---

## 🔁 Migrate from Global Installs to `pipx`

1. Remove global installs:

```bash
python -m pip uninstall poetry pipenv hatch black ruff virtualenv -y
```

2. Reinstall via `pipx`:

```bash
pipx install poetry pipenv hatch black ruff virtualenv
```

---

## 🧠 How this fits your workflow

* **Legacy packaging** → `setuptools` still used inside projects; *do not* install it with `pipx` (it’s not a CLI).
* **Current** → manage apps with **Poetry**/**Pipenv**, but install those managers via **`pipx`**.
* **Future‑leaning** → consider **`uv`** via `pipx` for super fast installs & venv management.

---

## 🛠️ Troubleshooting

* ❌ `pipx: command not found` → run `pipx ensurepath` then restart shell.
* ❌ Tool not updating → `pipx upgrade <tool>` or `pipx reinstall <tool>`.
* 🛣️ Windows PATHs:

  * User scripts: `%USERPROFILE%\AppData\Roaming\Python\PythonXY\Scripts`
  * pipx shims: `%USERPROFILE%\.local\bin` (or `%USERPROFILE%\AppData\Local\Programs\Python\Scripts` depending on setup)

---

## ✅ TL;DR

* Install *CLI* tools with **`pipx`** (Poetry, Pipenv, Hatch, Black, Ruff, uv).
* Keep **project deps** inside **Poetry/Hatch/Pipenv/venv**.
* Use `pipx run` for one‑off commands, `pipx upgrade-all` to maintain.

Happy hacking with a **clean base Python**! 🧼🐍
