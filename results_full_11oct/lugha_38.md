Ireferensi ye-API - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ukuqalisa ngokushesha](quickstart.html)
*   [Ukuqinisekiswa](authentication.html)
*   [Ama-token nezilimi](tokens.html)
*   [Amaphutha](errors.html)
*   [Uhlu lokuhlola lwe-production](production.html)
*   [Ireferensi ye-API](#)
*   [Izinqumo zedokhumenti](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/api-reference.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/api-reference.md "Edit this page")

# Ireferensi ye-API[¶](#api-reference "Link to this heading")

Leli khasi likhiqizwa efayeleni le-OpenAPI, elikhishwa kukhodi yesevisi. Uma i-API ishintsha, leli khasi nalo liyashintsha.

Wonke ama-endpoint ngaphandle kwe-`/health` adinga i-API key. Bheka [Ukuqinisekisa](authentication.html).

## POST /v1/generate[¶](#post-v1-generate "Link to this heading")

**Khiqiza umbhalo**

Ithumela i-prompt kumodeli bese ibuyisa impendulo. Impendulo iqukethe i-header ye-X-Data-Region ekhombisa isifunda esicutshungule isicelo.

Idinga i-API key.

### Umzimba wesicelo[¶](#request-body "Link to this heading")

Inkambu

Uhlobo

Kuyadingeka

Incazelo

`model`

string

Yebo

I-ID yemodeli ezosetshenziswa. Wabale nge-GET /v1/models.

`prompt`

string

Yebo

Umbhalo ofuna imodeli iwuphendule. Ubude busuka kuzinhlamvu ezingu-1 kuye kwezi-4000.

`language`

string

Cha

Ikhodi yolimi ye-prompt. Imodeli ngayinye isekela iqoqo elihlukile. Okuzenzakalelayo: `"en"`.

`max_tokens`

integer

Cha

Umkhawulo ophezulu wama-token empendulweni. Awukwazi ukudlula `max_output_tokens` yemodeli. Okuzenzakalelayo: `64`. Ubuncane: 1.

`region`

string

Cha

Lapho isicelo sicutshungulwa khona: ke, ug, ma noma mu. Okuzenzakalelayo: `"ke"`.

Isibonelo somzimba wesicelo:

{
  "model": "lugha-demo-large",
  "prompt": "Habari, tafadhali nieleze Kampala ni nini.",
  "language": "sw",
  "max\_tokens": 64,
  "region": "ug"
}

### Izimpendulo[¶](#responses "Link to this heading")

Isimo

Incazelo

200

Umbhalo okhiqiziwe nokusetshenziswa kwama-token.

400

Isicelo besingavumelekile. Hlola inkambu ye-message.

401

I-API key ayikho noma ayivumelekile.

404

Imodeli noma i-endpoint ayikho.

429

Umkhawulo wezicelo weqiwe. Linda inani lamasekhondi eliboniswe ku-header ye-Retry-After.

Impendulo engu-`200` inalezi zinkambu.

Inkambu

Uhlobo

Incazelo

`id`

string

I-ID eyingqayizivele yalokhu kukhiqiza.

`model`

string

Imodeli ephathe isicelo.

`language`

string

Ikhodi yolimi oyithumele.

`output`

string

Umbhalo okhiqiziwe.

`finish_reason`

string, eyodwa kwezi `stop`, `length`

`stop` kusho ukuthi impendulo iphele ngokwemvelo. `length` kusho ukuthi impendulo inqanyulwe ku-`max_tokens`.

`usage`

Into yokusetshenziswa

Inani lama-token alesi sicelo.

Into ye-`usage` inalezi zinkambu.

Inkambu

Uhlobo

Incazelo

`prompt_tokens`

integer

Ama-token akwi-prompt.

`completion_tokens`

integer

Ama-token empendulweni.

`total_tokens`

integer

`prompt_tokens` kanye ne-`completion_tokens`.

Ukwehluleka kusebenzisa umzimba wephutha ojwayelekile ochazwe ku-[Amaphutha](errors.html).

## GET /v1/models[¶](#get-v1-models "Link to this heading")

**Bhala amamodeli**

Idinga i-API key.

### Izimpendulo[¶](#id1 "Link to this heading")

Isimo

Incazelo

200

Amamodeli ongawasebenzisa.

401

I-API key ayikho noma ayivumelekile.

429

Umkhawulo wezicelo weqiwe. Linda inani lamasekhondi eliboniswe ku-header ye-Retry-After.

Impendulo engu-`200` inalezi zinkambu.

Inkambu

Uhlobo

Incazelo

`data`

uhlu lwezinto ze-ModelInfo

Amamodeli atholakalayo.

Into ngayinye ku-`data` inalezi zinkambu.

Inkambu

Uhlobo

Incazelo

`id`

string

I-ID yemodeli. Yidlulise njenge-`model` lapho ukhiqiza umbhalo.

`max_output_tokens`

integer

Inani elikhulu le-`max_tokens` elamukelwa yile modeli.

`languages`

uhlu lwama-string

Amakhodi ezilimi amukelwa yile modeli.

Ukwehluleka kusebenzisa umzimba wephutha ojwayelekile ochazwe ku-[Amaphutha](errors.html).

## POST /v1/tokens/count[¶](#post-v1-tokens-count "Link to this heading")

**Bala ama-token**

Idinga i-API key.

### Umzimba wesicelo[¶](#id2 "Link to this heading")

Inkambu

Uhlobo

Kuyadingeka

Incazelo

`text`

string

Yebo

Umbhalo okuzobalwa kuwo ama-token. Ubude busuka ku-1 kuye ku-20000 izinhlamvu.

Isibonelo somzimba wesicelo:

{
  "text": "Habari ya asubuhi, rafiki yangu."
}

### Izimpendulo[¶](#id3 "Link to this heading")

Isimo

Incazelo

200

Inani lama-token embhalweni.

400

Isicelo besingavumelekile. Hlola inkambu ye-message.

401

I-API key ayikho noma ayivumelekile.

429

Umkhawulo wezicelo weqiwe. Linda inani lamasekhondi eliboniswe ku-header ye-Retry-After.

Impendulo engu-`200` inalezi zinkambu.

Inkambu

Uhlobo

Incazelo

`token_count`

integer

Inani lama-token embhalweni.

`word_count`

integer

Inani lamagama embhalweni, ahlukaniswe ngezikhala.

`tokens_per_word`

number

`token_count` ihlukaniswe nge-`word_count`, isongwe ibe ngamadesimali amabili.

Ukwehluleka kusebenzisa umzimba wephutha ojwayelekile ochazwe ku-[Amaphutha](errors.html).

## GET /health[¶](#get-health "Link to this heading")

**Hlola isimo sesevisi**

Ayikho i-API key edingekayo.

### Izimpendulo[¶](#id4 "Link to this heading")

Isimo

Incazelo

200

Isevisi iyasebenza.

Impendulo engu-`200` inalezi zinkambu.

Inkambu

Uhlobo

Incazelo

`status`

string

Ihlala ithi `ok` uma isevisi isebenza.

On this page

*   [Ireferensi ye-API](#)
    *   [POST /v1/generate](#post-v1-generate)
        *   [Umzimba wesicelo](#request-body)
        *   [Izimpendulo](#responses)
    *   [GET /v1/models](#get-v1-models)
        *   [Izimpendulo](#id1)
    *   [POST /v1/tokens/count](#post-v1-tokens-count)
        *   [Umzimba wesicelo](#id2)
        *   [Izimpendulo](#id3)
    *   [GET /health](#get-health)
        *   [Izimpendulo](#id4)

◎ Zulu ⌄

Language

[English](/lugha-api-docs/api-reference.html)[Français](/lugha-api-docs/fr/api-reference.html)[Português](/lugha-api-docs/pt/api-reference.html)[Kiswahili](/lugha-api-docs/sw/api-reference.html)[Zulu✓](/lugha-api-docs/zu/api-reference.html)[Yorùbá](/lugha-api-docs/yo/api-reference.html)[العربية](/lugha-api-docs/ar/api-reference.html)