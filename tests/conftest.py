import sys
import os
from pathlib import Path
import pytest

# =====================
# PYTHONPATH
# =====================
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

# =====================
# ENV TEST (CRITIQUE)
# =====================
# Force la clé API attendue pendant les tests
os.environ["API_KEY"] = "dev-secret-key"

# =====================
# FIXTURES
# =====================
from api.main import servers


@pytest.fixture(autouse=True)
def clear_servers():
    servers.clear()
    yield
    servers.clear()