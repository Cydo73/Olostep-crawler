Izinqumo zedokhumenti - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ukuqalisa ngokushesha](quickstart.html)
*   [Ukuqinisekiswa](authentication.html)
*   [Ama-token nezilimi](tokens.html)
*   [Amaphutha](errors.html)
*   [Uhlu lokuhlola lwe-production](production.html)
*   [Ireferensi ye-API](api-reference.html)
*   [Izinqumo zedokhumenti](#)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/documentation-decisions.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/documentation-decisions.md "Edit this page")

# Izinqumo zedokhumenti[¶](#documentation-decisions "Link to this heading")

Ngibhale la makhasi njengesibonelo sendlela engibhala ngayo amadokhumenti e-API onjiniyela. Leli khasi lichaza izinqumo engizenzile, ukuze ukwazi ukuhlola indlela engicabanga ngayo kanye nendlela engibhala ngayo.

## Kungani i-quickstart iza kuqala[¶](#why-the-quickstart-comes-first "Link to this heading")

Umuntu ohlola i-API ufuna ubufakazi bokuthi iyasebenza ngaphambi kokuba afunde okunye. I-quickstart yenza i-request yangempela isebenze ngemizuzu embalwa, bese ichaza yonke i-field ekwi-response. Wonke amanye amakhasi axhuma abuyele kuyo.

## Kungani izibonelo zingamafayela angempela[¶](#why-the-examples-are-real-files "Link to this heading")

I-code ekula makhasi ithathwe ngqo kufolda ye-`examples`. Ngisebenzise ngayinye ngokumelene ne-service esebenzayo: curl, Python kanye ne-JavaScript. Amadokhumenti abonisa yona kanye i-code esebenze, futhi ayikho enye ikhophi engaguga. I-sample code ehlukana namadokhumenti ingenye yezindlela ezivame kakhulu ezenza amadokhumenti onjiniyela angasathembwa.

## Kungani ama-error enekhasi lawo[¶](#why-errors-get-their-own-page "Link to this heading")

Ama-error yilapho onjiniyela bechitha khona isikhathi esiningi be-debugging. Konke ukwehluleka kusebenzisa isakhiwo esisodwa, esine-`type` yokunquma indlela yokucubungula, i-`message` yabantu kanye ne-`request_id` ye-support. Ithebula lichaza ukuthi yimaphi ama-error okufanele aphinde azanywe, ngoba yilowo mbuzo unjiniyela aba nawo ngaleso sikhathi.

## Kungani i-reference ikhiqizwa[¶](#why-the-reference-is-generated "Link to this heading")

I-reference ye-API ivela ku-`openapi/openapi.yaml`, futhi lelo fayela likhishwa ku-code ye-service. Ukuhlolwa kwe-continuous integration kuyehluleka uma ifayela lingabuyekeziwe. Ngingathanda ukuchaza i-API ngamagama bese ngivumela ithuluzi libhale ama-parameter, ngoba ukukopisha ama-parameter ngesandla yikho okwenza ama-reference agcine enamaphutha.

## Kungani i-model iyi-stub[¶](#why-the-model-is-a-stub "Link to this heading")

Anginayo i-model yangempela, futhi ukusungula indlela yokuziphatha engingakwazi ukuyiqinisekisa kungenza la madokhumenti angathembeki. I-stub ibuyisa umbhalo ongabikezelwa, ngakho yonke i-response kula makhasi iyona kanye oyitholayo uma usebenzisa i-request. I-tokenizer ilula ngenxa yesizathu esifanayo, futhi ikhasi lama-tokens likusho ngokusobala.

## Kungani ama-token nama-region enikezwa ukunakwa[¶](#why-tokens-and-regions-get-attention "Link to this heading")

Konjiniyela abakha ngezindimi zase-Afrika, imibuzo emibili ivela kusenesikhathi: umbhalo wabo uzosebenzisa ama-token amangaki, nokuthi idatha yabo icutshungulwa kuphi. Ngifake i-endpoint yokubala ama-token kanye ne-parameter ye-`region` ukuze le mibuzo ibe nendawo emadokhumentini. Lezi yizinqumo zokuklama ezisetshenziswe njengesibonelo, hhayi izimangalo mayelana ne-service yangempela.

## Engikushiye ngaphandle ngamabomu[¶](#what-i-left-out-on-purpose "Link to this heading")

Ngishiye ngaphandle i-streaming, ama-package e-SDK asemthethweni, i-billing kanye ne-pagination. Iqoqo elincane lamakhasi enziwe kahle liwusizo kakhulu kunamaqoqo amakhulu enziwe ngokushesha. I-streaming ingaba yinto elandelayo engiyengezayo, ngoba ishintsha indlela i-quickstart ebukeka ngayo.

## Engingakwenza ngomkhiqizo wangempela[¶](#what-i-would-do-with-a-real-product "Link to this heading")

Ngingahlala nonjiniyela futhi ngifunde i-code ngaphambi kokubhala ngisho negama elilodwa. Ngingasebenzisa zonke izibonelo ngokwami, futhi ngisebenzise ama-support ticket kanye nedatha yokusetshenziswa ukuze nginqume ukuthi yini okufanele ibhalwe kuqala. Ngiphinde ngigcine i-changelog, ukuze onjiniyela babone ukuthi yini eshintshile phakathi kwama-version.

On this page

*   [Izinqumo zedokhumenti](#)
    *   [Kungani i-quickstart iza kuqala](#why-the-quickstart-comes-first)
    *   [Kungani izibonelo zingamafayela angempela](#why-the-examples-are-real-files)
    *   [Kungani ama-error enekhasi lawo](#why-errors-get-their-own-page)
    *   [Kungani i-reference ikhiqizwa](#why-the-reference-is-generated)
    *   [Kungani i-model iyi-stub](#why-the-model-is-a-stub)
    *   [Kungani ama-token nama-region enikezwa ukunakwa](#why-tokens-and-regions-get-attention)
    *   [Engikushiye ngaphandle ngamabomu](#what-i-left-out-on-purpose)
    *   [Engingakwenza ngomkhiqizo wangempela](#what-i-would-do-with-a-real-product)

◎ Zulu ⌄

Language

[English](/lugha-api-docs/documentation-decisions.html)[Français](/lugha-api-docs/fr/documentation-decisions.html)[Português](/lugha-api-docs/pt/documentation-decisions.html)[Kiswahili](/lugha-api-docs/sw/documentation-decisions.html)[Zulu✓](/lugha-api-docs/zu/documentation-decisions.html)[Yorùbá](/lugha-api-docs/yo/documentation-decisions.html)[العربية](/lugha-api-docs/ar/documentation-decisions.html)