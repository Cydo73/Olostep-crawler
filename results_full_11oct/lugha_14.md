Àwọn ìpinnu lórí ìwé àlàyé - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ìbẹ̀rẹ̀ kíákíá](quickstart.html)
*   [Ìmúdájú](authentication.html)
*   [Àwọn token àti àwọn èdè](tokens.html)
*   [Àṣìṣe](errors.html)
*   [Àkójọ ìṣàyẹ̀wò production](production.html)
*   [Ìtọ́kasí API](api-reference.html)
*   [Àwọn ìpinnu lórí ìwé àlàyé](#)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/documentation-decisions.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/documentation-decisions.md "Edit this page")

# Àwọn ìpinnu lórí ìwé àlàyé[¶](#documentation-decisions "Link to this heading")

Mo kọ àwọn ojúewé wọ̀nyí gẹ́gẹ́ bí àpẹẹrẹ bí mo ṣe ń kọ ìwé àlàyé API fún àwọn developers. Ojúewé yìí ṣàlàyé àwọn ìpinnu tí mo ṣe, kí o lè mọ bí mo ṣe ń ronú àti bí mo ṣe ń kọ̀wé.

## Ìdí tí quickstart fi wá kọ́kọ́[¶](#why-the-quickstart-comes-first "Link to this heading")

Ẹni tí ń ṣe àyẹ̀wò API fẹ́ rí ẹ̀rí pé ó ń ṣiṣẹ́ kí ó tó ka ohun mìíràn. Quickstart ń jẹ́ kí request gidi ṣiṣẹ́ láàárín ìṣẹ́jú díẹ̀, lẹ́yìn náà ó ṣàlàyé gbogbo field inú response. Gbogbo ojúewé mìíràn ní link tó ń dá padà sí i.

## Ìdí tí àwọn àpẹẹrẹ fi jẹ́ fáìlì gidi[¶](#why-the-examples-are-real-files "Link to this heading")

Code tó wà lórí àwọn ojúewé wọ̀nyí wá taara láti inú folda `examples`. Mo ṣiṣẹ́ ọkọọkan wọn lórí service tó ń ṣiṣẹ́: curl, Python àti JavaScript. Ìwé àlàyé náà ń fi code gan-an tí ó ṣiṣẹ́ hàn, kò sì sí ẹ̀dà kejì tí ó lè di àtijọ́. Sample code tó yà kúrò nínú ìwé àlàyé jẹ́ ọ̀kan lára àwọn ọ̀nà tó wọ́pọ̀ jù lọ tí ìwé àlàyé fún developers fi ń pàdánù ìgbẹ́kẹ̀lé.

## Ìdí tí errors fi ní ojúewé tiwọn[¶](#why-errors-get-their-own-page "Link to this heading")

Errors ni ibi tí developers ti ń lo ọ̀pọ̀ àkókò wọn fún debugging. Gbogbo failure ń lo structure kan, pẹ̀lú `type` láti yan ọ̀nà tó yẹ, `message` fún àwọn ènìyàn àti `request_id` fún support. Tábìlì náà ń sọ àwọn errors tí ó yẹ kí a tún gbìyànjú, nítorí pé ìbéèrè yẹn gan-an ni developer máa ń ní ní àkókò náà.

## Ìdí tí reference fi ń ṣẹ̀dá[¶](#why-the-reference-is-generated "Link to this heading")

API reference ń wá láti `openapi/openapi.yaml`, àti pé fáìlì náà ni a ń yọ láti inú code service. Continuous integration check máa ń kùnà tí fáìlì náà kò bá sí ní àkókò. Mo fẹ́ràn láti ṣàlàyé API nípa ọ̀rọ̀ kí tool kan ṣàkọsílẹ̀ àwọn parameters, nítorí pé fífi ọwọ́ daakọ parameters ni ó máa ń jẹ́ kí references ní àṣìṣe.

## Ìdí tí model fi jẹ́ stub[¶](#why-the-model-is-a-stub "Link to this heading")

Mi ò ní model gidi, àti pé dídá behaviour tí mi ò lè fìdí rẹ̀ múlẹ̀ yóò jẹ́ kí ìwé àlàyé yìí má ṣe ṣeé gbẹ́kẹ̀lé. Stub náà ń dá text tí a lè sọ tẹ́lẹ̀ padà, nítorí náà gbogbo response lórí àwọn ojúewé wọ̀nyí jẹ́ ohun tí o máa rí gan-an tí o bá ṣiṣẹ́ request náà. Tokenizer náà rọrùn fún ìdí kan náà, àti pé ojúewé tokens sọ ọ́ ní kedere.

## Ìdí tí tokens àti regions fi gba àkíyèsí[¶](#why-tokens-and-regions-get-attention "Link to this heading")

Fún àwọn developers tí ń kọ́ pẹ̀lú àwọn èdè Áfíríkà, ìbéèrè méjì máa ń wá láti ìbẹ̀rẹ̀: tokens mélòó ni text wọn yóò lò, àti ibi tí data wọn ti ń ṣiṣẹ́. Mo fi endpoint kan fún kíkà tokens àti parameter `region` kún un kí àwọn ìbéèrè wọ̀nyí lè ní ibi tí wọ́n ti ń ṣe àlàyé nínú ìwé. Àwọn wọ̀nyí jẹ́ àpẹẹrẹ àwọn ìpinnu design fún àpẹẹrẹ yìí, kì í ṣe àwọn ìdílé tàbí ẹ̀rí nípa service gidi kankan.

## Ohun tí mo fi sílẹ̀ pẹ̀lú ìmọ̀lára[¶](#what-i-left-out-on-purpose "Link to this heading")

Mo fi streaming, official SDK packages, billing àti pagination sílẹ̀. Àkójọpọ̀ kékeré ti àwọn ojúewé tí a ṣe dáadáa wúlò ju àkójọpọ̀ ńlá tí a ṣe kíákíá lọ. Streaming ni ohun tí màá fi kún un lẹ́yìn, nítorí pé ó máa ń yí bí quickstart ṣe rí padà.

## Ohun tí màá ṣe pẹ̀lú product gidi[¶](#what-i-would-do-with-a-real-product "Link to this heading")

Màá jókòó pẹ̀lú àwọn engineers kí n ka code kí n tó kọ ọ̀rọ̀ kankan. Màá ṣiṣẹ́ gbogbo àpẹẹrẹ fúnra mi, màá sì lo support tickets àti usage data láti pinnu ohun tí ó yẹ kí n kọ́kọ́ ṣe àlàyé. Màá tún máa pa changelog mọ́, kí developers lè rí ohun tí ó yí padà láàárín versions.

On this page

*   [Àwọn ìpinnu lórí ìwé àlàyé](#)
    *   [Ìdí tí quickstart fi wá kọ́kọ́](#why-the-quickstart-comes-first)
    *   [Ìdí tí àwọn àpẹẹrẹ fi jẹ́ fáìlì gidi](#why-the-examples-are-real-files)
    *   [Ìdí tí errors fi ní ojúewé tiwọn](#why-errors-get-their-own-page)
    *   [Ìdí tí reference fi ń ṣẹ̀dá](#why-the-reference-is-generated)
    *   [Ìdí tí model fi jẹ́ stub](#why-the-model-is-a-stub)
    *   [Ìdí tí tokens àti regions fi gba àkíyèsí](#why-tokens-and-regions-get-attention)
    *   [Ohun tí mo fi sílẹ̀ pẹ̀lú ìmọ̀lára](#what-i-left-out-on-purpose)
    *   [Ohun tí màá ṣe pẹ̀lú product gidi](#what-i-would-do-with-a-real-product)

◎ Yorùbá ⌄

Language

[English](/lugha-api-docs/documentation-decisions.html)[Français](/lugha-api-docs/fr/documentation-decisions.html)[Português](/lugha-api-docs/pt/documentation-decisions.html)[Kiswahili](/lugha-api-docs/sw/documentation-decisions.html)[Zulu](/lugha-api-docs/zu/documentation-decisions.html)[Yorùbá✓](/lugha-api-docs/yo/documentation-decisions.html)[العربية](/lugha-api-docs/ar/documentation-decisions.html)