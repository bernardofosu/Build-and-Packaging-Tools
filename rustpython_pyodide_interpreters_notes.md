# 🦀 RustPython vs 🐍 Pyodide — State & When to Use (2025)

## 🦀 RustPython (Rust-based Python interpreter)

**What it is:** A Python 3 interpreter implemented in **Rust** (not CPython). It can be **embedded** in Rust apps and compiled to **WASI/WebAssembly**. _(Source: project README / GitHub)_

### 📈 Current state
- **Actively developed** (frequent tags/updates through **Aug 2025**). _(GitHub)_  
- Tracks recent CPython stdlib/files (repo headline references **CPython ≥ 3.13**). _(GitHub)_  
- Can be compiled to **WASI/WebAssembly**; has an **experimental JIT** feature. _(GitHub)_  
- **Not yet fully production-ready**; maintainers call this out in the README. _(GitHub)_

### ✅ Good for
- Embedding a Python-like runtime inside **Rust** software.
- Running Python-ish code in **WASM/WASI** without bundling CPython.

### ⚠️ Gotchas
- **Incomplete CPython compatibility**; treat as evolving rather than a drop‑in replacement. _(GitHub)_

---

## 🐍 Pyodide (Python → WebAssembly, runs in the browser/Node)

**What it is:** **CPython itself** compiled to **WebAssembly via Emscripten** — a “real Python” distribution for the **browser** and **Node.js**, with a **JavaScript↔Python** bridge. _(Source: Pyodide docs)_

### 📈 Current state
- Latest stable docs show **v0.28.x**; **0.28.0 (Jul 4, 2025)** upgraded to **Python 3.13.2**. _(Pyodide)_  
- Official docs: “port of **CPython** to **WebAssembly/Emscripten**”; supports many packages (**NumPy, Pandas, SciPy, scikit‑learn**, etc.). _(Pyodide)_  
- **Performance:** typically **3–5× slower** than native CPython right now. _(Pyodide)_  
- **Limitations:** no **threading/multiprocessing** in the browser; event‑loop quirks and platform caveats documented.  
- Ecosystem note: CPython’s **WebAssembly support** continues to improve (Tier‑3 for 3.14 discussed), which benefits Pyodide over time. _(Core dev notes)_

### ✅ Good for
- Running **real Python + scientific stack in the browser** (demos, notebooks, client‑side ML/visualization).
- Shipping **interactive docs** and toys **without a backend**.

### ⚠️ Gotchas
- **Slower** than native; **no threads**; some system‑level modules aren’t available in the web sandbox. _(Pyodide)_

---

## 🔍 Quick comparison

| Topic | RustPython | Pyodide |
|---|---|---|
| **Engine** | New interpreter in **Rust** | **CPython** compiled to **WASM** |
| **Where it shines** | Embedding in **Rust**, **WASI** toys | **Browser/Node** Python, data science in the client |
| **Python version target** | Tracks **3.13** stdlib; not fully CPython‑compatible | **CPython 3.13.2** in **0.28.x** |
| **Production readiness** | **Experimental**, not fully prod‑ready | **Mature for web use**, with known limits |
| **Threads** | Depends on host; WASI builds single‑thread | **No threads/multiprocessing** in browser |
| **Perf vs native CPython** | Varies; parity long‑term goal | Typically **3–5× slower** than native |

_Sources: RustPython README/tags; Pyodide docs, roadmap, and changelog._

---

## 🧭 Which should you pick?

- Want **Python in the browser** with real CPython + **NumPy/Pandas**? → **Pyodide**. _(Pyodide)_  
- Want to **embed** a Python‑like runtime in a **Rust** program or experiment with a Rust VM? → **RustPython** *(with caveats)*. _(GitHub)_

---

## 🖥️ For backend web apps: do I need a special interpreter?

**Short answer:** For backend web apps, **CPython is exactly what you want** — and it’s what almost every **FastAPI/Django/Flask** project runs in production.

### ✅ Why CPython is the default
- **Compatibility:** Frameworks, ASGI servers (**Uvicorn/Hypercorn**), and most libs/extensions are built and tested on CPython first.  
- **Ops simplicity:** Official Docker images (`python:3.12-slim`), platform packages, and docs all assume CPython.  
- **Performance is fine for web:** Most apps are I/O‑bound; **CPython + Uvicorn[standard] + uvloop** (on Linux) is plenty fast.

### 🧪 When to consider alternatives
- **PyPy (JIT):** can speed up **pure‑Python, CPU‑bound** code. Trade‑offs: some C‑extension wheels may not work; **uvloop** isn’t available.  
- **GraalPy/Pyston:** niche/evolving; only if you have a **JVM/GraalVM** reason and you’ve tested the stack.  
- **RustPython:** experimental; **not** a drop‑in for prod web backends.  
- **Pyodide:** **browser/Node** only; great for client‑side demos/notebooks, not servers.

### 🧩 Practical recommendation
- Pick **CPython 3.12** (or the latest your deps support).  
- For FastAPI:  
  ```bash
  pip install "uvicorn[standard]"
  ```  
  (Pulls in `uvloop` on Unix.)  
- In Docker: use `python:3.12-slim` (or your org’s preferred base variant).

### ✅ Decision checklist
- Need max ecosystem compatibility? → **CPython** ✅  
- Pure‑Python hot loop (CPU‑bound) with no native deps? → try **PyPy** (measure!).  
- Need Python **in the browser**? → **Pyodide** (frontend), **not** backend.  
- Curious about a Rust VM? → **RustPython** (R&D only).

---

*Last updated: 2025‑09‑18.*
