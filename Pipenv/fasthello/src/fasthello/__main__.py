# src/fasthello/__main__.py
import os
import uvicorn
from . import app  # uses the re-export in __init__.py

def main():
    host = os.getenv("APP_HOST", "127.0.0.1")
    port = int(os.getenv("APP_PORT", "8000"))
    uvicorn.run(app, host=host, port=port)

if __name__ == "__main__":
    main()