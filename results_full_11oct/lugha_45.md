Tokeni na lugha - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Mwanzo wa haraka](quickstart.html)
*   [Uthibitishaji](authentication.html)
*   [Tokeni na lugha](#)
*   [Makosa](errors.html)
*   [Orodha ya ukaguzi wa production](production.html)
*   [Marejeleo ya API](api-reference.html)
*   [Maamuzi ya nyaraka](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/tokens.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/tokens.md "Edit this page")

Tokeni na lugha[¶](#tokens-and-languages "Link to this heading")
================================================================

Model hazisomi maneno. Zinasoma tokeni, ambazo ni vipande vya maandishi. Unalipia tokeni, kikomo chako cha `max_tokens` hupimwa kwa tokeni, na idadi kubwa ya tokeni huchukua muda mrefu zaidi kuchakatwa. Kwa hiyo, ni muhimu kujua maandishi yako yatatumia tokeni ngapi kabla ya kuyatuma.

Kwa nini wazo lilelile linaweza kutumia kiasi tofauti[¶](#why-the-same-idea-can-cost-different-amounts "Link to this heading")
------------------------------------------------------------------------------------------------------------------------------

Tokenizer iliyoundwa hasa kwa maandishi ya Kiingereza mara nyingi hugawanya maneno ya lugha nyingine kuwa vipande vingi zaidi. Kwa hiyo, sentensi ile ile katika lugha mbili inaweza kutumia idadi tofauti ya tokeni, hata kama maana yake ni ileile. Ikiwa unatengeneza kwa ajili ya lugha kadhaa, angalia idadi ya tokeni kwa kila lugha badala ya kudhani zinafanana.

Hesabu tokeni kabla ya kutuma[¶](#count-tokens-before-you-send "Link to this heading")
--------------------------------------------------------------------------------------

`POST /v1/tokens/count` hurudisha idadi ya tokeni kwa kipande cha maandishi.

Note

Lugha hutumia tokenizer rahisi kwa makusudi. Hugawanya kila neno kuwa vipande vyenye upeo wa herufi nne. Hii hufanya matokeo yawe rahisi kueleza na kurudia. Haielezi jinsi model halisi inavyohesabu tokeni, hivyo chukulia nambari zilizo hapa chini kama onyesho la endpoint, si kipimo.

Hesabu tokeni za sentensi ya Kiingereza:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Good morning, my friend."}'

{"token\_count": 6, "word\_count": 4, "tokens\_per\_word": 1.5}

Sasa sentensi ya Kiswahili:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Habari ya asubuhi, rafiki yangu."}'

{"token\_count": 9, "word\_count": 5, "tokens\_per\_word": 1.8}

`token_count`

Idadi ya tokeni katika maandishi.

`word_count`

Idadi ya maneno, yaliyogawanywa kwa nafasi.

`tokens_per_word`

`token_count` ikigawanywa kwa `word_count`, na matokeo yakizungushwa hadi desimali mbili. Itumie kulinganisha maandishi yenye urefu tofauti.

Jinsi tokeni zinavyoonekana sehemu nyingine[¶](#how-tokens-show-up-elsewhere "Link to this heading")
----------------------------------------------------------------------------------------------------

Object ya `usage` katika response ya `/v1/generate` huripoti idadi hiyo kwa request halisi: `prompt_tokens` kwa ulichotuma na `completion_tokens` kwa kilichorudishwa.

`max_tokens` inaweka kikomo kwa `completion_tokens` pekee. Haijumuishi prompt yako. Model ikifikia kikomo, response huisha huku `finish_reason` ikiwa imewekwa kuwa `length`.

Hesabu prompt yako kwanza ikiwa unataka kukadiria ukubwa wa request kabla ya kuituma.

On this page

*   [Tokeni na lugha](#)
    *   [Kwa nini wazo lilelile linaweza kutumia kiasi tofauti](#why-the-same-idea-can-cost-different-amounts)
    *   [Hesabu tokeni kabla ya kutuma](#count-tokens-before-you-send)
    *   [Jinsi tokeni zinavyoonekana sehemu nyingine](#how-tokens-show-up-elsewhere)

◎ Kiswahili ⌄

Language

[English](/lugha-api-docs/tokens.html)[Français](/lugha-api-docs/fr/tokens.html)[Português](/lugha-api-docs/pt/tokens.html)[Kiswahili✓](/lugha-api-docs/sw/tokens.html)[Zulu](/lugha-api-docs/zu/tokens.html)[Yorùbá](/lugha-api-docs/yo/tokens.html)[العربية](/lugha-api-docs/ar/tokens.html)