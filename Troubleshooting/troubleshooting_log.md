# 🛠️ Today's Troubleshooting Log --- Errors, Causes, Fixes (with Emojis)

A compact checklist of everything we hit today: the **error**, the
**cause**, and the **fix** (plus prevention tips).

------------------------------------------------------------------------

## 1) Pipenv: `lock -r` / `--requirements` not found

**Error**

``` text
Usage: pipenv lock [OPTIONS]
Error: No such option: --requirements
Error: No such option: -r
```

**Cause**: New Pipenv removed the old flags.\
**Fix**

``` bash
pipenv requirements > requirements.txt                 # prod only
pipenv requirements --dev > requirements-dev.txt       # prod + dev
```

**Prevent**: Use `pipenv requirements` on modern Pipenv.

------------------------------------------------------------------------

## 2) Empty `requirements.txt` after wrong export

**Symptom**: File created but empty.\
**Cause**: Unsupported command used.\
**Fix**: Use `pipenv requirements` (or `pip freeze` inside the venv).

------------------------------------------------------------------------

## 3) Pipenv refused to nest shells

**Error**

``` text
Shell already activated. New shell not activated to avoid nested environments.
```

**Cause**: You were already inside another Pipenv shell.\
**Fix**

``` powershell
exit
cd path\to\project
pipenv shell
# or run one-off:
pipenv run <command>
```

**Prevent**: Don't nest shells; prefer `pipenv run` for quick tasks.

------------------------------------------------------------------------

## 4) Poetry 2.x: `poetry shell` missing

**Error**

``` text
Since Poetry (2.0.0), the shell command is not installed by default.
```

**Cause**: Poetry 2.x no longer ships `poetry shell` by default.\
**Fix (choose one)**

``` bash
poetry env activate                      # ✅ modern way
# or bring back old behavior:
poetry self add poetry-plugin-shell      # then: poetry shell
```

**Prevent**: Prefer `poetry env activate`.

------------------------------------------------------------------------

## 5) Poetry: `poetry add fastapi` failed (no pyproject)

**Error**

``` text
Poetry could not find a pyproject.toml file...
```

**Cause**: In Poetry 2.x, `poetry add` won't auto-create
`pyproject.toml`.\
**Fix**

``` bash
poetry init
poetry add fastapi uvicorn
```

**Prevent**: Always `poetry init` (or `poetry new`) first.

------------------------------------------------------------------------

## 6) Poetry init: invalid project name

**Error**

``` text
project.name must match ^([a-zA-Z\d]|[a-zA-Z\d][\w.-]*[a-zA-Z\d])$
```

**Cause**: Name started with a digit and contained spaces.\
**Fix**: Use a valid name, e.g. `fastapi-crush-course` or
`run_first_fastapi_program`.\
**Prevent**: Only letters/numbers/`_`/`-`/`.`; no spaces; don't start
with a digit.

------------------------------------------------------------------------

## 7) Poetry: `poetry env activate` in wrong folder

**Error**

``` text
Poetry could not find a pyproject.toml file in <folder> or its parents
```

**Cause**: Not in a Poetry project.\
**Fix**

``` bash
cd path\to\project\with\pyproject.toml
poetry install
poetry env activate
# or create one:
poetry init && poetry install
```

------------------------------------------------------------------------

## 8) PowerShell: `curl -sSL` failed

**Error**

``` text
Invoke-WebRequest : A parameter cannot be found that matches parameter name 'sSL'.
```

**Cause**: In PowerShell, `curl` is an alias to `Invoke-WebRequest` (no
`-sSL`).\
**Fix (PowerShell-safe)**

``` powershell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

**Prevent**: Use PowerShell-native syntax (or run `curl` in WSL/Git
Bash).

------------------------------------------------------------------------

## 9) `poetry` not recognized after install

**Error**

``` text
poetry : The term 'poetry' is not recognized...
```

**Cause**: Poetry's Scripts folder not on PATH in current session.\
**Fix (permanent + refresh)**

``` powershell
[Environment]::SetEnvironmentVariable(
  "Path",
  [Environment]::GetEnvironmentVariable("Path","User") + ";$env:APPDATA\Python\Scripts",
  "User"
)
# refresh without reopening:
$env:Path = [Environment]::GetEnvironmentVariable("Path","User") + ';' + `
            [Environment]::GetEnvironmentVariable("Path","Machine")
poetry --version
```

**Quick temp (current window)**

``` powershell
$env:Path += ";$env:APPDATA\Python\Scripts"
```

**Prevent**: Add to PATH once; open a new shell afterwards.

------------------------------------------------------------------------

## 10) PowerShell path invocation issues

**Errors**: *Unexpected token*, *file not found*, etc.\
**Cause**: Missing call-operator/quotes, or Poetry not installed at that
path.\
**Fix**

``` powershell
& "$env:APPDATA\Python\Scripts\poetry.exe" --version
# or (pip-installed):
py -m poetry --version
```

**Prevent**: Use `& "full\path\to\exe"`; verify with `where.exe poetry`
/ `Get-Command poetry -All`.

------------------------------------------------------------------------

## 11) Deleting `pyproject.toml` didn't deactivate venv

**Observation**: You stayed in the venv.\
**Cause**: Venv is independent of the file.\
**Fix**

``` bash
deactivate          # for 'poetry env activate'
# or
exit / Ctrl+D       # for 'poetry shell' (plugin)
```

To remove env: - In-project: delete `.venv/` - Central: locate path
(`python -c "import sys; print(sys.prefix)"`) and delete\
- Or let Poetry remove it (before deleting toml):

``` bash
poetry env list --full-path
poetry env remove --all
```

------------------------------------------------------------------------

## 12) Uvicorn reload warnings (not an error)

**Logs**

``` text
WatchFiles detected changes in 'main.py'. Reloading...
```

**Explanation**: `--reload` is working as expected during development.

------------------------------------------------------------------------

## 📌 Bonus: File roles (analogy)

-   **`pyproject.toml`** = `package.json` / `Pipfile` (declared deps &
    metadata).\
-   **`poetry.lock`** = `package-lock.json` / `Pipfile.lock` (exact
    pinned versions).

------------------------------------------------------------------------

### ✅ Quick Health Checks

``` powershell
poetry --version
poetry env info
pipenv --version
pipenv requirements
```
