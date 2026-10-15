Ìtọ́kasí API - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ìbẹ̀rẹ̀ kíákíá](quickstart.html)
*   [Ìmúdájú](authentication.html)
*   [Àwọn token àti àwọn èdè](tokens.html)
*   [Àṣìṣe](errors.html)
*   [Àkójọ ìṣàyẹ̀wò production](production.html)
*   [Ìtọ́kasí API](#)
*   [Àwọn ìpinnu lórí ìwé àlàyé](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/api-reference.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/api-reference.md "Edit this page")

# Ìtọ́kasí API[¶](#api-reference "Link to this heading")

Ojú-ìwé yìí jẹ́ dídá láti inú fáìlì OpenAPI, tí a ń yọ jáde láti inú kóòdù iṣẹ́. Nígbà tí API bá yí padà, ojú-ìwé yìí náà yóò yí padà pẹ̀lú rẹ̀.

Gbogbo endpoints yàtọ̀ sí `/health` nílò API key. Wo [Ìfàṣẹsí](authentication.html).

## POST /v1/generate[¶](#post-v1-generate "Link to this heading")

**Ṣẹ̀dá ọ̀rọ̀**

Ó ń fi prompt ránṣẹ́ sí model, ó sì ń dá ìdáhùn padà. Ìdáhùn náà ní X-Data-Region header tí ó ń fi agbègbè tí ó ṣe ìbéèrè náà hàn.

Ó nílò API key.

### Ara ìbéèrè[¶](#request-body "Link to this heading")

Ààyè

Irú

Ó pọndandan

Àlàyé

`model`

string

Bẹ́ẹ̀ni

ID ti model tí a fẹ́ lò. Ṣàkójọ wọn pẹ̀lú GET /v1/models.

`prompt`

string

Bẹ́ẹ̀ni

Ọ̀rọ̀ tí o fẹ́ kí model dáhùn sí. Gígùn rẹ̀ jẹ́ láàárín ohun kikọ 1 sí 4000.

`language`

string

Rárá

Kóòdù èdè prompt. Model kọ̀ọ̀kan ní àwọn èdè tí ó yàtọ̀ tí ó ń ṣe àtìlẹ́yìn. Aiyipada: `"en"`.

`max_tokens`

integer

Rárá

Iye tó pọ̀ jù lọ ti tokens nínú ìdáhùn. Kò lè kọjá `max_output_tokens` ti model náà. Aiyipada: `64`. Kéré jù: 1.

`region`

string

Rárá

Agbègbè tí a ti ń ṣe ìbéèrè náà: ke, ug, ma tàbí mu. Aiyipada: `"ke"`.

Àpẹẹrẹ ara ìbéèrè:

{
  "model": "lugha-demo-large",
  "prompt": "Habari, tafadhali nieleze Kampala ni nini.",
  "language": "sw",
  "max\_tokens": 64,
  "region": "ug"
}

### Àwọn ìdáhùn[¶](#responses "Link to this heading")

Ipò

Ìtumọ̀

200

Ọ̀rọ̀ tí a ṣẹ̀dá àti lílo tokens.

400

Ìbéèrè náà kò bófin mu. Ṣàyẹ̀wò ààyè message.

401

API key kò sí tàbí kò bófin mu.

404

Model tàbí endpoint náà kò sí.

429

A ti kọjá ààlà iye àwọn ìbéèrè. Dúró fún iye ìṣẹ́jú-aaya tí ó wà nínú Retry-After header.

Ìdáhùn `200` ní àwọn ààyè wọ̀nyí.

Ààyè

Irú

Àlàyé

`id`

string

ID aláìlẹ́gbẹ́ fún ìṣẹ̀dá yìí.

`model`

string

Model tí ó bójú tó ìbéèrè náà.

`language`

string

Kóòdù èdè tí o ránṣẹ́.

`output`

string

Ọ̀rọ̀ tí a ṣẹ̀dá.

`finish_reason`

string, ọ̀kan lára `stop`, `length`

`stop` túmọ̀ sí pé ìdáhùn náà parí lọ́nà àdáni. `length` túmọ̀ sí pé a gé e kúrò ní `max_tokens`.

`usage`

Ohun usage

Iye tokens fún ìbéèrè yìí.

Ohun `usage` ní àwọn ààyè wọ̀nyí.

Ààyè

Irú

Àlàyé

`prompt_tokens`

integer

Tokens nínú prompt.

`completion_tokens`

integer

Tokens nínú ìdáhùn.

`total_tokens`

integer

`prompt_tokens` àti `completion_tokens` papọ̀.

Àwọn ìkùnà máa ń lo ara aṣìṣe boṣewa tí a ṣàlàyé nínú [Àwọn Aṣìṣe](errors.html).

## GET /v1/models[¶](#get-v1-models "Link to this heading")

**Ṣàkójọ àwọn model**

Ó nílò API key.

### Àwọn ìdáhùn[¶](#id1 "Link to this heading")

Ipò

Ìtumọ̀

200

Àwọn model tí o lè lò.

401

API key kò sí tàbí kò bófin mu.

429

A ti kọjá ààlà iye àwọn ìbéèrè. Dúró fún iye ìṣẹ́jú-aaya tí ó wà nínú Retry-After header.

Ìdáhùn `200` ní àwọn ààyè wọ̀nyí.

Ààyè

Irú

Àlàyé

`data`

array àwọn ohun ModelInfo

Àwọn model tí ó wà.

Ohun kọ̀ọ̀kan nínú `data` ní àwọn ààyè wọ̀nyí.

Ààyè

Irú

Àlàyé

`id`

string

ID Model. Fún un gẹ́gẹ́ bí `model` nígbà tí o bá ń ṣẹ̀dá ọ̀rọ̀.

`max_output_tokens`

integer

Iye `max_tokens` tó pọ̀ jù tí model yìí lè gba.

`languages`

array àwọn string

Àwọn kóòdù èdè tí model yìí ń gba.

Àwọn ìkùnà máa ń lo ara aṣìṣe boṣewa tí a ṣàlàyé nínú [Àwọn Aṣìṣe](errors.html).

## POST /v1/tokens/count[¶](#post-v1-tokens-count "Link to this heading")

**Kà àwọn tokens**

Ó nílò API key.

### Ara ìbéèrè[¶](#id2 "Link to this heading")

Ààyè

Irú

Ó pọndandan

Àlàyé

`text`

string

Bẹ́ẹ̀ni

Ọ̀rọ̀ tí a fẹ́ kà tokens rẹ̀. Gígùn rẹ̀ jẹ́ láàárín ohun kikọ 1 sí 20000.

Àpẹẹrẹ ara ìbéèrè:

{
  "text": "Habari ya asubuhi, rafiki yangu."
}

### Àwọn ìdáhùn[¶](#id3 "Link to this heading")

Ipò

Ìtumọ̀

200

Iye tokens fún ọ̀rọ̀ náà.

400

Ìbéèrè náà kò bófin mu. Ṣàyẹ̀wò ààyè message.

401

API key kò sí tàbí kò bófin mu.

429

A ti kọjá ààlà iye àwọn ìbéèrè. Dúró fún iye ìṣẹ́jú-aaya tí ó wà nínú Retry-After header.

Ìdáhùn `200` ní àwọn ààyè wọ̀nyí.

Ààyè

Irú

Àlàyé

`token_count`

integer

Iye tokens nínú ọ̀rọ̀ náà.

`word_count`

integer

Iye àwọn ọ̀rọ̀ nínú ọ̀rọ̀ náà, tí a pín sílẹ̀ níbi ààyè.

`tokens_per_word`

number

`token_count` pín pẹ̀lú `word_count`, tí a yí padà sí decimal méjì.

Àwọn ìkùnà máa ń lo ara aṣìṣe boṣewa tí a ṣàlàyé nínú [Àwọn Aṣìṣe](errors.html).

## GET /health[¶](#get-health "Link to this heading")

**Ṣàyẹ̀wò ìlera iṣẹ́**

A kò nílò API key.

### Àwọn ìdáhùn[¶](#id4 "Link to this heading")

Ipò

Ìtumọ̀

200

Iṣẹ́ náà ń ṣiṣẹ́.

Ìdáhùn `200` ní àwọn ààyè wọ̀nyí.

Ààyè

Irú

Àlàyé

`status`

string

Ó máa ń jẹ́ `ok` nígbà tí iṣẹ́ náà bá ń ṣiṣẹ́.

On this page

*   [Ìtọ́kasí API](#)
    *   [POST /v1/generate](#post-v1-generate)
        *   [Ara ìbéèrè](#request-body)
        *   [Àwọn ìdáhùn](#responses)
    *   [GET /v1/models](#get-v1-models)
        *   [Àwọn ìdáhùn](#id1)
    *   [POST /v1/tokens/count](#post-v1-tokens-count)
        *   [Ara ìbéèrè](#id2)
        *   [Àwọn ìdáhùn](#id3)
    *   [GET /health](#get-health)
        *   [Àwọn ìdáhùn](#id4)

◎ Yorùbá ⌄

Language

[English](/lugha-api-docs/api-reference.html)[Français](/lugha-api-docs/fr/api-reference.html)[Português](/lugha-api-docs/pt/api-reference.html)[Kiswahili](/lugha-api-docs/sw/api-reference.html)[Zulu](/lugha-api-docs/zu/api-reference.html)[Yorùbá✓](/lugha-api-docs/yo/api-reference.html)[العربية](/lugha-api-docs/ar/api-reference.html)