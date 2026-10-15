Àwọn token àti àwọn èdè - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ìbẹ̀rẹ̀ kíákíá](quickstart.html)
*   [Ìmúdájú](authentication.html)
*   [Àwọn token àti àwọn èdè](#)
*   [Àṣìṣe](errors.html)
*   [Àkójọ ìṣàyẹ̀wò production](production.html)
*   [Ìtọ́kasí API](api-reference.html)
*   [Àwọn ìpinnu lórí ìwé àlàyé](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/tokens.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/tokens.md "Edit this page")

# Àwọn token àti àwọn èdè[¶](#tokens-and-languages "Link to this heading")

Àwọn model kì í ka àwọn ọ̀rọ̀. Wọ́n ń ka àwọn token, tí ó jẹ́ àwọn àjákù ọ̀rọ̀. O ń san owó fún àwọn token, ààlà `max_tokens` rẹ̀ sì jẹ́ nípa iye token, àti pé iye token tó pọ̀ máa ń gba àkókò púpọ̀ sí i láti ṣe processing. Nítorí náà, ó dára láti mọ iye token tí text rẹ yóò lò kí o tó fi ránṣẹ́.

## Ìdí tí èrò kan náà fi lè ná iye tó yàtọ̀[¶](#why-the-same-idea-can-cost-different-amounts "Link to this heading")

Tokenizer tí a ṣe ní pàtàkì fún text Gẹ̀ẹ́sì sábà máa ń pín àwọn ọ̀rọ̀ láti àwọn èdè míì sí àwọn àjákù púpọ̀ sí i. Nítorí náà, gbolóhùn kan náà ní àwọn èdè méjì lè lo iye token tó yàtọ̀, bó tilẹ̀ jẹ́ pé ìtumọ̀ wọn jẹ́ ọ̀kan náà. Tí o bá ń kọ́ fún ọ̀pọ̀ èdè, ṣàyẹ̀wò iye token fún èdè kọ̀ọ̀kan dípò kí o rò pé gbogbo wọn jẹ́ iye kan náà.

## Ka àwọn token kí o tó fi ránṣẹ́[¶](#count-tokens-before-you-send "Link to this heading")

`POST /v1/tokens/count` máa ń dá iye token fún àjákù text padà.

Note

Lugha ń lo tokenizer tó rọrùn ní ìmọ̀ọ́mọ̀. Ó ń pín ọ̀rọ̀ kọ̀ọ̀kan sí àwọn àjákù tí kò ju lẹ́tà mẹ́rin lọ. Èyí ń jẹ́ kí ó rọrùn láti ṣàlàyé àti láti tun àwọn results ṣe. Kì í ṣe àpèjúwe bí model gidi ṣe ń ka token, nítorí náà, wo àwọn nọ́ńbà tó wà nísàlẹ̀ gẹ́gẹ́ bí àfihàn endpoint, kì í ṣe measurement.

Ka àwọn token nínú gbolóhùn Gẹ̀ẹ́sì kan:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Good morning, my friend."}'

{"token\_count": 6, "word\_count": 4, "tokens\_per\_word": 1.5}

Ní báyìí, gbolóhùn Swahili kan:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Habari ya asubuhi, rafiki yangu."}'

{"token\_count": 9, "word\_count": 5, "tokens\_per\_word": 1.8}

`token_count`

Iye token tó wà nínú text náà.

`word_count`

Iye ọ̀rọ̀, tí a pín sílẹ̀ níbi àwọn ààyè.

`tokens_per_word`

`token_count` tí a pín pẹ̀lú `word_count`, tí a sì yí padà sí decimal méjì. Lo ó láti fi text tó ní gígùn yàtọ̀ wé ara wọn.

## Bí àwọn token ṣe ń farahàn ní àwọn ibi mìíràn[¶](#how-tokens-show-up-elsewhere "Link to this heading")

Object `usage` nínú response `/v1/generate` ń fi iye kan náà hàn fún request gidi: `prompt_tokens` fún ohun tí o rán àti `completion_tokens` fún ohun tí ó padà wá.

`max_tokens` ń fi ààlà sí `completion_tokens` nìkan. Kò kà prompt rẹ̀ sí. Tí model bá dé ààlà náà, response máa parí pẹ̀lú `finish_reason` tí a ṣètò sí `length`.

Ka àwọn token inú prompt rẹ̀ kọ́kọ́ tí o bá fẹ́ mọ iye tí request kan lè jẹ́ kí o tó ṣe é.

On this page

*   [Àwọn token àti àwọn èdè](#)
    *   [Ìdí tí èrò kan náà fi lè ná iye tó yàtọ̀](#why-the-same-idea-can-cost-different-amounts)
    *   [Ka àwọn token kí o tó fi ránṣẹ́](#count-tokens-before-you-send)
    *   [Bí àwọn token ṣe ń farahàn ní àwọn ibi mìíràn](#how-tokens-show-up-elsewhere)

◎ Yorùbá ⌄

Language

[English](/lugha-api-docs/tokens.html)[Français](/lugha-api-docs/fr/tokens.html)[Português](/lugha-api-docs/pt/tokens.html)[Kiswahili](/lugha-api-docs/sw/tokens.html)[Zulu](/lugha-api-docs/zu/tokens.html)[Yorùbá✓](/lugha-api-docs/yo/tokens.html)[العربية](/lugha-api-docs/ar/tokens.html)