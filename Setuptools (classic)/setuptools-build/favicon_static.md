# 🖼️ Favicon 404 in FastAPI — Quick Fix (with Emojis)

That last line is just your browser asking for a favicon:

```
GET /favicon.ico ... 404 Not Found
```

Totally normal unless you ship one. You can ignore it or **add a tiny favicon + static mount**. Quick way:

---

## 🗂️ 1) Add a static folder
```
src/fasthello/static/favicon.ico
```

---

## 📦 2) Include it in the wheel (`setup.cfg`)
```ini
[options]
include_package_data = True

[options.package_data]
fasthello = 
    static/*            # include favicon in the package
```

---

## ⚙️ 3) Serve it in your app (`app.py`)
```python
from fastapi import FastAPI
from fastapi.responses import FileResponse
from starlette.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI()

pkg_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=pkg_dir / "static"), name="static")

@app.get("/favicon.ico")
def favicon():
    return FileResponse(pkg_dir / "static" / "favicon.ico")

@app.get("/")
def read_root():
    return {"hello": "world", "message": "This is my first FastAPI program!"}
```

---

## 🔁 4) Rebuild + reinstall
```bash
pip uninstall -y fasthello
rm -rf build dist *.egg-info src/*.egg-info
python -m build
pip install dist/fasthello-0.1.0-py3-none-any.whl
```

---

## 💡 Tips
- Your interactive docs: **http://127.0.0.1:8000/docs**
- To listen on your LAN/EC2:
  ```bash
  APP_HOST=0.0.0.0 APP_PORT=8000 fasthello
  ```
- Make the CLI available outside the venv:
  ```bash
  pipx install dist/fasthello-0.1.0-py3-none-any.whl
  ```
