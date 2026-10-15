Maamuzi ya nyaraka - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Mwanzo wa haraka](quickstart.html)
*   [Uthibitishaji](authentication.html)
*   [Tokeni na lugha](tokens.html)
*   [Makosa](errors.html)
*   [Orodha ya ukaguzi wa production](production.html)
*   [Marejeleo ya API](api-reference.html)
*   [Maamuzi ya nyaraka](#)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/documentation-decisions.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/documentation-decisions.md "Edit this page")

# Maamuzi ya nyaraka[¶](#documentation-decisions "Link to this heading")

Niliandika kurasa hizi kama mfano wa jinsi ninavyoandika nyaraka za API kwa ajili ya developers. Ukurasa huu unaeleza maamuzi niliyofanya, ili uweze kutathmini namna ninavyofikiri pamoja na jinsi ninavyoandika.

## Kwa nini quickstart inakuja kwanza[¶](#why-the-quickstart-comes-first "Link to this heading")

Mtu anayekagua API anataka uthibitisho kwamba inafanya kazi kabla ya kusoma kitu kingine. Quickstart inawezesha request halisi kuanza kufanya kazi ndani ya dakika chache, kisha inaeleza kila field katika response. Kila ukurasa mwingine unaunganisha tena na ukurasa huo.

## Kwa nini mifano ni faili halisi[¶](#why-the-examples-are-real-files "Link to this heading")

Code iliyo kwenye kurasa hizi inatoka moja kwa moja kwenye folda ya `examples`. Niliendesha kila mfano dhidi ya service inayofanya kazi: curl, Python na JavaScript. Nyaraka zinaonyesha code ileile iliyotekelezwa, na hakuna nakala ya pili inayoweza kupitwa na wakati. Sample code inayotofautiana na nyaraka ni mojawapo ya sababu zinazofanya nyaraka za developers zipoteze uaminifu.

## Kwa nini errors zina ukurasa wake[¶](#why-errors-get-their-own-page "Link to this heading")

Errors ndizo sehemu ambayo developers hutumia muda wao mwingi wa debugging. Kila failure hutumia muundo mmoja, wenye `type` ya kuamua hatua inayofuata, `message` kwa ajili ya watu na `request_id` kwa ajili ya support. Jedwali linaonyesha ni errors zipi zinafaa kujaribiwa tena, kwa sababu hilo ndilo swali ambalo developer huwa nalo wakati huo.

## Kwa nini reference inazalishwa[¶](#why-the-reference-is-generated "Link to this heading")

API reference inatoka kwenye `openapi/openapi.yaml`, na faili hiyo hutolewa kutoka kwenye code ya service. Ukaguzi wa continuous integration hushindwa ikiwa faili hiyo haijasasishwa. Ningependelea kueleza API kwa maandishi na kuacha tool iorodheshe parameters, kwa sababu kunakili parameters kwa mkono ndiko kunakosababisha references kuwa na makosa.

## Kwa nini model ni stub[¶](#why-the-model-is-a-stub "Link to this heading")

Sina model halisi, na kubuni tabia ambayo siwezi kuithibitisha kungefanya nyaraka hizi zisiwe za kuaminika. Stub inarudisha text inayotabirika, hivyo kila response kwenye kurasa hizi ni sawa kabisa na utakayopata ukiendesha request. Tokenizer ni rahisi kwa sababu hiyo hiyo, na ukurasa wa tokens unasema hivyo wazi.

## Kwa nini tokens na regions zimepewa kipaumbele[¶](#why-tokens-and-regions-get-attention "Link to this heading")

Kwa developers wanaojenga mifumo kwa lugha za Kiafrika, maswali mawili huibuka mapema: maandishi yao yatatumia tokens ngapi, na data yao itachakatwa wapi. Niliongeza endpoint ya kuhesabu tokens na parameter ya `region` ili kutoa nafasi ya maswali hayo ndani ya nyaraka. Haya ni maamuzi ya mfano ya muundo wa mfumo huu, si madai kuhusu service yoyote halisi.

## Nilichoacha kwa makusudi[¶](#what-i-left-out-on-purpose "Link to this heading")

Niliondoa streaming, official SDK packages, billing na pagination. Seti ndogo ya kurasa zilizofanywa vizuri ni muhimu zaidi kuliko seti kubwa iliyofanywa kwa haraka. Streaming ingekuwa nyongeza yangu inayofuata, kwa sababu inabadilisha jinsi quickstart inavyoonekana.

## Ningefanya nini na bidhaa halisi[¶](#what-i-would-do-with-a-real-product "Link to this heading")

Ningekaa na engineers na kusoma code kabla ya kuandika hata neno moja. Ningeendesha kila mfano mwenyewe, na ningetumia support tickets pamoja na data ya matumizi kuamua nini cha kuandika kwanza. Pia ningedumisha changelog, ili developers waweze kuona kilichobadilika kati ya versions.

On this page

*   [Maamuzi ya nyaraka](#)
    *   [Kwa nini quickstart inakuja kwanza](#why-the-quickstart-comes-first)
    *   [Kwa nini mifano ni faili halisi](#why-the-examples-are-real-files)
    *   [Kwa nini errors zina ukurasa wake](#why-errors-get-their-own-page)
    *   [Kwa nini reference inazalishwa](#why-the-reference-is-generated)
    *   [Kwa nini model ni stub](#why-the-model-is-a-stub)
    *   [Kwa nini tokens na regions zimepewa kipaumbele](#why-tokens-and-regions-get-attention)
    *   [Nilichoacha kwa makusudi](#what-i-left-out-on-purpose)
    *   [Ningefanya nini na bidhaa halisi](#what-i-would-do-with-a-real-product)

◎ Kiswahili ⌄

Language

[English](/lugha-api-docs/documentation-decisions.html)[Français](/lugha-api-docs/fr/documentation-decisions.html)[Português](/lugha-api-docs/pt/documentation-decisions.html)[Kiswahili✓](/lugha-api-docs/sw/documentation-decisions.html)[Zulu](/lugha-api-docs/zu/documentation-decisions.html)[Yorùbá](/lugha-api-docs/yo/documentation-decisions.html)[العربية](/lugha-api-docs/ar/documentation-decisions.html)