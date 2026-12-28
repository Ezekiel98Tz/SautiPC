"""Compatibility launcher for SautiPC.

Prefer ``python -m app``. This root-level launcher is kept so that running
``python main.py`` from the project root also starts the application.
It replaces the original PyCharm sample script created with the workspace.
"""

from app.main import main

if __name__ == "__main__":
    raise SystemExit(main())
