Ìmúdájú - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ìbẹ̀rẹ̀ kíákíá](quickstart.html)
*   [Ìmúdájú](#)
*   [Àwọn token àti àwọn èdè](tokens.html)
*   [Àṣìṣe](errors.html)
*   [Àkójọ ìṣàyẹ̀wò production](production.html)
*   [Ìtọ́kasí API](api-reference.html)
*   [Àwọn ìpinnu lórí ìwé àlàyé](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/authentication.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/authentication.md "Edit this page")

# Ìmúdájú[¶](#authentication "Link to this heading")

Gbogbo endpoint yàtọ̀ sí `/health` nílò API key. Rán an sí header `Authorization` gẹ́gẹ́ bí Bearer token.

Authorization: Bearer YOUR\_API\_KEY

Demo key gbogbogbòò ni `lugha_demo_key`. A ń pín in, ó sì ní ààlà lórí iye ìlò, nítorí náà lo ó fún ìdánwò nìkan, kì í ṣe fún ohun mìíràn.

## Má fi key rẹ sínú code rẹ[¶](#keep-your-key-out-of-your-code "Link to this heading")

Ka key náà láti environment variable.

import os

api\_key \= os.environ\["LUGHA\_API\_KEY"\]

Àwọn òfin mẹ́ta ló ń ràn wá lọ́wọ́ láti dáàbò bo àwọn key.

*   Má ṣe commit key sínú source control láé. Fi fáìlì èyíkéyìí tó bá ní key, gẹ́gẹ́ bí `.env`, sí `.gitignore`.
    
*   Má ṣe fi key sínú code tí ń ṣiṣẹ́ nínú browser tàbí mobile app láé. Ẹnikẹ́ni ló lè kà á. Kàkà bẹ́ẹ̀, pe API náà láti inú server tirẹ.
    
*   Má ṣe lẹ̀ key mọ́lẹ̀ sínú message support láé. Dípò bẹ́ẹ̀, fi `request_id` tí ó wà nínú error ránṣẹ́.
    

## Yí àwọn key padà láì dá iṣẹ́ dúró[¶](#rotate-keys-without-downtime "Link to this heading")

Service náà ń gba key tó ju ọ̀kan lọ ní àkókò kan. Láti yí wọn padà:

1.  Fi key tuntun kún un lẹ́gbẹ̀ẹ́ key àtijọ́ náà.
    
2.  Deploy àwọn application rẹ pẹ̀lú key tuntun náà.
    
3.  Yọ key àtijọ́ náà kúrò nígbà tí kò sí ohun tó ń lò ó mọ́.
    

Tí key kan bá jáde síta, yọ ọ́ kúrò lẹ́sẹ̀kẹsẹ̀ kí o sì ṣe key tuntun.

## Àwọn aṣìṣe ìmúdájú[¶](#authentication-errors "Link to this heading")

Àwọn ìkùnà ìmúdájú méjèèjì máa ń dá status `401` padà.

`type`

Ìdí

Ohun tí o yẹ kí o ṣe

`authentication_required`

Header `Authorization` kò sí, tàbí kò bẹ̀rẹ̀ pẹ̀lú `Bearer`.

Fi header náà kún un ní irú ọ̀nà tí a fi hàn lókè.

`invalid_api_key`

Header náà wà ní ọ̀nà tó tọ́, ṣùgbọ́n a kò mọ key náà.

Ṣàyẹ̀wò àwọn àṣìṣe ìkọ̀wé, àwọn space tó pọ̀ ju, àti àwọn key tó ti parí.

Má ṣe tún `401` gbìyànjú. Request kan náà yóò tún kùnà ní ọ̀nà kan náà.

{
  "error": {
    "type": "authentication\_required",
    "message": "Send your API key in the Authorization header as: Bearer YOUR\_API\_KEY.",
    "request\_id": "req\_cd80844c370a"
  }
}

On this page

*   [Ìmúdájú](#)
    *   [Má fi key rẹ sínú code rẹ](#keep-your-key-out-of-your-code)
    *   [Yí àwọn key padà láì dá iṣẹ́ dúró](#rotate-keys-without-downtime)
    *   [Àwọn aṣìṣe ìmúdájú](#authentication-errors)

◎ Yorùbá ⌄

Language

[English](/lugha-api-docs/authentication.html)[Français](/lugha-api-docs/fr/authentication.html)[Português](/lugha-api-docs/pt/authentication.html)[Kiswahili](/lugha-api-docs/sw/authentication.html)[Zulu](/lugha-api-docs/zu/authentication.html)[Yorùbá✓](/lugha-api-docs/yo/authentication.html)[العربية](/lugha-api-docs/ar/authentication.html)