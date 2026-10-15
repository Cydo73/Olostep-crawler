Tokens et langues - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Démarrage rapide](quickstart.html)
*   [Authentification](authentication.html)
*   [Tokens et langues](#)
*   [Erreurs](errors.html)
*   [Liste de contrôle de production](production.html)
*   [Référence de l’API](api-reference.html)
*   [Décisions de documentation](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/tokens.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/tokens.md "Edit this page")

# Tokens et langues[¶](#tokens-and-languages "Lien vers cette rubrique")

Les modèles ne lisent pas les mots. Ils lisent des tokens, qui sont des fragments de texte. Vous payez pour les tokens, votre limite `max_tokens` est mesurée en tokens, et un nombre plus élevé de tokens prend plus de temps à traiter. Il est donc utile de savoir combien de tokens votre texte utilisera avant de l’envoyer.

## Pourquoi une même idée peut coûter des quantités différentes[¶](#why-the-same-idea-can-cost-different-amounts "Lien vers cette rubrique")

Un tokenizer conçu principalement autour du texte anglais découpe souvent les mots d’autres langues en davantage de fragments. Une même phrase dans deux langues peut donc utiliser un nombre différent de tokens, même si son sens est identique. Si vous développez pour plusieurs langues, vérifiez le nombre de tokens pour chacune au lieu de supposer qu’ils sont identiques.

## Comptez les tokens avant l’envoi[¶](#count-tokens-before-you-send "Lien vers cette rubrique")

`POST /v1/tokens/count` renvoie le nombre de tokens pour un fragment de texte.

Note

Lugha utilise volontairement un tokenizer simple. Il découpe chaque mot en fragments de quatre caractères au maximum. Cela rend les résultats faciles à expliquer et à reproduire. Il ne décrit pas la manière dont un modèle réel compte les tokens. Considérez donc les nombres ci-dessous comme une démonstration de l’endpoint, et non comme une mesure.

Comptez les tokens d’une phrase anglaise :

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Good morning, my friend."}'

{"token\_count": 6, "word\_count": 4, "tokens\_per\_word": 1.5}

Maintenant, une phrase en swahili :

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Habari ya asubuhi, rafiki yangu."}'

{"token\_count": 9, "word\_count": 5, "tokens\_per\_word": 1.8}

`token_count`

Le nombre de tokens dans le texte.

`word_count`

Le nombre de mots, séparés selon les espaces.

`tokens_per_word`

`token_count` divisé par `word_count`, arrondi à deux décimales. Utilisez-le pour comparer des textes de longueurs différentes.

## Comment les tokens apparaissent ailleurs[¶](#how-tokens-show-up-elsewhere "Lien vers cette rubrique")

L’objet `usage` dans une réponse `/v1/generate` indique les mêmes nombres pour une requête réelle : `prompt_tokens` pour ce que vous avez envoyé et `completion_tokens` pour ce qui a été renvoyé.

`max_tokens` limite uniquement `completion_tokens`. Il n’inclut pas votre prompt. Si le modèle atteint la limite, la réponse se termine avec `finish_reason` défini sur `length`.

Comptez d’abord les tokens de votre prompt si vous souhaitez estimer la taille d’une requête avant de l’envoyer.

On this page

*   [Tokens et langues](#)
    *   [Pourquoi une même idée peut coûter des quantités différentes](#why-the-same-idea-can-cost-different-amounts)
    *   [Comptez les tokens avant l’envoi](#count-tokens-before-you-send)
    *   [Comment les tokens apparaissent ailleurs](#how-tokens-show-up-elsewhere)

◎ Français ⌄

Language

[English](/lugha-api-docs/tokens.html)[Français✓](/lugha-api-docs/fr/tokens.html)[Português](/lugha-api-docs/pt/tokens.html)[Kiswahili](/lugha-api-docs/sw/tokens.html)[Zulu](/lugha-api-docs/zu/tokens.html)[Yorùbá](/lugha-api-docs/yo/tokens.html)[العربية](/lugha-api-docs/ar/tokens.html)