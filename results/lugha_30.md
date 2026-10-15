Documentation decisions - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Quickstart](quickstart.html)
*   [Authentication](authentication.html)
*   [Tokens and languages](tokens.html)
*   [Errors](errors.html)
*   [Production checklist](production.html)
*   [API reference](api-reference.html)
*   [Documentation decisions](#)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/documentation-decisions.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/documentation-decisions.md "Edit this page")

# Documentation decisions[¶](#documentation-decisions "Link to this heading")

I wrote these pages as a sample of how I document an API for developers. This page explains the choices, so you can judge my thinking as well as my writing.

## Why the quickstart comes first[¶](#why-the-quickstart-comes-first "Link to this heading")

Someone evaluating an API wants proof that it works before they read anything else. The quickstart gets a real request running in a few minutes, then explains every field in the response. Every other page links back to it.

## Why the examples are real files[¶](#why-the-examples-are-real-files "Link to this heading")

The code on these pages is pulled straight from the `examples` folder. I ran each one against the running service: curl, Python and JavaScript. The docs show exactly the code that ran, and there is no second copy to go stale. Sample code that drifts away from the docs is one of the most common ways developer documentation stops being trusted.

## Why errors get their own page[¶](#why-errors-get-their-own-page "Link to this heading")

Errors are where developers spend most of their debugging time. Every failure uses one shape, with a `type` to branch on, a `message` for people and a `request_id` for support. The table says which errors are worth retrying, because that is the question a developer actually has at that moment.

## Why the reference is generated[¶](#why-the-reference-is-generated "Link to this heading")

The API reference comes from `openapi/openapi.yaml`, and that file is exported from the service code. The continuous integration check fails if the file is out of date. I would rather explain the API in prose and let a tool list the parameters, because copying parameters by hand is how references end up wrong.

## Why the model is a stub[¶](#why-the-model-is-a-stub "Link to this heading")

I do not have a real model, and inventing behaviour I cannot verify would make these docs untrustworthy. The stub returns predictable text, so every response on these pages is exactly what you get if you run the request. The tokenizer is simple for the same reason, and the tokens page says so plainly.

## Why tokens and regions get attention[¶](#why-tokens-and-regions-get-attention "Link to this heading")

For developers building in African languages, two questions come up early: how many tokens their text will use, and where their data is processed. I added a token counting endpoint and a `region` parameter to give those questions a place in the documentation. They are illustrative design choices for this sample, not claims about any real service.

## What I left out on purpose[¶](#what-i-left-out-on-purpose "Link to this heading")

I left out streaming, official SDK packages, billing and pagination. A small set of pages done properly is more useful than a large set done quickly. Streaming would be my next addition, because it changes what a quickstart looks like.

## What I would do with a real product[¶](#what-i-would-do-with-a-real-product "Link to this heading")

I would sit with the engineers and read the code before writing a word. I would run every example myself, and I would use support tickets and usage data to decide what to document first. I would also keep a changelog, so developers can see what changed between versions.

On this page

*   [Documentation decisions](#)
    *   [Why the quickstart comes first](#why-the-quickstart-comes-first)
    *   [Why the examples are real files](#why-the-examples-are-real-files)
    *   [Why errors get their own page](#why-errors-get-their-own-page)
    *   [Why the reference is generated](#why-the-reference-is-generated)
    *   [Why the model is a stub](#why-the-model-is-a-stub)
    *   [Why tokens and regions get attention](#why-tokens-and-regions-get-attention)
    *   [What I left out on purpose](#what-i-left-out-on-purpose)
    *   [What I would do with a real product](#what-i-would-do-with-a-real-product)

◎ English ⌄

Language

[English✓](/lugha-api-docs/documentation-decisions.html)[Français](/lugha-api-docs/fr/documentation-decisions.html)[Português](/lugha-api-docs/pt/documentation-decisions.html)[Kiswahili](/lugha-api-docs/sw/documentation-decisions.html)[Zulu](/lugha-api-docs/zu/documentation-decisions.html)[Yorùbá](/lugha-api-docs/yo/documentation-decisions.html)[العربية](/lugha-api-docs/ar/documentation-decisions.html)