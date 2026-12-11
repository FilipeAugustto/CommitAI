from errors import MENSAGENS, CommitAIError
from google import genai
from google.genai import types
from google.genai.interactions import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
)
from schemas import CommitSchema
from settings import Config


def call_model(user_input: str, prompt: str, cfg: Config) -> str | None:
    try:
        client = genai.Client(
            api_key=cfg.API_KEY.get_secret_value(),
            http_options=types.HttpOptions(
                timeout=cfg.TIMEOUT * 1000,
            )
        )
        interaction = client.interactions.create(
            model=cfg.MODELO,
            system_instruction=prompt,
            input=user_input,
            store=False,
            generation_config={
                'max_output_tokens': cfg.MAX_TOKENS,
                'thinking_level': cfg.THINKING_LEVEL,
            },
            response_format={
                'type': 'text',
                'mime_type': 'application/json',
                'schema': CommitSchema.model_json_schema(),
            },
        )

    except APITimeoutError as e:
        raise CommitAIError(
            f'O Gemini não respondeu em {cfg.TIMEOUT} segundos. '
            'Tente de novo ou aumente GOOGLE_TIMEOUT no .env.'
        ) from e

    except APIConnectionError as e:
        raise CommitAIError(
            'Não foi possível conectar ao Gemini. '
            'Verifique sua conexão com a internet.'
        ) from e

    except APIStatusError as e:
        mensagem = MENSAGENS.get(
            e.status_code,
            f'Erro na API do Gemini (HTTP {e.status_code}).'
        )
        raise CommitAIError(mensagem) from e

    except APIError as e:
        raise CommitAIError(
            'A API devolveu um erro inesperado. Tente de novo.'
        ) from e

    return interaction.output_text
