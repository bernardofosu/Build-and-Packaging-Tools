## VS Code extensions for working with pyproject.toml, Poetry/Hatch/Setuptools, and building FastAPI / Django / Flask / Streamlit apps.

TOML / pyproject.toml

Even Better TOML — tamasfe.even-better-toml (syntax, IntelliSense, validation ✅)

(Optional) Better TOML — bungcip.better-toml (lighter alternative)

Core Python (must-haves)

Python — ms-python.python (debugger, testing UI, environments)

Pylance — ms-python.vscode-pylance (fast IntelliSense/typing)

(Nice) Jupyter — ms-toolsai.jupyter (notebooks in VS Code)

Linting / Formatting / Imports

Ruff — charliermarsh.ruff (super-fast linter; can also format)

Black Formatter — ms-python.black-formatter (code formatting)

isort — ms-python.isort (imports sorting)

(Optional) Pylint — ms-python.pylint

(Optional) Flake8 — ms-python.flake8

Packaging / Build & Project helpers

You’ll mostly run Poetry/Hatch/Setuptools via the terminal, but these help:

Makefile Tools — ms-vscode.makefile-tools (handy for common tasks)

Task Explorer — spmeesseman.vscode-taskexplorer (click-to-run tasks)

YAML — redhat.vscode-yaml (CI/CD configs, GitHub Actions)

GitHub Actions — GitHub.vscode-github-actions

(There are various “Poetry” sidebar extensions in the marketplace, but they’re optional and not required—Poetry CLI is the reliable path.)

Web frameworks

FastAPI / OpenAPI

OpenAPI (Swagger) Editor — 42Crunch.vscode-openapi

REST Client — humao.rest-client (or) Thunder Client — rangav.vscode-thunder-client (test your APIs)

Django

Django — batisteo.vscode-django (snippets, template syntax, manage.py helpers)

Jinja — wholroyd.jinja (for Django/Flask templates too)

Flask

(Use Python + Jinja above; Flask works great with those)

Streamlit

You can use Python extension + Streamlit CLI (streamlit run app.py).
(Optional marketplace extensions exist, but the core Python tools are enough.)

Containers & DevOps

Docker — ms-azuretools.vscode-docker (build, run, compose)

(Nice) Markdown All in One — yzhang.markdown-all-in-one (docs/READMEs)

(Nice) EditorConfig — EditorConfig.EditorConfig (consistent formatting across editors)

One-shot CLI install

Paste this into a terminal (install only what you want):
```sh
code --install-extension tamasfe.even-better-toml \
 && code --install-extension ms-python.python \
 && code --install-extension ms-python.vscode-pylance \
 && code --install-extension ms-toolsai.jupyter \
 && code --install-extension charliermarsh.ruff \
 && code --install-extension ms-python.black-formatter \
 && code --install-extension ms-python.isort \
 && code --install-extension 42Crunch.vscode-openapi \
 && code --install-extension humao.rest-client \
 && code --install-extension rangav.vscode-thunder-client \
 && code --install-extension batisteo.vscode-django \
 && code --install-extension wholroyd.jinja \
 && code --install-extension ms-azuretools.vscode-docker \
 && code --install-extension redhat.vscode-yaml \
 && code --install-extension GitHub.vscode-github-actions \
 && code --install-extension ms-vscode.makefile-tools \
 && code --install-extension spmeesseman.vscode-taskexplorer \
 && code --install-extension yzhang.markdown-all-in-one \
 && code --install-extension EditorConfig.EditorConfig
 ```