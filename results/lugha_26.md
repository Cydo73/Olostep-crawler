Ukuqinisekiswa - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ukuqalisa ngokushesha](quickstart.html)
*   [Ukuqinisekiswa](#)
*   [Ama-token nezilimi](tokens.html)
*   [Amaphutha](errors.html)
*   [Uhlu lokuhlola lwe-production](production.html)
*   [Ireferensi ye-API](api-reference.html)
*   [Izinqumo zedokhumenti](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/authentication.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/authentication.md "Edit this page")

# Ukuqinisekiswa[¶](#authentication "Link to this heading")

Yonke i-endpoint ngaphandle kwe-`/health` idinga i-API key. Yithumele ku-header ye-`Authorization` njenge-Bearer token.

Authorization: Bearer YOUR\_API\_KEY

I-demo key yomphakathi yi-`lugha_demo_key`. Yabelwana ngayo futhi inemikhawulo yokusetshenziswa, ngakho yisebenzise kuphela ukuzama izinto futhi hhayi enye injongo.

## Gcina i-key yakho ingekho ku-code yakho[¶](#keep-your-key-out-of-your-code "Link to this heading")

Funda i-key ku-environment variable.

import os

api\_key \= os.environ\["LUGHA\_API\_KEY"\]

Imithetho emithathu isiza ukugcina ama-key ephephile.

*   Ungalokothi ufake i-key ku-source control. Faka noma yiliphi ifayela eliqukethe i-key, njenge-`.env`, ku-`.gitignore`.
    
*   Ungalokothi ufake i-key ku-code esebenza ku-browser noma ku-mobile app. Noma ubani angayifunda. Kunalokho, shayela i-API usebenzisa i-server yakho.
    
*   Ungalokothi unamathisele i-key kumlayezo we-support. Kunalokho, thumela i-`request_id` evela ku-error.
    

## Shintsha ama-key ngaphandle kokumisa isevisi[¶](#rotate-keys-without-downtime "Link to this heading")

Isevisi yamukela ama-key angaphezu kweyodwa ngesikhathi. Ukuwashintsha:

1.  Faka i-key entsha eduze kwendala.
    
2.  Deploy ama-application akho usebenzisa i-key entsha.
    
3.  Susa i-key endala uma kungasekho lutho oluyisebenzisayo.
    

Uma i-key idaluleka, yisuse ngokushesha bese ukhipha entsha.

## Amaphutha okuqinisekisa[¶](#authentication-errors "Link to this heading")

Kokubili ukwehluleka kokuqinisekisa kubuyisa i-status `401`.

`type`

Isizathu

Okufanele ukwenze

`authentication_required`

I-header ye-`Authorization` ayikho, noma ayiqali nge-`Bearer`.

Faka i-header ngendlela eboniswe ngenhla.

`invalid_api_key`

I-header yakhiwe kahle kodwa i-key ayaziwa.

Hlola amaphutha okuthayipha, izikhala ezengeziwe nama-key aphelelwe isikhathi.

Ungazami futhi i-`401`. Isicelo esifanayo sizohluleka ngendlela efanayo.

{
  "error": {
    "type": "authentication\_required",
    "message": "Send your API key in the Authorization header as: Bearer YOUR\_API\_KEY.",
    "request\_id": "req\_cd80844c370a"
  }
}

On this page

*   [Ukuqinisekiswa](#)
    *   [Gcina i-key yakho ingekho ku-code yakho](#keep-your-key-out-of-your-code)
    *   [Shintsha ama-key ngaphandle kokumisa isevisi](#rotate-keys-without-downtime)
    *   [Amaphutha okuqinisekisa](#authentication-errors)

◎ Zulu ⌄

Language

[English](/lugha-api-docs/authentication.html)[Français](/lugha-api-docs/fr/authentication.html)[Português](/lugha-api-docs/pt/authentication.html)[Kiswahili](/lugha-api-docs/sw/authentication.html)[Zulu✓](/lugha-api-docs/zu/authentication.html)[Yorùbá](/lugha-api-docs/yo/authentication.html)[العربية](/lugha-api-docs/ar/authentication.html)