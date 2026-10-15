Uhlu lokuhlola lwe-production - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ukuqalisa ngokushesha](quickstart.html)
*   [Ukuqinisekiswa](authentication.html)
*   [Ama-token nezilimi](tokens.html)
*   [Amaphutha](errors.html)
*   [Uhlu lokuhlola lwe-production](#)
*   [Ireferensi ye-API](api-reference.html)
*   [Izinqumo zedokhumenti](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/production.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/production.md "Edit this page")

# Uhlu lokuhlola lwe-production[¶](#production-checklist "Link to this heading")

Sebenzisa lolu hlu ngaphambi kokuthi ukhiphe uhlelo. Into ngayinye isuselwa kokuthile okungahamba kabi kuma-integration angempela.

## Ngaphambi kokuthi u-deploy[¶](#before-you-deploy "Link to this heading")

*   Gcina ama-API keys kuma-environment variables noma ku-secrets manager, hhayi ku-source code.
    
*   Ungalokothi uveze i-key ku-browser noma ku-mobile app. Shayela i-API ku-server yakho.
    
*   Setha i-timeout kuyo yonke i-request. Ngaphandle kwayo, i-connection emile ingamisa uhlelo lwakho.
    
*   Zama futhi ama-response `429` kanye `500` nama-network failures. Ungazami futhi amanye ama-error e-`4xx`.
    
*   Linda i-`Retry-After` ku-`429`, bese usebenzisa i-exponential backoff ene-random jitter encane kukho konke okunye.
    
*   Faka i-`request_id` yawo wonke ama-request ahlulekile kuma-log ukuze i-support ikwazi ukuwuthola.
    
*   Ungafaki ama-prompts noma ama-responses kuma-log. Angase aqukathe ulwazi lomuntu siqu.
    
*   Hlola i-`finish_reason`. Inani elithi `length` lisho ukuthi i-response inqanyuliwe.
    
*   Qopha i-`usage.total_tokens` ukuze ubone ukuthi i-feature ngayinye isebenzisa okungakanani.
    
*   Khetha i-`region` ngenhloso futhi uqinisekise ukuthi i-header `X-Data-Region` ihambisana nalokho okulindele.
    
*   Phatha i-`model_not_found`. Ungacabangi ukuthi i-model ID izohlala ikhona unomphela. Bhala uhlu lwama-model ngesikhathi sokuqala uma ukwazi.
    
*   Qapha ukuthi ama-request athatha isikhathi esingakanani, futhi thumela isaziso uma eqala ukuthatha isikhathi eside.
    

## I-client elandela lolu hlu[¶](#a-client-that-follows-the-list "Link to this heading")

I-repository ine-Python client encane ehlanganisa izinto ze-timeout, retry, backoff kanye ne-logging. Lena indlela yayo ye-request.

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

Nazi ezinye izinqumo okufanele ziphawulwe:

*   Iyeka ngokushesha uma i-server icela ukuthi kulindwe isikhathi eside kune-`max_retry_wait`. I-request evinjelwe umzuzu ngokuvamile iba yimbi kunokwehluleka okucacile.
    
*   Ifaka i-status, i-error type kanye ne-request ID kuma-log. Ayilokothi ifake i-prompt noma i-response kuma-log.
    
*   Iphinda izame kuphela ama-status aku-`RETRYABLE_STATUS`. I-`400` ngeke iphumelele ekuzameni kwesibili, ngakho i-client iyiphakamisa ngokushesha.
    

On this page

*   [Uhlu lokuhlola lwe-production](#)
    *   [Ngaphambi kokuthi u-deploy](#before-you-deploy)
    *   [I-client elandela lolu hlu](#a-client-that-follows-the-list)

◎ Zulu ⌄

Language

[English](/lugha-api-docs/production.html)[Français](/lugha-api-docs/fr/production.html)[Português](/lugha-api-docs/pt/production.html)[Kiswahili](/lugha-api-docs/sw/production.html)[Zulu✓](/lugha-api-docs/zu/production.html)[Yorùbá](/lugha-api-docs/yo/production.html)[العربية](/lugha-api-docs/ar/production.html)