import pytest
import src.llm
from google.genai.interactions import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
)
from src.errors import MENSAGENS, CommitAIError


def erro_http(status_code: int) -> APIStatusError:
    erro = APIStatusError.__new__(APIStatusError)
    erro.status_code = status_code
    return erro


class FakeClient:
    def __init__(self, erro: Exception):
        self.interactions = self
        self._erro = erro

    def create(self, **kwargs):
        raise self._erro


@pytest.mark.parametrize(
    ('erro_simulado', 'mensagem_esperada'),
    [
        (
            APITimeoutError(request=None),
            'O Gemini não respondeu em 10 segundos'
        ),
        (
            APIConnectionError(request=None),
            'Não foi possível conectar ao Gemini'
        ),
        (erro_http(401), MENSAGENS[401]),
        (erro_http(429), MENSAGENS[429]),
        (erro_http(500), MENSAGENS[500]),
        (erro_http(600), '(HTTP 600)'),
        (
            APIError('falha', request=None, body=None),
            'A API devolveu um erro inesperado'
        ),
    ],
)
def test_call_model_catch_errors(
    monkeypatch, cfg_fake, erro_simulado, mensagem_esperada
):
    monkeypatch.setattr(
        src.llm.genai,
        'Client',
        lambda **kwargs: FakeClient(erro_simulado),
    )

    with pytest.raises(CommitAIError, match=mensagem_esperada):
        src.llm.call_model(
            user_input='mudança login', prompt='prompt', cfg=cfg_fake
        )
