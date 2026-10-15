Authentication - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Quickstart](quickstart.html)
*   [Authentication](#)
*   [Tokens and languages](tokens.html)
*   [Errors](errors.html)
*   [Production checklist](production.html)
*   [API reference](api-reference.html)
*   [Documentation decisions](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/authentication.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/authentication.md "Edit this page")

# Authentication[¶](#authentication "Link to this heading")

Every endpoint except `/health` needs an API key. Send it in the `Authorization` header as a bearer token.

Authorization: Bearer YOUR\_API\_KEY

The public demo key is `lugha_demo_key`. It is shared and rate limited, so use it for trying things out and nothing else.

## Keep your key out of your code[¶](#keep-your-key-out-of-your-code "Link to this heading")

Read the key from an environment variable.

import os

api\_key \= os.environ\["LUGHA\_API\_KEY"\]

Three rules keep keys safe.

*   Never commit a key to source control. Add any file that holds a key, such as `.env`, to `.gitignore`.
    
*   Never put a key in code that runs in a browser or a mobile app. Anyone can read it. Call the API from your own server instead.
    
*   Never paste a key into a support message. Send the `request_id` from the error instead.
    

## Rotate keys without downtime[¶](#rotate-keys-without-downtime "Link to this heading")

The service accepts more than one key at a time. To rotate:

1.  Add the new key alongside the old one.
    
2.  Deploy your applications with the new key.
    
3.  Remove the old key once nothing uses it.
    

If a key leaks, remove it straight away and issue a new one.

## Authentication errors[¶](#authentication-errors "Link to this heading")

Both authentication failures return status `401`.

`type`

Cause

What to do

`authentication_required`

The `Authorization` header is missing, or it does not start with `Bearer`.

Add the header in the format above.

`invalid_api_key`

The header is well formed but the key is not recognised.

Check for typos, extra spaces and expired keys.

Do not retry a `401`. The same request will fail the same way.

{
  "error": {
    "type": "authentication\_required",
    "message": "Send your API key in the Authorization header as: Bearer YOUR\_API\_KEY.",
    "request\_id": "req\_cd80844c370a"
  }
}

On this page

*   [Authentication](#)
    *   [Keep your key out of your code](#keep-your-key-out-of-your-code)
    *   [Rotate keys without downtime](#rotate-keys-without-downtime)
    *   [Authentication errors](#authentication-errors)

◎ English ⌄

Language

[English✓](/lugha-api-docs/authentication.html)[Français](/lugha-api-docs/fr/authentication.html)[Português](/lugha-api-docs/pt/authentication.html)[Kiswahili](/lugha-api-docs/sw/authentication.html)[Zulu](/lugha-api-docs/zu/authentication.html)[Yorùbá](/lugha-api-docs/yo/authentication.html)[العربية](/lugha-api-docs/ar/authentication.html)