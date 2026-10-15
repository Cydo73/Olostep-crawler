Tokens e idiomas - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Início rápido](quickstart.html)
*   [Autenticação](authentication.html)
*   [Tokens e idiomas](#)
*   [Erros](errors.html)
*   [Lista de verificação de produção](production.html)
*   [Referência da API](api-reference.html)
*   [Decisões de documentação](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/tokens.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/tokens.md "Edit this page")

# Tokens e idiomas[¶](#tokens-and-languages "Link to this heading")

Os modelos não leem palavras. Eles leem tokens, que são partes do texto. Você paga pelos tokens, seu limite de `max_tokens` é medido em tokens e uma quantidade maior de tokens leva mais tempo para ser processada. Por isso, é útil saber quantos tokens seu texto usará antes de enviá-lo.

## Por que a mesma ideia pode ter custos diferentes[¶](#why-the-same-idea-can-cost-different-amounts "Link to this heading")

Um tokenizer desenvolvido principalmente para textos em inglês costuma dividir palavras de outros idiomas em mais partes. Por isso, a mesma frase em dois idiomas pode usar uma quantidade diferente de tokens, mesmo quando o significado é idêntico. Se você desenvolve para vários idiomas, verifique a contagem de tokens de cada um em vez de presumir que sejam iguais.

## Conte os tokens antes de enviar[¶](#count-tokens-before-you-send "Link to this heading")

`POST /v1/tokens/count` retorna a quantidade de tokens de um trecho de texto.

Nota

O Lugha usa um tokenizer deliberadamente simples. Ele divide cada palavra em partes de no máximo quatro caracteres. Isso torna os resultados fáceis de explicar e reproduzir. Ele não descreve como nenhum modelo real conta tokens, portanto, considere os números abaixo como uma demonstração do endpoint, e não como uma medição.

Conte os tokens de uma frase em inglês:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Good morning, my friend."}'

{"token\_count": 6, "word\_count": 4, "tokens\_per\_word": 1.5}

Agora, uma frase em suaíli:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Habari ya asubuhi, rafiki yangu."}'

{"token\_count": 9, "word\_count": 5, "tokens\_per\_word": 1.8}

`token_count`

A quantidade de tokens no texto.

`word_count`

A quantidade de palavras, separadas por espaços em branco.

`tokens_per_word`

`token_count` dividido por `word_count`, arredondado para duas casas decimais. Use-o para comparar textos de comprimentos diferentes.

## Como os tokens aparecem em outros lugares[¶](#how-tokens-show-up-elsewhere "Link to this heading")

O objeto `usage` em uma resposta de `/v1/generate` informa as mesmas contagens para uma request real: `prompt_tokens` para o que você enviou e `completion_tokens` para o que foi retornado.

`max_tokens` limita apenas `completion_tokens`. Ele não inclui seu prompt. Se o modelo atingir o limite, a resposta termina com `finish_reason` definido como `length`.

Conte primeiro os tokens do seu prompt se quiser estimar o tamanho de uma request antes de enviá-la.

On this page

*   [Tokens e idiomas](#)
    *   [Por que a mesma ideia pode ter custos diferentes](#why-the-same-idea-can-cost-different-amounts)
    *   [Conte os tokens antes de enviar](#count-tokens-before-you-send)
    *   [Como os tokens aparecem em outros lugares](#how-tokens-show-up-elsewhere)

◎ Português ⌄

Language

[English](/lugha-api-docs/tokens.html)[Français](/lugha-api-docs/fr/tokens.html)[Português✓](/lugha-api-docs/pt/tokens.html)[Kiswahili](/lugha-api-docs/sw/tokens.html)[Zulu](/lugha-api-docs/zu/tokens.html)[Yorùbá](/lugha-api-docs/yo/tokens.html)[العربية](/lugha-api-docs/ar/tokens.html)