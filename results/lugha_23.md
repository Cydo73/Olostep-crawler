Marejeleo ya API - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Mwanzo wa haraka](quickstart.html)
*   [Uthibitishaji](authentication.html)
*   [Tokeni na lugha](tokens.html)
*   [Makosa](errors.html)
*   [Orodha ya ukaguzi wa production](production.html)
*   [Marejeleo ya API](#)
*   [Maamuzi ya nyaraka](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/api-reference.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/api-reference.md "Edit this page")

Marejeleo ya API[¶](#api-reference "Link to this heading")
==========================================================

Ukurasa huu unatengenezwa kutoka kwenye faili la OpenAPI, ambalo hutolewa kutoka kwenye msimbo wa huduma. API inapobadilika, ukurasa huu hubadilika pamoja nayo.

Endpoints zote isipokuwa `/health` zinahitaji API key. Tazama [Uthibitishaji](authentication.html).

POST /v1/generate[¶](#post-v1-generate "Link to this heading")
--------------------------------------------------------------

**Tengeneza maandishi**

Inatuma prompt kwa model na kurudisha jibu. Jibu linajumuisha kichwa cha X-Data-Region kinachoonyesha eneo lililochakata ombi.

Inahitaji API key.

### Mwili wa ombi[¶](#request-body "Link to this heading")

Sehemu

Aina

Inahitajika

Maelezo

`model`

string

Ndiyo

ID ya model ya kutumia. Ziorodheshe kwa GET /v1/models.

`prompt`

string

Ndiyo

Maandishi unayotaka model ijibu. Urefu wa herufi 1 hadi 4000.

`language`

string

Hapana

Msimbo wa lugha wa prompt. Kila model inatumia seti tofauti. Chaguomsingi: `"en"`.

`max_tokens`

integer

Hapana

Kikomo cha juu cha tokeni katika jibu. Hakiwezi kuzidi `max_output_tokens` ya model. Chaguomsingi: `64`. Kiwango cha chini: 1.

`region`

string

Hapana

Ombi linachakatwa katika: ke, ug, ma au mu. Chaguomsingi: `"ke"`.

Mfano wa mwili wa ombi:

{
  "model": "lugha-demo-large",
  "prompt": "Habari, tafadhali nieleze Kampala ni nini.",
  "language": "sw",
  "max\_tokens": 64,
  "region": "ug"
}

### Majibu[¶](#responses "Link to this heading")

Hali

Maana

200

Maandishi yaliyotengenezwa na matumizi ya tokeni.

400

Ombi si sahihi. Angalia sehemu ya message.

401

API key haipo au si sahihi.

404

Model au endpoint haipo.

429

Kikomo cha maombi kimezidiwa. Subiri idadi ya sekunde iliyo kwenye kichwa cha Retry-After.

Jibu la `200` lina sehemu hizi.

Sehemu

Aina

Maelezo

`id`

string

ID ya kipekee ya utengenezaji huu.

`model`

string

Model iliyoshughulikia ombi.

`language`

string

Msimbo wa lugha uliotuma.

`output`

string

Maandishi yaliyotengenezwa.

`finish_reason`

string, mojawapo ya `stop`, `length`

`stop` inamaanisha jibu liliisha kwa kawaida. `length` inamaanisha lilisimamishwa kwenye `max_tokens`.

`usage`

Kipengee cha matumizi

Idadi ya tokeni za ombi hili.

Kipengee cha `usage` kina sehemu hizi.

Sehemu

Aina

Maelezo

`prompt_tokens`

integer

Tokeni katika prompt.

`completion_tokens`

integer

Tokeni katika jibu.

`total_tokens`

integer

`prompt_tokens` pamoja na `completion_tokens`.

Hitilafu hutumia mwili wa kawaida wa hitilafu ulioelezwa katika [Hitilafu](errors.html).

GET /v1/models[¶](#get-v1-models "Link to this heading")
--------------------------------------------------------

**Orodhesha model**

Inahitaji API key.

### Majibu[¶](#id1 "Link to this heading")

Hali

Maana

200

Model unazoweza kutumia.

401

API key haipo au si sahihi.

429

Kikomo cha maombi kimezidiwa. Subiri idadi ya sekunde iliyo kwenye kichwa cha Retry-After.

Jibu la `200` lina sehemu hizi.

Sehemu

Aina

Maelezo

`data`

array ya vitu vya ModelInfo

Model zinazopatikana.

Kila kipengee katika `data` kina sehemu hizi.

Sehemu

Aina

Maelezo

`id`

string

ID ya model. Pitisha hii kama `model` unapotengeneza maandishi.

`max_output_tokens`

integer

Thamani kubwa zaidi ya `max_tokens` inayokubaliwa na model hii.

`languages`

array ya string

Misimbo ya lugha inayokubaliwa na model hii.

Hitilafu hutumia mwili wa kawaida wa hitilafu ulioelezwa katika [Hitilafu](errors.html).

POST /v1/tokens/count[¶](#post-v1-tokens-count "Link to this heading")
----------------------------------------------------------------------

**Hesabu tokeni**

Inahitaji API key.

### Mwili wa ombi[¶](#id2 "Link to this heading")

Sehemu

Aina

Inahitajika

Maelezo

`text`

string

Ndiyo

Maandishi ya kuhesabu tokeni. Urefu wa herufi 1 hadi 20000.

Mfano wa mwili wa ombi:

{
  "text": "Habari ya asubuhi, rafiki yangu."
}

### Majibu[¶](#id3 "Link to this heading")

Hali

Maana

200

Idadi ya tokeni katika maandishi.

400

Ombi si sahihi. Angalia sehemu ya message.

401

API key haipo au si sahihi.

429

Kikomo cha maombi kimezidiwa. Subiri idadi ya sekunde iliyo kwenye kichwa cha Retry-After.

Jibu la `200` lina sehemu hizi.

Sehemu

Aina

Maelezo

`token_count`

integer

Idadi ya tokeni katika maandishi.

`word_count`

integer

Idadi ya maneno katika maandishi, yakigawanywa kwa nafasi.

`tokens_per_word`

number

`token_count` imegawanywa kwa `word_count`, na kuzungushwa hadi desimali mbili.

Hitilafu hutumia mwili wa kawaida wa hitilafu ulioelezwa katika [Hitilafu](errors.html).

GET /health[¶](#get-health "Link to this heading")
--------------------------------------------------

**Angalia hali ya huduma**

Hakuna API key inayohitajika.

### Majibu[¶](#id4 "Link to this heading")

Hali

Maana

200

Huduma inaendelea kufanya kazi.

Jibu la `200` lina sehemu hizi.

Sehemu

Aina

Maelezo

`status`

string

Daima ni `ok` wakati huduma inaendelea kufanya kazi.

On this page

*   [Marejeleo ya API](#)
    *   [POST /v1/generate](#post-v1-generate)
        *   [Mwili wa ombi](#request-body)
        *   [Majibu](#responses)
    *   [GET /v1/models](#get-v1-models)
        *   [Majibu](#id1)
    *   [POST /v1/tokens/count](#post-v1-tokens-count)
        *   [Mwili wa ombi](#id2)
        *   [Majibu](#id3)
    *   [GET /health](#get-health)
        *   [Majibu](#id4)

◎ Kiswahili ⌄

Language

[English](/lugha-api-docs/api-reference.html)[Français](/lugha-api-docs/fr/api-reference.html)[Português](/lugha-api-docs/pt/api-reference.html)[Kiswahili✓](/lugha-api-docs/sw/api-reference.html)[Zulu](/lugha-api-docs/zu/api-reference.html)[Yorùbá](/lugha-api-docs/yo/api-reference.html)[العربية](/lugha-api-docs/ar/api-reference.html)