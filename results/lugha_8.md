Tokens and languages - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Quickstart](quickstart.html)
*   [Authentication](authentication.html)
*   [Tokens and languages](#)
*   [Errors](errors.html)
*   [Production checklist](production.html)
*   [API reference](api-reference.html)
*   [Documentation decisions](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/tokens.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/tokens.md "Edit this page")

# Tokens and languages[¶](#tokens-and-languages "Link to this heading")

Models do not read words. They read tokens, which are pieces of text. You pay for tokens, your `max_tokens` limit is measured in tokens, and longer token counts take longer to process. So it helps to know how many tokens your text will use before you send it.

## Why the same idea can cost different amounts[¶](#why-the-same-idea-can-cost-different-amounts "Link to this heading")

A tokenizer that was built mostly around English text often cuts words from other languages into more pieces. The same sentence in two languages can therefore use a different number of tokens, even when the meaning is identical. If you build for several languages, check token counts for each one instead of assuming they match.

## Count tokens before you send[¶](#count-tokens-before-you-send "Link to this heading")

`POST /v1/tokens/count` returns the token count for a piece of text.

Note

Lugha uses a deliberately simple tokenizer. It cuts every word into pieces of at most four characters. That makes results easy to explain and reproduce. It does not describe how any real model counts tokens, so treat the numbers below as a demonstration of the endpoint, not a measurement.

Count an English sentence:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Good morning, my friend."}'

{"token\_count": 6, "word\_count": 4, "tokens\_per\_word": 1.5}

Now a Swahili sentence:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Habari ya asubuhi, rafiki yangu."}'

{"token\_count": 9, "word\_count": 5, "tokens\_per\_word": 1.8}

`token_count`

The number of tokens in the text.

`word_count`

The number of words, split on whitespace.

`tokens_per_word`

`token_count` divided by `word_count`, rounded to two decimals. Use it to compare texts of different lengths.

## How tokens show up elsewhere[¶](#how-tokens-show-up-elsewhere "Link to this heading")

The `usage` object in a `/v1/generate` response reports the same counts for a real request: `prompt_tokens` for what you sent and `completion_tokens` for what came back.

`max_tokens` limits `completion_tokens` only. It does not include your prompt. If the model reaches the limit, the response ends with `finish_reason` set to `length`.

Count your prompt first if you want to estimate the size of a request before you make it.

On this page

*   [Tokens and languages](#)
    *   [Why the same idea can cost different amounts](#why-the-same-idea-can-cost-different-amounts)
    *   [Count tokens before you send](#count-tokens-before-you-send)
    *   [How tokens show up elsewhere](#how-tokens-show-up-elsewhere)

◎ English ⌄

Language

[English✓](/lugha-api-docs/tokens.html)[Français](/lugha-api-docs/fr/tokens.html)[Português](/lugha-api-docs/pt/tokens.html)[Kiswahili](/lugha-api-docs/sw/tokens.html)[Zulu](/lugha-api-docs/zu/tokens.html)[Yorùbá](/lugha-api-docs/yo/tokens.html)[العربية](/lugha-api-docs/ar/tokens.html)