Authentification - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Démarrage rapide](quickstart.html)
*   [Authentification](#)
*   [Tokens et langues](tokens.html)
*   [Erreurs](errors.html)
*   [Liste de contrôle de production](production.html)
*   [Référence de l’API](api-reference.html)
*   [Décisions de documentation](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/authentication.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/authentication.md "Edit this page")

# Authentification[¶](#authentication "Lien vers cette rubrique")

Tous les endpoints, à l’exception de `/health`, nécessitent une clé API. Envoyez-la dans l’en-tête `Authorization` sous forme de jeton Bearer.

Authorization: Bearer YOUR\_API\_KEY

La clé de démonstration publique est `lugha_demo_key`. Elle est partagée et soumise à une limitation de débit. Utilisez-la uniquement pour faire des essais et à aucune autre fin.

## Gardez votre clé hors de votre code[¶](#keep-your-key-out-of-your-code "Lien vers cette rubrique")

Lisez la clé depuis une variable d’environnement.

import os

api\_key \= os.environ\["LUGHA\_API\_KEY"\]

Trois règles permettent de garder vos clés en sécurité.

*   Ne validez jamais une clé dans le contrôle de version. Ajoutez à `.gitignore` tout fichier contenant une clé, comme `.env`.
    
*   Ne placez jamais une clé dans du code exécuté dans un navigateur ou une application mobile. N’importe qui peut la lire. Appelez plutôt l’API depuis votre propre serveur.
    
*   Ne collez jamais une clé dans un message au support. Envoyez plutôt le `request_id` indiqué dans l’erreur.
    

## Faites tourner les clés sans interruption de service[¶](#rotate-keys-without-downtime "Lien vers cette rubrique")

Le service accepte plusieurs clés simultanément. Pour effectuer une rotation :

1.  Ajoutez la nouvelle clé à côté de l’ancienne.
    
2.  Déployez vos applications avec la nouvelle clé.
    
3.  Supprimez l’ancienne clé une fois qu’elle n’est plus utilisée.
    

Si une clé est divulguée, supprimez-la immédiatement et générez-en une nouvelle.

## Erreurs d’authentification[¶](#authentication-errors "Lien vers cette rubrique")

Les deux erreurs d’authentification renvoient le statut `401`.

`type`

Cause

Que faire

`authentication_required`

L’en-tête `Authorization` est absent ou ne commence pas par `Bearer`.

Ajoutez l’en-tête au format indiqué ci-dessus.

`invalid_api_key`

L’en-tête est correctement formé, mais la clé n’est pas reconnue.

Vérifiez les fautes de frappe, les espaces supplémentaires et les clés expirées.

Ne réessayez pas une requête qui renvoie `401`. La même requête échouera de la même manière.

{
  "error": {
    "type": "authentication\_required",
    "message": "Send your API key in the Authorization header as: Bearer YOUR\_API\_KEY.",
    "request\_id": "req\_cd80844c370a"
  }
}

On this page

*   [Authentification](#)
    *   [Gardez votre clé hors de votre code](#keep-your-key-out-of-your-code)
    *   [Faites tourner les clés sans interruption de service](#rotate-keys-without-downtime)
    *   [Erreurs d’authentification](#authentication-errors)

◎ Français ⌄

Language

[English](/lugha-api-docs/authentication.html)[Français✓](/lugha-api-docs/fr/authentication.html)[Português](/lugha-api-docs/pt/authentication.html)[Kiswahili](/lugha-api-docs/sw/authentication.html)[Zulu](/lugha-api-docs/zu/authentication.html)[Yorùbá](/lugha-api-docs/yo/authentication.html)[العربية](/lugha-api-docs/ar/authentication.html)