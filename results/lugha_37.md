Ama-token nezilimi - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ukuqalisa ngokushesha](quickstart.html)
*   [Ukuqinisekiswa](authentication.html)
*   [Ama-token nezilimi](#)
*   [Amaphutha](errors.html)
*   [Uhlu lokuhlola lwe-production](production.html)
*   [Ireferensi ye-API](api-reference.html)
*   [Izinqumo zedokhumenti](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/tokens.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/tokens.md "Edit this page")

# Ama-token nezilimi[¶](#tokens-and-languages "Link to this heading")

Amamodeli awafundi amagama. Afunda ama-token, okuyizingxenye zombhalo. Ukhokhela ama-token, umkhawulo wakho we-`max_tokens` ulinganiswa ngama-token, futhi inani elikhulu lama-token lithatha isikhathi eside ukucutshungulwa. Ngakho kuyasiza ukwazi ukuthi umbhalo wakho uzosebenzisa ama-token amangaki ngaphambi kokuwuthumela.

## Kungani umqondo ofanayo ungase usebenzise amanani ahlukene[¶](#why-the-same-idea-can-cost-different-amounts "Link to this heading")

I-tokenizer eyakhiwe kakhulu ngokusekelwe embhalweni wesiNgisi ivame ukuhlukanisa amagama ezinye izilimi abe yizingxenye eziningi. Ngakho-ke, umusho ofanayo ngezilimi ezimbili ungase usebenzise inani elihlukile lama-token, noma incazelo ifana. Uma wakhela izilimi eziningi, hlola izibalo zama-token zolunye nolunye ulimi esikhundleni sokucabanga ukuthi ziyalingana.

## Bala ama-token ngaphambi kokuthumela[¶](#count-tokens-before-you-send "Link to this heading")

`POST /v1/tokens/count` ibuyisa inani lama-token esiqeshini sombhalo.

Note

I-Lugha isebenzisa i-tokenizer elula ngamabomu. Ihlukanisa igama ngalinye libe izingxenye ezinobukhulu obungaphezu kwezinhlamvu ezine. Lokhu kwenza imiphumela ibe lula ukuyichaza nokuyiphinda. Ayichazi ukuthi imodeli yangempela ibala kanjani ama-token, ngakho-ke phatha izinombolo ezingezansi njengomboniso we-endpoint, hhayi njengesilinganiso.

Bala ama-token omusho wesiNgisi:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Good morning, my friend."}'

{"token\_count": 6, "word\_count": 4, "tokens\_per\_word": 1.5}

Manje umusho wesiSwahili:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Habari ya asubuhi, rafiki yangu."}'

{"token\_count": 9, "word\_count": 5, "tokens\_per\_word": 1.8}

`token_count`

Inani lama-token akumbhalo.

`word_count`

Inani lamagama, ahlukaniswe ngezikhala.

`tokens_per_word`

`token_count` ehlukaniswe nge-`word_count`, bese isondezwa ibe namadesimali amabili. Yisebenzise ukuqhathanisa imibhalo enobude obuhlukene.

## Ama-token avela kanjani kwezinye izindawo[¶](#how-tokens-show-up-elsewhere "Link to this heading")

I-object ye-`usage` ku-response ye-`/v1/generate` ibika izibalo ezifanayo ze-request yangempela: `prompt_tokens` yalokho okuthumele kanye `completion_tokens` yalokho okubuyile.

`max_tokens` ibeka umkhawulo ku-`completion_tokens` kuphela. Ayifaki i-prompt yakho. Uma imodeli ifinyelela emkhawulweni, i-response iphela i-`finish_reason` isethwe ku-`length`.

Bala ama-token e-prompt yakho kuqala uma ufuna ukulinganisa ubukhulu be-request ngaphambi kokuyithumela.

On this page

*   [Ama-token nezilimi](#)
    *   [Kungani umqondo ofanayo ungase usebenzise amanani ahlukene](#why-the-same-idea-can-cost-different-amounts)
    *   [Bala ama-token ngaphambi kokuthumela](#count-tokens-before-you-send)
    *   [Ama-token avela kanjani kwezinye izindawo](#how-tokens-show-up-elsewhere)

◎ Zulu ⌄

Language

[English](/lugha-api-docs/tokens.html)[Français](/lugha-api-docs/fr/tokens.html)[Português](/lugha-api-docs/pt/tokens.html)[Kiswahili](/lugha-api-docs/sw/tokens.html)[Zulu✓](/lugha-api-docs/zu/tokens.html)[Yorùbá](/lugha-api-docs/yo/tokens.html)[العربية](/lugha-api-docs/ar/tokens.html)