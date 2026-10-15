Referência da API - Lugha Reference API       Menu Expand Light mode Dark mode Auto light/dark, in light mode Auto light/dark, in dark mode   [Skip to content](#furo-main-content)

[Lugha Reference API](https://cydo73.github.io/lugha-api-docs/pt/index.html)

  

*   [Início rápido](https://cydo73.github.io/lugha-api-docs/pt/quickstart.html)
*   [Autenticação](https://cydo73.github.io/lugha-api-docs/pt/authentication.html)
*   [Tokens e idiomas](https://cydo73.github.io/lugha-api-docs/pt/tokens.html)
*   [Erros](https://cydo73.github.io/lugha-api-docs/pt/errors.html)
*   [Lista de verificação de produção](https://cydo73.github.io/lugha-api-docs/pt/production.html)
*   [Referência da API](#)
*   [Decisões de documentação](https://cydo73.github.io/lugha-api-docs/pt/documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/api-reference.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/api-reference.md "Edit this page")

# Referência da API[¶](#api-reference "Link to this heading")

Esta página é gerada a partir do arquivo OpenAPI, que é exportado do código do serviço. Quando a API muda, esta página também é atualizada.

Todos os endpoints, exceto `/health`, precisam de uma chave de API. Consulte [Autenticação](https://cydo73.github.io/lugha-api-docs/pt/authentication.html).

## POST /v1/generate[¶](#post-v1-generate "Link to this heading")

**Gerar texto**

Envia um prompt para um modelo e retorna a resposta. A resposta inclui um cabeçalho X-Data-Region que indica a região que processou a requisição.

Requer uma chave de API.

### Corpo da requisição[¶](#request-body "Link to this heading")

Campo

Tipo

Obrigatório

Descrição

`model`

string

Sim

ID do modelo a ser usado. Liste-os com GET /v1/models.

`prompt`

string

Sim

O texto ao qual você deseja que o modelo responda. Comprimento de 1 a 4000 caracteres.

`language`

string

Não

Código de idioma do prompt. Cada modelo oferece suporte a um conjunto diferente. Padrão: `"en"`.

`max_tokens`

integer

Não

Limite máximo de tokens na resposta. Não pode exceder `max_output_tokens` do modelo. Padrão: `64`. Mínimo: 1.

`region`

string

Não

Onde a requisição é processada: ke, ug, ma ou mu. Padrão: `"ke"`.

Exemplo de corpo da requisição:

{
  "model": "lugha-demo-large",
  "prompt": "Habari, tafadhali nieleze Kampala ni nini.",
  "language": "sw",
  "max\_tokens": 64,
  "region": "ug"
}

### Respostas[¶](#responses "Link to this heading")

Status

Significado

200

O texto gerado e o uso de tokens.

400

A requisição é inválida. Verifique o campo message.

401

A chave de API está ausente ou não é válida.

404

O modelo ou endpoint não existe.

429

Limite de requisições excedido. Aguarde o número de segundos indicado no cabeçalho Retry-After.

Uma resposta `200` contém estes campos.

Campo

Tipo

Descrição

`id`

string

ID exclusivo para esta geração.

`model`

string

O modelo que processou a requisição.

`language`

string

O código de idioma que você enviou.

`output`

string

O texto gerado.

`finish_reason`

string, uma das opções `stop`, `length`

`stop` significa que a resposta terminou naturalmente. `length` significa que ela foi interrompida em `max_tokens`.

`usage`

Objeto de uso

Contagem de tokens para esta requisição.

O objeto `usage` contém estes campos.

Campo

Tipo

Descrição

`prompt_tokens`

integer

Tokens no prompt.

`completion_tokens`

integer

Tokens na resposta.

`total_tokens`

integer

`prompt_tokens` mais `completion_tokens`.

As falhas usam o corpo de erro padrão descrito em [Erros](https://cydo73.github.io/lugha-api-docs/pt/errors.html).

## GET /v1/models[¶](#get-v1-models "Link to this heading")

**Listar modelos**

Requer uma chave de API.

### Respostas[¶](#id1 "Link to this heading")

Status

Significado

200

Os modelos que você pode usar.

401

A chave de API está ausente ou não é válida.

429

Limite de requisições excedido. Aguarde o número de segundos indicado no cabeçalho Retry-After.

Uma resposta `200` contém estes campos.

Campo

Tipo

Descrição

`data`

array de objetos ModelInfo

Os modelos disponíveis.

Cada item em `data` contém estes campos.

Campo

Tipo

Descrição

`id`

string

ID do modelo. Passe-o como `model` ao gerar texto.

`max_output_tokens`

integer

Maior valor de `max_tokens` aceito por este modelo.

`languages`

array de strings

Códigos de idioma aceitos por este modelo.

As falhas usam o corpo de erro padrão descrito em [Erros](https://cydo73.github.io/lugha-api-docs/pt/errors.html).

## POST /v1/tokens/count[¶](#post-v1-tokens-count "Link to this heading")

**Contar tokens**

Requer uma chave de API.

### Corpo da requisição[¶](#id2 "Link to this heading")

Campo

Tipo

Obrigatório

Descrição

`text`

string

Sim

Texto para o qual contar os tokens. Comprimento de 1 a 20000 caracteres.

Exemplo de corpo da requisição:

{
  "text": "Habari ya asubuhi, rafiki yangu."
}

### Respostas[¶](#id3 "Link to this heading")

Status

Significado

200

A contagem de tokens do texto.

400

A requisição é inválida. Verifique o campo message.

401

A chave de API está ausente ou não é válida.

429

Limite de requisições excedido. Aguarde o número de segundos indicado no cabeçalho Retry-After.

Uma resposta `200` contém estes campos.

Campo

Tipo

Descrição

`token_count`

integer

Número de tokens no texto.

`word_count`

integer

Número de palavras no texto, separadas por espaços em branco.

`tokens_per_word`

number

`token_count` dividido por `word_count`, arredondado para duas casas decimais.

As falhas usam o corpo de erro padrão descrito em [Erros](https://cydo73.github.io/lugha-api-docs/pt/errors.html).

## GET /health[¶](#get-health "Link to this heading")

**Verificar a saúde do serviço**

Nenhuma chave de API é necessária.

### Respostas[¶](#id4 "Link to this heading")

Status

Significado

200

O serviço está em execução.

Uma resposta `200` contém estes campos.

Campo

Tipo

Descrição

`status`

string

Sempre `ok` quando o serviço está em execução.

On this page

*   [Referência da API](#)
    *   [POST /v1/generate](#post-v1-generate)
        *   [Corpo da requisição](#request-body)
        *   [Respostas](#responses)
    *   [GET /v1/models](#get-v1-models)
        *   [Respostas](#id1)
    *   [POST /v1/tokens/count](#post-v1-tokens-count)
        *   [Corpo da requisição](#id2)
        *   [Respostas](#id3)
    *   [GET /health](#get-health)
        *   [Respostas](#id4)