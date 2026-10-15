Uthibitishaji - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Mwanzo wa haraka](quickstart.html)
*   [Uthibitishaji](#)
*   [Tokeni na lugha](tokens.html)
*   [Makosa](errors.html)
*   [Orodha ya ukaguzi wa production](production.html)
*   [Marejeleo ya API](api-reference.html)
*   [Maamuzi ya nyaraka](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/authentication.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/authentication.md "Edit this page")

# Uthibitishaji[¶](#authentication "Link to this heading")

Kila endpoint isipokuwa `/health` inahitaji API key. Itume kwenye header `Authorization` kama tokeni ya Bearer.

Authorization: Bearer YOUR\_API\_KEY

API key ya majaribio ya umma ni `lugha_demo_key`. Inashirikiwa na ina kikomo cha matumizi, kwa hiyo itumie kwa majaribio pekee na si kwa madhumuni mengine.

## Usiweke key yako ndani ya code yako[¶](#keep-your-key-out-of-your-code "Link to this heading")

Soma key kutoka kwenye environment variable.

import os

api\_key \= os.environ\["LUGHA\_API\_KEY"\]

Sheria tatu husaidia kuweka keys salama.

*   Usiwahi kuweka key kwenye source control. Ongeza faili yoyote iliyo na key, kama `.env`, kwenye `.gitignore`.
    
*   Usiwahi kuweka key kwenye code inayotumika kwenye browser au mobile app. Mtu yeyote anaweza kuisoma. Badala yake, ita API kutoka kwenye server yako mwenyewe.
    
*   Usiwahi kubandika key kwenye ujumbe wa support. Badala yake, tuma `request_id` kutoka kwenye error.
    

## Badilisha keys bila kusababisha huduma kusimama[¶](#rotate-keys-without-downtime "Link to this heading")

Huduma inakubali zaidi ya key moja kwa wakati mmoja. Ili kubadilisha key:

1.  Ongeza key mpya pamoja na key ya zamani.
    
2.  Deploy applications zako ukitumia key mpya.
    
3.  Ondoa key ya zamani baada ya kuhakikisha hakuna kinachoitumia.
    

Ikiwa key imevuja, iondoe mara moja na utoe key mpya.

## Makosa ya uthibitishaji[¶](#authentication-errors "Link to this heading")

Makwazo yote mawili ya uthibitishaji yanarudisha status `401`.

`type`

Sababu

Cha kufanya

`authentication_required`

Header ya `Authorization` haipo, au haianzi na `Bearer`.

Ongeza header kwa muundo ulioonyeshwa hapo juu.

`invalid_api_key`

Header imeundwa kwa usahihi lakini key haitambuliki.

Angalia makosa ya kuandika, nafasi za ziada na keys zilizokwisha muda.

Usijaribu tena ombi linalorudisha `401`. Ombi hilo hilo litashindwa kwa njia hiyo hiyo.

{
  "error": {
    "type": "authentication\_required",
    "message": "Send your API key in the Authorization header as: Bearer YOUR\_API\_KEY.",
    "request\_id": "req\_cd80844c370a"
  }
}

On this page

*   [Uthibitishaji](#)
    *   [Usiweke key yako ndani ya code yako](#keep-your-key-out-of-your-code)
    *   [Badilisha keys bila kusababisha huduma kusimama](#rotate-keys-without-downtime)
    *   [Makosa ya uthibitishaji](#authentication-errors)

◎ Kiswahili ⌄

Language

[English](/lugha-api-docs/authentication.html)[Français](/lugha-api-docs/fr/authentication.html)[Português](/lugha-api-docs/pt/authentication.html)[Kiswahili✓](/lugha-api-docs/sw/authentication.html)[Zulu](/lugha-api-docs/zu/authentication.html)[Yorùbá](/lugha-api-docs/yo/authentication.html)[العربية](/lugha-api-docs/ar/authentication.html)