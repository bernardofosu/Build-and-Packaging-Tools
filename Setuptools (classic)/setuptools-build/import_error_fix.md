
# 🧰 FastAPI Wheel Import Error — Fix & Verification Guide (with Emojis)

## 🚨 Error (as seen in your shell)
```ini
Traceback (most recent call last):
  File "/path/to/.venv/bin/fasthello", line 5, in <module>
    from fasthello.__main__ import main
ModuleNotFoundError: No module named 'fasthello'
```
> **Cause (summary):** Your wheel was built **without the package code** because there’s **no `__init__.py`** in `src/fasthello/`. With the classic `packages = find:` discovery in `setup.cfg`, `setuptools` only treats a folder as a package if it contains `__init__.py`. So the wheel only has `.dist-info` (metadata) and no `fasthello/` package → the console script can’t import `fasthello`.

---

## ⚡ Fix it fast

### 1) ➕ Add `__init__.py`
```bash
touch src/fasthello/__init__.py
# (can be empty)
```

### 2) 🧼 Clean, ♻️ Rebuild, 📦 Reinstall
```bash
pip uninstall -y fasthello
rm -rf build dist *.egg-info src/*.egg-info
python -m build
pip install dist/fasthello-0.1.0-py3-none-any.whl
```

### 3) 🔍 Verify the wheel contains your package (optional)
```bash
python - <<'PY'
import zipfile
from pathlib import Path
whl = next(Path("dist").glob("fasthello-*-py3-none-any.whl"))
with zipfile.ZipFile(whl) as z:
    print(*[n for n in z.namelist() if n.startswith("fasthello/")], sep="\n")
PY
```

**You should see:**  
```
fasthello/__init__.py
fasthello/__main__.py
fasthello/app.py
```

### 4) 🧪 Smoke test
```bash
python -c "import fasthello, sys; print('import ok from', fasthello.__file__); print('py:', sys.executable)"
fasthello            # should start the server
# or:
python -m fasthello
```

---

## 🧠 Why this happened (quick)
- `packages = find:` (**your config**) → **requires** `__init__.py`.
- If you ever want to **omit** `__init__.py`, switch to namespace discovery:

```ini
[options]
package_dir = = src
packages = find_namespace:

[options.packages.find]
where = src
```

---

## 🔎 What the “peek inside wheel” command does (step by step)

### The command
```bash
python - <<'PY'
import zipfile
from pathlib import Path
whl = next(Path("dist").glob("fasthello-*-py3-none-any.whl"))
with zipfile.ZipFile(whl) as z:
    print(*[n for n in z.namelist() if n.startswith("fasthello/")], sep="\n")
PY
```

### Breakdown
1. **`python - <<'PY' ... PY`** → Bash *here-doc* feeding the Python script to `python` via stdin (works in Bash/Zsh; not in PowerShell).  
2. **`Path("dist").glob("fasthello-*-py3-none-any.whl")`** → Finds the built wheel.  
3. **`zipfile.ZipFile(whl)`** → Opens the wheel (a ZIP archive).  
4. **`z.namelist()`** → Lists files inside the wheel; we **filter** those starting with `fasthello/`.  
5. **`print(..., sep="\n")`** → Nicely prints one file path per line so you can confirm package files are present.

**Why use it?**  
- Quick check that the wheel actually **contains your code**, not just `.dist-info`.  
- Helps diagnose `ModuleNotFoundError: fasthello` after install.

---

## ⚠️ Common gotchas & safer variants

### 🔸 No matching wheel found → `StopIteration`
Safer Python snippet:
```python
from pathlib import Path
files = sorted(Path("dist").glob("fasthello-*-py3-none-any.whl"))
assert files, "No wheel found in dist/"
whl = files[-1]
```

### 🔸 On Windows PowerShell (here-doc doesn’t work)
Use one-liners instead:

**PowerShell + Python:**
```powershell
python -c "import zipfile,glob; w=glob.glob('dist/fasthello-*-py3-none-any.whl')[0]; z=zipfile.ZipFile(w); print('\n'.join([n for n in z.namelist() if n.startswith('fasthello/')]))"
```

**PowerShell + tar (wheels are zip files):**
```powershell
tar -tf dist\fasthello-0.1.0-py3-none-any.whl | Select-String '^fasthello/'
```

---

✅ That’s it! With `__init__.py` added, a clean rebuild, and the wheel verified, your console script will import and run correctly. 🚀
