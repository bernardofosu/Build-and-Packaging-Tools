# 🚀 Why Build First in Production?

Building artifacts (wheels/sdists) **before Dockerizing** is the production-grade path.  
Here’s why 👇

---

## ✅ Benefits of Build-First in Prod

- 🔁 **Reproducible deploys** → same artifact everywhere (dev → staging → prod).  
- 📦 **Smaller, cleaner images** → no compilers, Poetry, or source tree in runtime.  
- ⏱ **Faster rollbacks** → deploy `myapp==X.Y.Z` wheel.  
- 🔒 **Better security** → tighter SBOM/CVE scanning; immutable supply chain.  
- ⚡ **Layer caching** → deps layer is stable; faster CI/CD.  
- 🏛 **Policy compliance** → aligns with most org/container hardening guides.  

---

## 🎵 Poetry: Production Docker (Artifact-First)

```dockerfile
# ---- builder: make the wheel
FROM python:3.12-slim AS builder
WORKDIR /build
RUN pip install --no-cache-dir poetry
COPY pyproject.toml poetry.lock* README.md LICENSE ./
COPY src/ ./src/
RUN poetry build  # -> dist/myapp-*.whl

# ---- runtime: install ONLY the wheel
FROM python:3.12-slim
WORKDIR /app
RUN useradd -m appuser
COPY --from=builder /build/dist/myapp-*.whl .
RUN pip install --no-cache-dir myapp-*.whl
USER appuser
CMD ["python", "-m", "uvicorn", "myapp.api:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## ⚙️ Setuptools: Production Docker (Artifact-First)

```dockerfile
# ---- builder
FROM python:3.12-slim AS builder
WORKDIR /build
COPY . .
RUN pip install --upgrade build && python -m build  # -> dist/*.whl

# ---- runtime
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /build/dist/*.whl .
RUN pip install --no-cache-dir ./*.whl
CMD ["python", "-m", "uvicorn", "myapp.api:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## ⚡ Minimal CI Outline (GitHub Actions)

```yaml
name: build-and-push
on: [push, workflow_dispatch]

jobs:
  docker:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: '3.12' }
      - run: pip install poetry
      - run: poetry build  # produce dist/*.whl
      - uses: docker/setup-buildx-action@v3
      - uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - uses: docker/build-push-action@v6
        with:
          context: .
          push: true
          tags: ghcr.io/ORG/APP:${{ github.sha }}
```

---

## 📝 Quick Checklist for Prod

- 🔢 Version bump (semver) → build wheel  
- 📝 Sign/check SBOM (optional)  
- 🐳 Docker build (runtime only)  
- 🔍 Scan → push → deploy  
- ❤️ Add a `/health` endpoint  
- 👤 Run as non-root  
- 📌 Pin Python base image digest  
- 📂 Use `.dockerignore` to keep images small  

---

✅ **So yes — build first is the production-grade path.**
