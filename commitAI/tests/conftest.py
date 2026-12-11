import pytest
from pydantic import SecretStr
from src.settings import Config


@pytest.fixture
def fake_cfg():
    return Config(
        API_KEY=SecretStr('chave-falsa'),
        MODELO='modelo-fake-1.0',
        THINKING_LEVEL='inexistente',
        MAX_TOKENS=100,
        TIMEOUT=10
    )
