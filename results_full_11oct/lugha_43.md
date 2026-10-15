Àkójọ ìṣàyẹ̀wò production - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ìbẹ̀rẹ̀ kíákíá](quickstart.html)
*   [Ìmúdájú](authentication.html)
*   [Àwọn token àti àwọn èdè](tokens.html)
*   [Àṣìṣe](errors.html)
*   [Àkójọ ìṣàyẹ̀wò production](#)
*   [Ìtọ́kasí API](api-reference.html)
*   [Àwọn ìpinnu lórí ìwé àlàyé](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/production.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/production.md "Edit this page")

Àkójọ ìṣàyẹ̀wò production[¶](#production-checklist "Link to this heading")
==========================================================================

Ṣe àyẹ̀wò àkójọ yìí kí o tó tu ohun èlò náà jáde. Ohun kọ̀ọ̀kan nínú rẹ̀ wá láti inú ohun tí ó lè lọ níṣòro nínú integrations gidi.

Ṣáájú deployment[¶](#before-you-deploy "Link to this heading")
--------------------------------------------------------------

*   Fi àwọn API keys pamọ́ sínú environment variables tàbí secrets manager, kò yẹ kí wọ́n wà nínú source code.
    
*   Má ṣe fi key hàn rí nínú browser tàbí mobile app. Pe API náà láti inú server tirẹ.
    
*   Ṣètò timeout fún gbogbo request. Láìsí rẹ̀, connection tí ó dúró lè mú application rẹ dúró.
    
*   Gbìyànjú `429` àti `500` responses àti network failures lẹ́ẹ̀kansi. Má ṣe gbìyànjú àwọn `4xx` errors mìíràn lẹ́ẹ̀kansi.
    
*   Dúró de `Retry-After` lórí `429`, kí o sì lo exponential backoff pẹ̀lú random jitter díẹ̀ fún gbogbo ohun mìíràn.
    
*   Ṣe log `request_id` ti gbogbo request tí ó kuna kí support lè rí i.
    
*   Má ṣe log prompts tàbí responses. Wọ́n lè ní data ti ara ẹni nínú.
    
*   Ṣàyẹ̀wò `finish_reason`. Iye `length` túmọ̀ sí pé a gé response náà kúrò.
    
*   Ṣàkọsílẹ̀ `usage.total_tokens` kí o lè rí iye tí feature kọ̀ọ̀kan ń lò.
    
*   Yan `region` pẹ̀lú ète, kí o sì jẹ́rìí pé header `X-Data-Region` bá ohun tí o retí mu.
    
*   Ṣàkóso `model_not_found`. Má ṣe rò pé model ID kan yóò wà títí láé. Ṣàkójọ àwọn models nígbà tí eto bá bẹ̀rẹ̀ bí o bá lè ṣe bẹ́ẹ̀.
    
*   Ṣàbójútó iye àkókò tí requests ń gba, kí o sì fi ìkìlọ̀ ránṣẹ́ nígbà tí wọ́n bá ń lọ́ra síi.
    

Client kan tí ó tẹ̀lé àkójọ náà[¶](#a-client-that-follows-the-list "Link to this heading")
------------------------------------------------------------------------------------------

Repository náà ní Python client kékeré kan tí ó bo àwọn ohun tí ó kan timeout, retry, backoff àti logging. Èyí ni request method rẹ̀.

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

Àwọn ìpinnu díẹ̀ tí ó yẹ ká mẹ́nu kàn:

*   Ó máa ń dáwọ́ dúró lẹ́sẹ̀kẹsẹ̀ bí server bá béèrè fún ìdúró tó ju `max_retry_wait` lọ. Request tí ó dí fún ìṣẹ́jú kan sábà máa ń burú ju failure tí ó ṣe kedere lọ.
    
*   Ó ń log status, error type àti request ID. Kò ṣe log prompt tàbí response rí.
    
*   Ó ń gbìyànjú lẹ́ẹ̀kansi fún àwọn statuses tó wà nínú `RETRYABLE_STATUS` nìkan. `400` kò ní ṣàṣeyọrí ní ìgbìyànjú kejì, nítorí náà client náà máa ń gbé e sókè lẹ́sẹ̀kẹsẹ̀.
    

On this page

*   [Àkójọ ìṣàyẹ̀wò production](#)
    *   [Ṣáájú deployment](#before-you-deploy)
    *   [Client kan tí ó tẹ̀lé àkójọ náà](#a-client-that-follows-the-list)

◎ Yorùbá ⌄

Language

[English](/lugha-api-docs/production.html)[Français](/lugha-api-docs/fr/production.html)[Português](/lugha-api-docs/pt/production.html)[Kiswahili](/lugha-api-docs/sw/production.html)[Zulu](/lugha-api-docs/zu/production.html)[Yorùbá✓](/lugha-api-docs/yo/production.html)[العربية](/lugha-api-docs/ar/production.html)