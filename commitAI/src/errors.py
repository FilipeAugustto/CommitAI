class CommitAIError(Exception):
    pass


MENSAGENS = {
    400: "A API recusou algum parâmetro. Confira GOOGLE_MAX_TOKENS e GOOGLE_THINKING_LEVEL no .env!",
    401: 'A sua chave de API está incorreta ou ausente. Confira o .env!',
    404: 'O modelo definido no .env está incorreto ou não existe!'
}
