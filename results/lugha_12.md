Orodha ya ukaguzi wa production - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Mwanzo wa haraka](quickstart.html)
*   [Uthibitishaji](authentication.html)
*   [Tokeni na lugha](tokens.html)
*   [Makosa](errors.html)
*   [Orodha ya ukaguzi wa production](#)
*   [Marejeleo ya API](api-reference.html)
*   [Maamuzi ya nyaraka](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/production.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/production.md "Edit this page")

# Orodha ya ukaguzi wa production[¶](#production-checklist "Link to this heading")

Pitia orodha hii kabla ya kupeleka huduma production. Kila kipengele kinatokana na jambo ambalo linaweza kwenda vibaya katika integrations halisi.

## Kabla ya ku-deploy[¶](#before-you-deploy "Link to this heading")

*   Hifadhi API keys kwenye environment variables au secrets manager, kamwe si kwenye source code.
    
*   Usiwahi kuweka key wazi kwenye browser au mobile app. Ita API kutoka kwenye server yako mwenyewe.
    
*   Weka timeout kwenye kila request. Bila timeout, connection iliyokwama inaweza kusimamisha application yako.
    
*   Jaribu tena responses za `429` na `500` pamoja na network failures. Usijaribu tena errors nyingine za `4xx`.
    
*   Subiri `Retry-After` kwenye `429`, na tumia exponential backoff pamoja na random jitter kidogo kwa kila kitu kingine.
    
*   Hifadhi kwenye log `request_id` ya kila request iliyoshindwa ili support iweze kuipata.
    
*   Usihifadhi prompts au responses kwenye log. Zinaweza kuwa na data ya kibinafsi.
    
*   Angalia `finish_reason`. Thamani ya `length` inamaanisha response ilikatizwa.
    
*   Hifadhi `usage.total_tokens` ili uweze kuona kila feature inatumia kiasi gani.
    
*   Chagua `region` kwa makusudi na uthibitishe kuwa header ya `X-Data-Region` inalingana na unachotarajia.
    
*   Shughulikia `model_not_found`. Usidhani kuwa model ID itaendelea kuwepo milele. Orodhesha models wakati wa kuanza ikiwa unaweza.
    
*   Fuatilia requests zinachukua muda gani, na toa alert zinapoanza kuwa polepole.
    

## Client inayofuata orodha[¶](#a-client-that-follows-the-list "Link to this heading")

Repository ina Python client ndogo inayoshughulikia timeout, retry, backoff na logging. Hii ndiyo request method yake.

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

Baadhi ya maamuzi yanayofaa kuangaziwa:

*   Inakata mara moja ikiwa server itaomba usubiri zaidi ya `max_retry_wait`. Request inayokwama kwa dakika moja kwa kawaida ni mbaya zaidi kuliko failure iliyo wazi.
    
*   Inahifadhi status, error type na request ID kwenye log. Haihifadhi prompt au response kwenye log kamwe.
    
*   Inajaribu tena statuses zilizo kwenye `RETRYABLE_STATUS` pekee. `400` haitafanikiwa kwenye jaribio la pili, kwa hiyo client inatoa error hiyo mara moja.
    

On this page

*   [Orodha ya ukaguzi wa production](#)
    *   [Kabla ya ku-deploy](#before-you-deploy)
    *   [Client inayofuata orodha](#a-client-that-follows-the-list)

◎ Kiswahili ⌄

Language

[English](/lugha-api-docs/production.html)[Français](/lugha-api-docs/fr/production.html)[Português](/lugha-api-docs/pt/production.html)[Kiswahili✓](/lugha-api-docs/sw/production.html)[Zulu](/lugha-api-docs/zu/production.html)[Yorùbá](/lugha-api-docs/yo/production.html)[العربية](/lugha-api-docs/ar/production.html)