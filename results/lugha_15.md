Lista de verificação de produção - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Início rápido](quickstart.html)
*   [Autenticação](authentication.html)
*   [Tokens e idiomas](tokens.html)
*   [Erros](errors.html)
*   [Lista de verificação de produção](#)
*   [Referência da API](api-reference.html)
*   [Decisões de documentação](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/production.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/production.md "Edit this page")

# Lista de verificação de produção[¶](#production-checklist "Link to this heading")

Percorra esta lista antes de colocar o produto em produção. Cada item vem de algo que pode dar errado em integrações reais.

## Antes de fazer o deploy[¶](#before-you-deploy "Link to this heading")

*   Armazene as chaves de API em variáveis de ambiente ou em um gerenciador de segredos, nunca no código-fonte.
    
*   Nunca exponha uma chave em um navegador ou aplicativo móvel. Chame a API a partir do seu próprio servidor.
    
*   Defina um tempo limite para cada solicitação. Sem ele, uma conexão travada pode deixar seu aplicativo bloqueado.
    
*   Tente novamente as respostas `429` e `500` e as falhas de rede. Não tente novamente outros erros `4xx`.
    
*   Aguarde `Retry-After` em um `429` e use espera exponencial com uma pequena variação aleatória para todo o resto.
    
*   Registre o `request_id` de cada solicitação com falha para que o suporte possa encontrá-la.
    
*   Não registre prompts nem respostas. Eles podem conter dados pessoais.
    
*   Verifique `finish_reason`. Um valor `length` significa que a resposta foi interrompida.
    
*   Registre `usage.total_tokens` para que você possa ver quanto cada recurso utiliza.
    
*   Escolha a `region` de forma intencional e confirme se o cabeçalho `X-Data-Region` corresponde ao esperado.
    
*   Trate `model_not_found`. Não presuma que um ID de modelo existirá para sempre. Liste os modelos na inicialização, se possível.
    
*   Monitore quanto tempo as solicitações levam e gere um alerta quando elas ficarem mais lentas.
    

## Um cliente que segue a lista[¶](#a-client-that-follows-the-list "Link to this heading")

O repositório inclui um pequeno cliente Python que cobre os itens de tempo limite, novas tentativas, espera progressiva e registro. Este é o método de solicitação.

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

Algumas escolhas que vale a pena destacar:

*   Ele desiste imediatamente se o servidor solicitar uma espera maior que `max_retry_wait`. Uma solicitação bloqueada por um minuto geralmente é pior do que uma falha clara.
    
*   Ele registra o status, o tipo de erro e o ID da solicitação. Nunca registra o prompt nem a resposta.
    
*   Ele só tenta novamente os status presentes em `RETRYABLE_STATUS`. Um `400` não terá sucesso em uma segunda tentativa, portanto o cliente o sinaliza imediatamente.
    

On this page

*   [Lista de verificação de produção](#)
    *   [Antes de fazer o deploy](#before-you-deploy)
    *   [Um cliente que segue a lista](#a-client-that-follows-the-list)

◎ Português ⌄

Language

[English](/lugha-api-docs/production.html)[Français](/lugha-api-docs/fr/production.html)[Português✓](/lugha-api-docs/pt/production.html)[Kiswahili](/lugha-api-docs/sw/production.html)[Zulu](/lugha-api-docs/zu/production.html)[Yorùbá](/lugha-api-docs/yo/production.html)[العربية](/lugha-api-docs/ar/production.html)