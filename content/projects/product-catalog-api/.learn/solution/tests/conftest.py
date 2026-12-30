"""What the acceptance tests share. They don't call the model or need the server."""

import importlib
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


@pytest.fixture
def api():
    """Return a client of your API, with its data empty as when it starts."""
    for file in ROOT.glob("*.py"):
        sys.modules.pop(file.stem, None)
    main = importlib.import_module("main")
    return TestClient(main.app, raise_server_exceptions=False)
