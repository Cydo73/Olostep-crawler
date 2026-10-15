Liste de contrôle de production - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Démarrage rapide](quickstart.html)
*   [Authentification](authentication.html)
*   [Tokens et langues](tokens.html)
*   [Erreurs](errors.html)
*   [Liste de contrôle de production](#)
*   [Référence de l’API](api-reference.html)
*   [Décisions de documentation](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/production.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/production.md "Edit this page")

# Liste de contrôle de production[¶](#production-checklist "Lien vers cette rubrique")

Parcourez cette liste avant la mise en production. Chaque élément correspond à un problème qui peut survenir dans des intégrations réelles.

## Avant le déploiement[¶](#before-you-deploy "Lien vers cette rubrique")

*   Stockez les clés API dans des variables d’environnement ou un gestionnaire de secrets, jamais dans le code source.
    
*   N’exposez jamais une clé dans un navigateur ou une application mobile. Appelez l’API depuis votre propre serveur.
    
*   Définissez un délai d’expiration pour chaque requête. Sans cela, une connexion bloquée peut suspendre votre application.
    
*   Réessayez les réponses `429` et `500` ainsi que les erreurs réseau. Ne réessayez pas les autres erreurs `4xx`.
    
*   Attendez `Retry-After` après un `429` et utilisez une temporisation exponentielle avec une légère variation aléatoire pour tout le reste.
    
*   Consignez le `request_id` de chaque requête échouée afin que le support puisse la retrouver.
    
*   Ne consignez pas les prompts ni les réponses. Ils peuvent contenir des données personnelles.
    
*   Vérifiez `finish_reason`. Une valeur `length` signifie que la réponse a été tronquée.
    
*   Enregistrez `usage.total_tokens` afin de voir combien chaque fonctionnalité utilise de jetons.
    
*   Choisissez la `region` intentionnellement et vérifiez que l’en-tête `X-Data-Region` correspond à ce que vous attendez.
    
*   Gérez `model_not_found`. Ne supposez pas qu’un ID de modèle existera indéfiniment. Listez les modèles au démarrage si possible.
    
*   Surveillez la durée des requêtes et déclenchez une alerte lorsqu’elles ralentissent.
    

## Un client qui suit la liste[¶](#a-client-that-follows-the-list "Lien vers cette rubrique")

Le dépôt contient un petit client Python qui couvre les délais d’expiration, les nouvelles tentatives, la temporisation et la journalisation. Voici sa méthode de requête.

    def \_post(self, path: str, body: dict) \-> dict:
        for attempt in range(self.max\_retries + 1):
            try:
                response \= self.session.post(
                    f"{self.base\_url}{path}",
                    headers\={"Authorization": f"Bearer {self.api\_key}"},
                    json\=body,
                    timeout\=self.timeout,
                )
            except requests.exceptions.RequestException as exc:
                \# Network failures and timeouts are worth retrying.
                if attempt \== self.max\_retries:
                    raise
                self.\_sleep(attempt, None, f"network error {type(exc).\_\_name\_\_}")
                continue

            if response.status\_code < 400:
                return response.json()

            error \= response.json().get("error", {})
            failure \= LughaError(
                response.status\_code,
                error.get("type", "unknown"),
                error.get("message", ""),
                error.get("request\_id", response.headers.get("X-Request-ID", "unknown")),
            )
            log.warning("Request failed: status=%s type=%s request\_id=%s", failure.status, failure.error\_type, failure.request\_id)

            if response.status\_code not in RETRYABLE\_STATUS or attempt \== self.max\_retries:
                raise failure

            retry\_after \= response.headers.get("Retry-After")
            if retry\_after and float(retry\_after) \> self.max\_retry\_wait:
                raise failure
            self.\_sleep(attempt, retry\_after, f"status {response.status\_code}")

        raise RuntimeError("unreachable")

Quelques choix qui méritent d’être soulignés :

*   Il abandonne immédiatement si le serveur demande d’attendre plus longtemps que `max_retry_wait`. Une requête qui reste bloquée pendant une minute est généralement pire qu’un échec explicite.
    
*   Il consigne le statut, le type d’erreur et l’ID de la requête. Il ne consigne jamais le prompt ni la réponse.
    
*   Il ne réessaie que les statuts présents dans `RETRYABLE_STATUS`. Un `400` ne réussira pas lors d’une seconde tentative, le client le signale donc immédiatement.
    

On this page

*   [Liste de contrôle de production](#)
    *   [Avant le déploiement](#before-you-deploy)
    *   [Un client qui suit la liste](#a-client-that-follows-the-list)

◎ Français ⌄

Language

[English](/lugha-api-docs/production.html)[Français✓](/lugha-api-docs/fr/production.html)[Português](/lugha-api-docs/pt/production.html)[Kiswahili](/lugha-api-docs/sw/production.html)[Zulu](/lugha-api-docs/zu/production.html)[Yorùbá](/lugha-api-docs/yo/production.html)[العربية](/lugha-api-docs/ar/production.html)