Autenticação - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Início rápido](quickstart.html)
*   [Autenticação](#)
*   [Tokens e idiomas](tokens.html)
*   [Erros](errors.html)
*   [Lista de verificação de produção](production.html)
*   [Referência da API](api-reference.html)
*   [Decisões de documentação](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/authentication.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/authentication.md "Edit this page")

# Autenticação[¶](#authentication "Link to this heading")

Todos os endpoints, exceto `/health`, precisam de uma chave de API. Envie-a no cabeçalho `Authorization` como um token Bearer.

Authorization: Bearer YOUR\_API\_KEY

A chave pública de demonstração é `lugha_demo_key`. Ela é compartilhada e possui limite de requisições, portanto use-a apenas para testes e para nenhuma outra finalidade.

## Mantenha sua chave fora do código[¶](#keep-your-key-out-of-your-code "Link to this heading")

Leia a chave a partir de uma variável de ambiente.

import os

api\_key \= os.environ\["LUGHA\_API\_KEY"\]

Três regras ajudam a manter as chaves seguras.

*   Nunca faça commit de uma chave no controle de versão. Adicione ao `.gitignore` qualquer arquivo que contenha uma chave, como `.env`.
    
*   Nunca coloque uma chave em código executado em um navegador ou aplicativo móvel. Qualquer pessoa pode lê-la. Em vez disso, chame a API a partir do seu próprio servidor.
    
*   Nunca cole uma chave em uma mensagem para o suporte. Em vez disso, envie o `request_id` presente no erro.
    

## Faça a rotação das chaves sem indisponibilidade[¶](#rotate-keys-without-downtime "Link to this heading")

O serviço aceita mais de uma chave ao mesmo tempo. Para fazer a rotação:

1.  Adicione a nova chave junto com a antiga.
    
2.  Faça o deploy das suas aplicações usando a nova chave.
    
3.  Remova a chave antiga quando nada mais a estiver usando.
    

Se uma chave for exposta, remova-a imediatamente e gere uma nova.

## Erros de autenticação[¶](#authentication-errors "Link to this heading")

As duas falhas de autenticação retornam o status `401`.

`type`

Causa

O que fazer

`authentication_required`

O cabeçalho `Authorization` está ausente ou não começa com `Bearer`.

Adicione o cabeçalho no formato mostrado acima.

`invalid_api_key`

O cabeçalho está no formato correto, mas a chave não é reconhecida.

Verifique erros de digitação, espaços extras e chaves expiradas.

Não tente novamente uma requisição que retorna `401`. A mesma requisição falhará da mesma maneira.

{
  "error": {
    "type": "authentication\_required",
    "message": "Send your API key in the Authorization header as: Bearer YOUR\_API\_KEY.",
    "request\_id": "req\_cd80844c370a"
  }
}

On this page

*   [Autenticação](#)
    *   [Mantenha sua chave fora do código](#keep-your-key-out-of-your-code)
    *   [Faça a rotação das chaves sem indisponibilidade](#rotate-keys-without-downtime)
    *   [Erros de autenticação](#authentication-errors)

◎ Português ⌄

Language

[English](/lugha-api-docs/authentication.html)[Français](/lugha-api-docs/fr/authentication.html)[Português✓](/lugha-api-docs/pt/authentication.html)[Kiswahili](/lugha-api-docs/sw/authentication.html)[Zulu](/lugha-api-docs/zu/authentication.html)[Yorùbá](/lugha-api-docs/yo/authentication.html)[العربية](/lugha-api-docs/ar/authentication.html)