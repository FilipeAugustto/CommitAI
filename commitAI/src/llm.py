from errors import MENSAGENS, CommitAIError
from google import genai
from google.genai import errors
from schemas import CommitSchema
from settings import Config


def call_model(user_input: str, prompt: str, cfg: Config) -> str | None:
    try:
        client = genai.Client(api_key=cfg.API_KEY.get_secret_value())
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

    except errors.APIError as e:
        msg = MENSAGENS.get(
            e.code, f'A API recusou a requisição (código {e.code}).'
        )
        raise CommitAIError(msg)

    return interaction.output_text
