from errors import CommitAIError
from llm import call_model
from pydantic import ValidationError
from schemas import CommitSchema
from settings import Config
from utils import PROMPT

MAX_CHARS = 2000


def load_config() -> Config:
    try:
        cfg = Config()

    except ValidationError as e:
        raise CommitAIError(
            'Configuração ausente ou inválida. Verifique o arquivo .env.'
        ) from e

    if not cfg.API_KEY.get_secret_value().strip():
        raise CommitAIError(
            'Credencial ausente. Defina GOOGLE_API_KEY no .env.'
        )
    return cfg


def capture_input() -> str:
    print('Bem-vindo ao CommitAI')
    print(
        'Descreva as mudanças que você realizou no código '
        'para que o commit seja gerado'
    )
    return input('Descrição: ')


def prepare_request(user_input: str) -> str:
    text = user_input.strip()
    if not text:
        raise CommitAIError(
            'A descrição está vazia. Diga o que você mudou, '
            'por exemplo: "corrigi o cálculo de desconto no carrinho".'
        )
    if len(text) > MAX_CHARS:
        raise CommitAIError(
            f'A descrição tem {len(text)} caracteres e o limite é '
            f'{MAX_CHARS}. Resuma o que mudou.'
        )
    return text


def process_output(text: str | None) -> CommitSchema:
    try:
        return CommitSchema.model_validate_json(text)

    except ValidationError as e:
        raise CommitAIError(
            'O modelo devolveu uma resposta em formato inesperado. '
            'Tente de novo; se repetir, aumente GOOGLE_MAX_TOKENS '
            'ou reduza GOOGLE_THINKING_LEVEL no .env!'
        ) from e


def show(commit: CommitSchema) -> None:
    print(commit.formatar())


def main() -> None:
    try:
        cfg = load_config()
        entrada = prepare_request(capture_input())
        text = call_model(entrada, PROMPT, cfg)
        show(process_output(text))

    except CommitAIError as e:
        print(f'Erro: {e}')
        raise SystemExit(1) from e

    except Exception as e:
        print('Erro inesperado. Tente de novo ou revise a configuração.')
        raise SystemExit(1) from e

    except (KeyboardInterrupt, EOFError):
        print('\nOperação cancelada.')
        raise SystemExit(130)


if __name__ == '__main__':
    main()
