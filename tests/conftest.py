import pytest

from app import create_app
from config import ConfigTest


@pytest.fixture
def app(tmp_path):
    class Config(ConfigTest):
        DATABASE = str(tmp_path / "test.db")  # chemin absolu : la vraie base n'est pas touchée

    return create_app(Config)


@pytest.fixture
def client(app):
    return app.test_client()
