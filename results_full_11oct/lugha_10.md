Référence de l’API - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Démarrage rapide](quickstart.html)
*   [Authentification](authentication.html)
*   [Tokens et langues](tokens.html)
*   [Erreurs](errors.html)
*   [Liste de contrôle de production](production.html)
*   [Référence de l’API](#)
*   [Décisions de documentation](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/api-reference.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/api-reference.md "Edit this page")

# Référence de l’API[¶](#api-reference "Lien vers cette rubrique")

Cette page est générée à partir du fichier OpenAPI, qui est exporté depuis le code du service. Lorsque l’API change, cette page est également mise à jour.

Tous les endpoints, à l’exception de `/health`, nécessitent une clé API. Voir [Authentification](authentication.html).

## POST /v1/generate[¶](#post-v1-generate "Lien vers cette rubrique")

**Générer du texte**

Envoie un prompt à un modèle et renvoie la réponse. La réponse inclut un en-tête X-Data-Region qui indique la région ayant traité la requête.

Nécessite une clé API.

### Corps de la requête[¶](#request-body "Lien vers cette rubrique")

Champ

Type

Obligatoire

Description

`model`

string

Oui

ID du modèle à utiliser. Listez-les avec GET /v1/models.

`prompt`

string

Oui

Le texte auquel vous souhaitez que le modèle réponde. Longueur comprise entre 1 et 4000 caractères.

`language`

string

Non

Code de langue du prompt. Chaque modèle prend en charge un ensemble différent. Par défaut : `"en"`.

`max_tokens`

integer

Non

Limite maximale de tokens dans la réponse. Ne peut pas dépasser `max_output_tokens` du modèle. Par défaut : `64`. Minimum : 1.

`region`

string

Non

Région dans laquelle la requête est traitée : ke, ug, ma ou mu. Par défaut : `"ke"`.

Exemple de corps de requête :

{
  "model": "lugha-demo-large",
  "prompt": "Habari, tafadhali nieleze Kampala ni nini.",
  "language": "sw",
  "max\_tokens": 64,
  "region": "ug"
}

### Réponses[¶](#responses "Lien vers cette rubrique")

Statut

Signification

200

Le texte généré et l’utilisation des tokens.

400

La requête est invalide. Vérifiez le champ message.

401

La clé API est absente ou invalide.

404

Le modèle ou l’endpoint n’existe pas.

429

Limite de requêtes dépassée. Attendez le nombre de secondes indiqué dans l’en-tête Retry-After.

Une réponse `200` contient les champs suivants.

Champ

Type

Description

`id`

string

ID unique pour cette génération.

`model`

string

Le modèle qui a traité la requête.

`language`

string

Le code de langue que vous avez envoyé.

`output`

string

Le texte généré.

`finish_reason`

string, l’une des valeurs `stop`, `length`

`stop` signifie que la réponse s’est terminée naturellement. `length` signifie qu’elle a été interrompue à `max_tokens`.

`usage`

Objet d’utilisation

Nombre de tokens pour cette requête.

L’objet `usage` contient les champs suivants.

Champ

Type

Description

`prompt_tokens`

integer

Tokens dans le prompt.

`completion_tokens`

integer

Tokens dans la réponse.

`total_tokens`

integer

`prompt_tokens` plus `completion_tokens`.

Les erreurs utilisent le corps d’erreur standard décrit dans [Erreurs](errors.html).

## GET /v1/models[¶](#get-v1-models "Lien vers cette rubrique")

**Lister les modèles**

Nécessite une clé API.

### Réponses[¶](#id1 "Lien vers cette rubrique")

Statut

Signification

200

Les modèles que vous pouvez utiliser.

401

La clé API est absente ou invalide.

429

Limite de requêtes dépassée. Attendez le nombre de secondes indiqué dans l’en-tête Retry-After.

Une réponse `200` contient les champs suivants.

Champ

Type

Description

`data`

tableau d’objets ModelInfo

Les modèles disponibles.

Chaque élément de `data` contient les champs suivants.

Champ

Type

Description

`id`

string

ID du modèle. Transmettez-le comme `model` lorsque vous générez du texte.

`max_output_tokens`

integer

Valeur maximale de `max_tokens` acceptée par ce modèle.

`languages`

tableau de chaînes

Codes de langue acceptés par ce modèle.

Les erreurs utilisent le corps d’erreur standard décrit dans [Erreurs](errors.html).

## POST /v1/tokens/count[¶](#post-v1-tokens-count "Lien vers cette rubrique")

**Compter les tokens**

Nécessite une clé API.

### Corps de la requête[¶](#id2 "Lien vers cette rubrique")

Champ

Type

Obligatoire

Description

`text`

string

Oui

Texte dont il faut compter les tokens. Longueur comprise entre 1 et 20000 caractères.

Exemple de corps de requête :

{
  "text": "Habari ya asubuhi, rafiki yangu."
}

### Réponses[¶](#id3 "Lien vers cette rubrique")

Statut

Signification

200

Le nombre de tokens du texte.

400

La requête est invalide. Vérifiez le champ message.

401

La clé API est absente ou invalide.

429

Limite de requêtes dépassée. Attendez le nombre de secondes indiqué dans l’en-tête Retry-After.

Une réponse `200` contient les champs suivants.

Champ

Type

Description

`token_count`

integer

Nombre de tokens dans le texte.

`word_count`

integer

Nombre de mots dans le texte, séparés selon les espaces.

`tokens_per_word`

number

`token_count` divisé par `word_count`, arrondi à deux décimales.

Les erreurs utilisent le corps d’erreur standard décrit dans [Erreurs](errors.html).

## GET /health[¶](#get-health "Lien vers cette rubrique")

**Vérifier l’état du service**

Aucune clé API n’est nécessaire.

### Réponses[¶](#id4 "Lien vers cette rubrique")

Statut

Signification

200

Le service est opérationnel.

Une réponse `200` contient les champs suivants.

Champ

Type

Description

`status`

string

Toujours `ok` lorsque le service est opérationnel.

On this page

*   [Référence de l’API](#)
    *   [POST /v1/generate](#post-v1-generate)
        *   [Corps de la requête](#request-body)
        *   [Réponses](#responses)
    *   [GET /v1/models](#get-v1-models)
        *   [Réponses](#id1)
    *   [POST /v1/tokens/count](#post-v1-tokens-count)
        *   [Corps de la requête](#id2)
        *   [Réponses](#id3)
    *   [GET /health](#get-health)
        *   [Réponses](#id4)

◎ Français ⌄

Language

[English](/lugha-api-docs/api-reference.html)[Français✓](/lugha-api-docs/fr/api-reference.html)[Português](/lugha-api-docs/pt/api-reference.html)[Kiswahili](/lugha-api-docs/sw/api-reference.html)[Zulu](/lugha-api-docs/zu/api-reference.html)[Yorùbá](/lugha-api-docs/yo/api-reference.html)[العربية](/lugha-api-docs/ar/api-reference.html)