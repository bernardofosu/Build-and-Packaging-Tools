# 🌐 Which Tool Is More Used Now?

---

## 1️⃣ Poetry 🎵 (Most Popular for Web + PyPI)
- ✅ Widely adopted in **FastAPI/Django projects**.  
- ✅ Used in **AI/ML frameworks** (PyTorch/TensorFlow wrappers).  
- ✅ `poetry.lock` → reproducibility across Docker & CI/CD.  
- ✅ Handles dependency resolution + packaging + publishing all in one.  
- ✅ Large community, tutorials, GitHub templates → easier onboarding.  
- ⚠️ Slightly slower & heavier than Hatch, but stability > speed for most web apps.  

👉 **Best fit for you** since you’ll:  
- Package to **PyPI** 🐍  
- Deploy with **Docker/containers** 🐳  
- Need **reproducible builds** 🔒  

---

## 2️⃣ Hatch 🐣 (Rising, but less common)
- ✅ Super fast builds, great for **CI/CD pipelines**.  
- ✅ Matrix testing + plugins = advanced workflows.  
- ✅ Preferred in some **cutting-edge OSS libraries**.  
- ⚠️ Smaller adoption than Poetry → less beginner resources.  
- ⚠️ Not as widely integrated into tutorials/boilerplates yet.  

👉 **Good if** you want speed + modern workflows, but might feel “niche” compared to Poetry.  

---

## 3️⃣ Setuptools ⚙️ (Legacy, but still everywhere)
- ✅ Still powers **thousands of PyPI libraries**.  
- ✅ Safe if you’re making a library that must work everywhere.  
- ❌ No lockfile, no env manager, manual `requirements.txt`.  
- ❌ Extra boilerplate (`setup.py`, `setup.cfg`, `MANIFEST.in`).  
- ❌ Feels outdated for modern web/containers.  

👉 **Only use if** you’re forced by legacy requirements.  

---

# 🏆 Modern Choice for You
Since your focus is **web apps + containers + PyPI**, the industry trend is:

- 🎵 **Primary → Poetry** (most widely used now).  
- 🐣 **Secondary → Hatch** (rising, great for CI/CD heavy teams).  
- ⚙️ **Fallback → Setuptools** (for legacy compatibility).  

---

# 🚀 TL;DR
For you as a **Splunk/DevSecOps engineer building web/AI security apps**:  
👉 Use **Poetry** for main projects (clean, popular, PyPI-ready).  
👉 Export `requirements.txt` from Poetry for **Docker & deployments**.  
👉 Keep **Setuptools knowledge** for compatibility, but don’t start new projects with it.  

---

# 🐳 Do You Have to Build Before Dockerizing?

Short answer: **you don’t have to build first**.  
For Python web apps, you have **two common Docker patterns**:  

---

## 🅰️ “Source-in-Image” (no pre-build)
**When:** fast iteration, simple services, internal deploys.  
**Idea:** copy your source into the image and install deps there.  

**Poetry example (multi-stage):**
```dockerfile
# ---- deps layer
FROM python:3.12-slim AS deps
WORKDIR /app
RUN pip install --no-cache-dir poetry
COPY pyproject.toml poetry.lock* ./
RUN poetry export -f requirements.txt --output requirements.txt --without-hashes
RUN pip install --no-cache-dir -r requirements.txt

# ---- runtime
FROM python:3.12-slim
WORKDIR /app
RUN useradd -m appuser
COPY --from=deps /usr/local/lib/python3.12 /usr/local/lib/python3.12
COPY src/ ./src/
ENV PYTHONPATH=/app/src
USER appuser
CMD ["python", "-m", "uvicorn", "myapp.api:app", "--host", "0.0.0.0", "--port", "8000"]
```

✅ Pros:  
- Simple; great for dev speed.  
- No need to publish a wheel first.  

❌ Cons:  
- Image contains your source + build tools.  
- Slightly less reproducible.  

---

## 🅱️ “Build Artifact First” (wheel/sdist), then Dockerize
**When:** publishing to PyPI/TestPyPI, need reproducibility, or multiple services reuse same package.  

**Poetry example (multi-stage):**
```dockerfile
# ---- builder: produce wheel
FROM python:3.12-slim AS builder
WORKDIR /build
RUN pip install --no-cache-dir poetry
COPY pyproject.toml poetry.lock* README.md LICENSE ./
COPY src/ ./src/
RUN poetry build  # produces dist/myapp-*.whl

# ---- runtime: install only the wheel
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /build/dist/myapp-*.whl .
RUN pip install --no-cache-dir myapp-*.whl
USER nobody
CMD ["python", "-m", "uvicorn", "myapp.api:app", "--host", "0.0.0.0", "--port", "8000"]
```

✅ Pros:  
- Clean, small runtime image (no dev files).  
- Consistent rollback/roll-forward with versioned wheels.  
- Same artifact powers Docker, servers, CI.  

❌ Cons:  
- Slightly more setup.  
- Must bump versions when releasing.  

---

# 📝 Which Should You Choose?
- 🛠️ **Local/dev or internal deploys** → Pattern A (Source-in-Image).  
- 🚀 **Prod with CI/CD, PyPI releases, strict reproducibility** → Pattern B (Build Artifact First).  

---

# ⚡ Extra Pro Tips
- **.dockerignore**: keep images small & cache friendly  
  ```
  .venv
  __pycache__/
  .pytest_cache/
  .git
  *.pyc
  dist/
  ```
- **Pin deps**:  
  ```bash
  poetry export -f requirements.txt --output requirements.txt --without-hashes
  ```
- **Healthchecks**: add `/health` endpoint for Docker/K8s.  
- **Non-root user**: run as non-root in runtime.  
- **Multi-arch builds**:  
  ```bash
  docker buildx build --platform linux/amd64,linux/arm64 .
  ```

---

# 🎯 Final Takeaway
- ❌ You don’t *have to* build before dockerizing.  
- 🛠️ For **prod**: build a wheel & install in Docker (Pattern B).  
- ⚡ For **dev speed**: copy source & install in container (Pattern A).  
