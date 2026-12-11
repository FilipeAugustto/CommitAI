class CommitAIError(Exception):
    pass


MENSAGENS = {
    400: 'A API recusou algum parâmetro. Confira GOOGLE_MAX_TOKENS e GOOGLE_THINKING_LEVEL no .env!',
    401: 'A sua chave de API está incorreta ou ausente. Confira o .env!',
    403: 'Sem permissão para acessar este modelo ou recurso. Verifique o projeto e o faturamento da chave no Google AI Studio.',
    404: 'O modelo definido no .env está incorreto ou não existe!',
    408: 'A requisição expirou antes de ser processada pelo servidor. Tente novamente.',
    429: 'Limite de requisições ou cota excedida (Rate Limit). Aguarde alguns segundos e tente de novo.',
    500: 'Erro interno nos servidores do Google Gemini. Tente novamente em instantes.',
    502: 'Falha de comunicação intermediária (Bad Gateway) com os servidores do Google. Tente novamente.',
    503: 'O modelo do Gemini está temporariamente sobrecarregado ou em manutenção. Tente novamente em alguns segundos.',
    504: 'O servidor do Gemini demorou demais para concluir o processamento (Gateway Timeout). Tente novamente ou reduza o tamanho do diff.',
}
