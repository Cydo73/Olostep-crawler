الرموز واللغات - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [البدء السريع](quickstart.html)
*   [المصادقة](authentication.html)
*   [الرموز واللغات](#)
*   [الأخطاء](errors.html)
*   [قائمة التحقق للإنتاج](production.html)
*   [مرجع واجهة برمجة التطبيقات](api-reference.html)
*   [قرارات التوثيق](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/tokens.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/tokens.md "Edit this page")

# الرموز واللغات[¶](#tokens-and-languages "Link to this heading")

النماذج لا تقرأ الكلمات، بل تقرأ الرموز (tokens)، وهي أجزاء من النص. أنت تدفع مقابل الرموز، ويُقاس حد `max_tokens` بالرموز، كما أن العدد الأكبر من الرموز يستغرق وقتًا أطول للمعالجة. لذلك من المفيد معرفة عدد الرموز التي سيستخدمها النص قبل إرساله.

## لماذا قد تستهلك الفكرة نفسها كميات مختلفة[¶](#why-the-same-idea-can-cost-different-amounts "Link to this heading")

غالبًا ما يقسم tokenizer صُمم أساسًا للنصوص الإنجليزية كلمات اللغات الأخرى إلى أجزاء أكثر. لذلك قد تستخدم الجملة نفسها في لغتين عددًا مختلفًا من الرموز، حتى عندما يكون المعنى متطابقًا. إذا كنت تبني تطبيقًا لعدة لغات، فتحَقّق من عدد الرموز لكل لغة بدلًا من افتراض أنها متساوية.

## احسب الرموز قبل الإرسال[¶](#count-tokens-before-you-send "Link to this heading")

يعيد `POST /v1/tokens/count` عدد الرموز لجزء من النص.

ملاحظة

يستخدم Lugha tokenizer بسيطًا عن قصد. فهو يقسم كل كلمة إلى أجزاء لا تتجاوز أربعة أحرف. وهذا يجعل النتائج سهلة الشرح وإعادة الإنتاج. وهو لا يصف كيفية حساب أي نموذج حقيقي للرموز، لذلك اعتبر الأرقام أدناه توضيحًا للـendpoint وليس قياسًا فعليًا.

احسب رموز جملة باللغة الإنجليزية:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Good morning, my friend."}'

{"token\_count": 6, "word\_count": 4, "tokens\_per\_word": 1.5}

والآن جملة باللغة السواحيلية:

curl "$LUGHA\_BASE\_URL/v1/tokens/count" \\
  \-H "Authorization: Bearer $LUGHA\_API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{"text": "Habari ya asubuhi, rafiki yangu."}'

{"token\_count": 9, "word\_count": 5, "tokens\_per\_word": 1.8}

`token_count`

عدد الرموز في النص.

`word_count`

عدد الكلمات، بعد تقسيمها عند المسافات البيضاء.

`tokens_per_word`

`token_count` مقسومًا على `word_count`، مع التقريب إلى منزلتين عشريتين. استخدمه لمقارنة النصوص ذات الأطوال المختلفة.

## كيف تظهر الرموز في أماكن أخرى[¶](#how-tokens-show-up-elsewhere "Link to this heading")

يعرض الكائن `usage` في استجابة `/v1/generate` الأعداد نفسها لطلب حقيقي: `prompt_tokens` لما أرسلته و`completion_tokens` لما عاد في الاستجابة.

يضع `max_tokens` حدًا لـ`completion_tokens` فقط. ولا يشمل prompt الخاص بك. إذا وصل النموذج إلى الحد، تنتهي الاستجابة مع ضبط `finish_reason` على `length`.

احسب رموز prompt أولًا إذا كنت تريد تقدير حجم الطلب قبل إرساله.

On this page

*   [الرموز واللغات](#)
    *   [لماذا قد تستهلك الفكرة نفسها كميات مختلفة](#why-the-same-idea-can-cost-different-amounts)
    *   [احسب الرموز قبل الإرسال](#count-tokens-before-you-send)
    *   [كيف تظهر الرموز في أماكن أخرى](#how-tokens-show-up-elsewhere)

◎ العربية ⌄

Language

[English](/lugha-api-docs/tokens.html)[Français](/lugha-api-docs/fr/tokens.html)[Português](/lugha-api-docs/pt/tokens.html)[Kiswahili](/lugha-api-docs/sw/tokens.html)[Zulu](/lugha-api-docs/zu/tokens.html)[Yorùbá](/lugha-api-docs/yo/tokens.html)[العربية✓](/lugha-api-docs/ar/tokens.html)