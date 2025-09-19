# src/fasthello/__init__.py
from importlib.metadata import PackageNotFoundError, version
from .app import app, read_root  # ← add read_root here

try:
    __version__ = version("fasthello")
except PackageNotFoundError:
    __version__ = "0.0.0"

__all__ = ["app", "read_root", "__version__"]