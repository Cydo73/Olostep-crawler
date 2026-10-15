Production checklist - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Quickstart](quickstart.html)
*   [Authentication](authentication.html)
*   [Tokens and languages](tokens.html)
*   [Errors](errors.html)
*   [Production checklist](#)
*   [API reference](api-reference.html)
*   [Documentation decisions](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/production.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/production.md "Edit this page")

# Production checklist[¶](#production-checklist "Link to this heading")

Work through this list before you ship. Each item comes from something that goes wrong in real integrations.

## Before you deploy[¶](#before-you-deploy "Link to this heading")

*   Store API keys in environment variables or a secrets manager, never in source code.
    
*   Never expose a key in a browser or mobile app. Call the API from your own server.
    
*   Set a timeout on every request. Without one, a stalled connection can hang your application.
    
*   Retry `429` and `500` responses and network failures. Do not retry other `4xx` errors.
    
*   Wait for `Retry-After` on a `429`, and use exponential backoff with a little random jitter for everything else.
    
*   Log the `request_id` of every failed request so support can find it.
    
*   Do not log prompts or responses. They may contain personal data.
    
*   Check `finish_reason`. A value of `length` means the response was cut off.
    
*   Record `usage.total_tokens` so you can see how much each feature uses.
    
*   Choose the `region` on purpose and confirm the `X-Data-Region` header matches what you expect.
    
*   Handle `model_not_found`. Do not assume a model ID will exist forever. List models at startup if you can.
    
*   Monitor how long requests take, and alert when they get slower.
    

## A client that follows the list[¶](#a-client-that-follows-the-list "Link to this heading")

The repository includes a small Python client that covers the timeout, retry, backoff and logging items. This is its request method.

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

A few choices worth pointing out:

*   It gives up straight away if the server asks for a wait longer than `max_retry_wait`. A request that blocks for a minute is usually worse than a clear failure.
    
*   It logs the status, error type and request ID. It never logs the prompt or the response.
    
*   It only retries statuses in `RETRYABLE_STATUS`. A `400` will not succeed on a second attempt, so the client raises it at once.
    

On this page

*   [Production checklist](#)
    *   [Before you deploy](#before-you-deploy)
    *   [A client that follows the list](#a-client-that-follows-the-list)

◎ English ⌄

Language

[English✓](/lugha-api-docs/production.html)[Français](/lugha-api-docs/fr/production.html)[Português](/lugha-api-docs/pt/production.html)[Kiswahili](/lugha-api-docs/sw/production.html)[Zulu](/lugha-api-docs/zu/production.html)[Yorùbá](/lugha-api-docs/yo/production.html)[العربية](/lugha-api-docs/ar/production.html)