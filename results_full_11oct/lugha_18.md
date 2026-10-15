Decisões de documentação - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Início rápido](quickstart.html)
*   [Autenticação](authentication.html)
*   [Tokens e idiomas](tokens.html)
*   [Erros](errors.html)
*   [Lista de verificação de produção](production.html)
*   [Referência da API](api-reference.html)
*   [Decisões de documentação](#)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/documentation-decisions.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/documentation-decisions.md "Edit this page")

# Decisões de documentação[¶](#documentation-decisions "Link to this heading")

Escrevi estas páginas como um exemplo de como documento uma API para desenvolvedores. Esta página explica as escolhas feitas, para que você possa avaliar tanto meu raciocínio quanto minha escrita.

## Por que o guia de início rápido vem primeiro[¶](#why-the-quickstart-comes-first "Link to this heading")

Quem está avaliando uma API quer ter certeza de que ela funciona antes de ler qualquer outra coisa. O guia de início rápido coloca uma requisição real em funcionamento em poucos minutos e, em seguida, explica cada campo da resposta. Todas as outras páginas apontam de volta para ele.

## Por que os exemplos são arquivos reais[¶](#why-the-examples-are-real-files "Link to this heading")

O código destas páginas vem diretamente da pasta `examples`. Executei cada exemplo contra o serviço em execução: curl, Python e JavaScript. A documentação mostra exatamente o código que foi executado, sem uma segunda cópia que possa ficar desatualizada. Código de exemplo que se distancia da documentação é uma das formas mais comuns de fazer com que a documentação para desenvolvedores deixe de ser confiável.

## Por que os erros têm sua própria página[¶](#why-errors-get-their-own-page "Link to this heading")

Os erros são onde os desenvolvedores passam a maior parte do tempo de depuração. Toda falha usa a mesma estrutura, com um `type` para determinar o fluxo, uma `message` para as pessoas e um `request_id` para o suporte. A tabela indica quais erros justificam uma nova tentativa, pois essa é a pergunta que um desenvolvedor realmente tem naquele momento.

## Por que a referência é gerada[¶](#why-the-reference-is-generated "Link to this heading")

A referência da API vem de `openapi/openapi.yaml`, e esse arquivo é exportado a partir do código do serviço. A verificação de integração contínua falha se o arquivo estiver desatualizado. Prefiro explicar a API em texto e deixar uma ferramenta listar os parâmetros, porque copiar parâmetros manualmente é uma das formas pelas quais as referências acabam ficando incorretas.

## Por que o modelo é um stub[¶](#why-the-model-is-a-stub "Link to this heading")

Não tenho um modelo real, e inventar um comportamento que não posso verificar tornaria esta documentação pouco confiável. O stub retorna texto previsível, portanto cada resposta nestas páginas é exatamente o que você obtém ao executar a requisição. O tokenizer é simples pelo mesmo motivo, e a página de tokens deixa isso claro.

## Por que tokens e regiões recebem atenção[¶](#why-tokens-and-regions-get-attention "Link to this heading")

Para desenvolvedores que trabalham com línguas africanas, duas perguntas aparecem logo no início: quantos tokens o texto utilizará e onde os dados serão processados. Adicionei um endpoint de contagem de tokens e um parâmetro `region` para dar a essas questões um espaço na documentação. Essas são escolhas de design ilustrativas para este exemplo, não afirmações sobre qualquer serviço real.

## O que deixei de fora de propósito[¶](#what-i-left-out-on-purpose "Link to this heading")

Deixei de fora o streaming, os pacotes oficiais de SDK, faturamento e paginação. Um pequeno conjunto de páginas bem feito é mais útil do que um grande conjunto produzido rapidamente. Streaming seria minha próxima adição, porque muda a forma como um guia de início rápido é estruturado.

## O que eu faria com um produto real[¶](#what-i-would-do-with-a-real-product "Link to this heading")

Eu trabalharia com os engenheiros e leria o código antes de escrever uma palavra. Executaria cada exemplo pessoalmente e usaria tickets de suporte e dados de uso para decidir o que documentar primeiro. Também manteria um changelog para que os desenvolvedores possam ver o que mudou entre as versões.

On this page

*   [Decisões de documentação](#)
    *   [Por que o guia de início rápido vem primeiro](#why-the-quickstart-comes-first)
    *   [Por que os exemplos são arquivos reais](#why-the-examples-are-real-files)
    *   [Por que os erros têm sua própria página](#why-errors-get-their-own-page)
    *   [Por que a referência é gerada](#why-the-reference-is-generated)
    *   [Por que o modelo é um stub](#why-the-model-is-a-stub)
    *   [Por que tokens e regiões recebem atenção](#why-tokens-and-regions-get-attention)
    *   [O que deixei de fora de propósito](#what-i-left-out-on-purpose)
    *   [O que eu faria com um produto real](#what-i-would-do-with-a-real-product)

◎ Português ⌄

Language

[English](/lugha-api-docs/documentation-decisions.html)[Français](/lugha-api-docs/fr/documentation-decisions.html)[Português✓](/lugha-api-docs/pt/documentation-decisions.html)[Kiswahili](/lugha-api-docs/sw/documentation-decisions.html)[Zulu](/lugha-api-docs/zu/documentation-decisions.html)[Yorùbá](/lugha-api-docs/yo/documentation-decisions.html)[العربية](/lugha-api-docs/ar/documentation-decisions.html)