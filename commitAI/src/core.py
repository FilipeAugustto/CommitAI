from google import genai
from schemas import CommitSchema
from settings import Config
from llm import call_model
from utils import PROMPT

cfg = Config()
client = genai.Client(api_key=cfg.API_KEY.get_secret_value())


def main():
    print('Bem-vindo ao CommitAI')
    print(
        'Descreva as mudanças que você realizou '
        'no código para que o commit seja gerado'
    )
    user_desc = input('Descrição: ')

    model_response = call_model(
        user_input=user_desc, prompt=PROMPT, cfg=cfg
    )

    commit = CommitSchema.model_validate_json(model_response)
    print(commit.formatar())


if __name__ == '__main__':
    main()
