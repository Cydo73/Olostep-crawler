مرجع واجهة برمجة التطبيقات - Lugha Reference API       Menu Expand Light mode Dark mode Auto light/dark, in light mode Auto light/dark, in dark mode   [Skip to content](#furo-main-content)

[Lugha Reference API](https://cydo73.github.io/lugha-api-docs/ar/index.html)

  

*   [البدء السريع](https://cydo73.github.io/lugha-api-docs/ar/quickstart.html)
*   [المصادقة](https://cydo73.github.io/lugha-api-docs/ar/authentication.html)
*   [الرموز واللغات](https://cydo73.github.io/lugha-api-docs/ar/tokens.html)
*   [الأخطاء](https://cydo73.github.io/lugha-api-docs/ar/errors.html)
*   [قائمة التحقق للإنتاج](https://cydo73.github.io/lugha-api-docs/ar/production.html)
*   [مرجع واجهة برمجة التطبيقات](#)
*   [قرارات التوثيق](https://cydo73.github.io/lugha-api-docs/ar/documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/api-reference.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/api-reference.md "Edit this page")

# مرجع واجهة برمجة التطبيقات[¶](#api-reference "Link to this heading")

يتم إنشاء هذه الصفحة من ملف OpenAPI، الذي يتم تصديره من كود الخدمة. عندما تتغير واجهة برمجة التطبيقات، تتغير هذه الصفحة معها.

تحتاج جميع نقاط النهاية باستثناء `/health` إلى مفتاح API. راجع [المصادقة](https://cydo73.github.io/lugha-api-docs/ar/authentication.html).

## POST /v1/generate[¶](#post-v1-generate "Link to this heading")

**توليد النص**

يرسل prompt إلى نموذج ويعيد الاستجابة. تتضمن الاستجابة ترويسة X-Data-Region التي توضح المنطقة التي عالجت الطلب.

يتطلب مفتاح API.

### جسم الطلب[¶](#request-body "Link to this heading")

الحقل

النوع

مطلوب

الوصف

`model`

string

نعم

معرّف النموذج المطلوب استخدامه. اعرض النماذج باستخدام GET /v1/models.

`prompt`

string

نعم

النص الذي تريد من النموذج الرد عليه. الطول من 1 إلى 4000 حرف.

`language`

string

لا

رمز لغة prompt. يدعم كل نموذج مجموعة مختلفة من اللغات. الافتراضي: `"en"`.

`max_tokens`

integer

لا

الحد الأقصى لعدد الرموز في الاستجابة. لا يمكن أن يتجاوز `max_output_tokens` الخاص بالنموذج. الافتراضي: `64`. الحد الأدنى: 1.

`region`

string

لا

المنطقة التي تتم فيها معالجة الطلب: ke أو ug أو ma أو mu. الافتراضي: `"ke"`.

مثال على جسم الطلب:

{
  "model": "lugha-demo-large",
  "prompt": "Habari, tafadhali nieleze Kampala ni nini.",
  "language": "sw",
  "max\_tokens": 64,
  "region": "ug"
}

### الاستجابات[¶](#responses "Link to this heading")

الحالة

المعنى

200

النص الذي تم توليده واستخدام الرموز.

400

الطلب غير صالح. تحقق من حقل message.

401

مفتاح API مفقود أو غير صالح.

404

النموذج أو نقطة النهاية غير موجودة.

429

تم تجاوز حد معدل الطلبات. انتظر عدد الثواني المحدد في ترويسة Retry-After.

تحتوي استجابة `200` على الحقول التالية.

الحقل

النوع

الوصف

`id`

string

معرّف فريد لعملية التوليد هذه.

`model`

string

النموذج الذي عالج الطلب.

`language`

string

رمز اللغة الذي أرسلته.

`output`

string

النص الذي تم توليده.

`finish_reason`

string، إحدى القيمتين `stop` أو `length`

`stop` تعني أن الاستجابة انتهت بشكل طبيعي. `length` تعني أنه تم قطعها عند `max_tokens`.

`usage`

كائن الاستخدام

عدد الرموز المستخدمة في هذا الطلب.

يحتوي كائن `usage` على الحقول التالية.

الحقل

النوع

الوصف

`prompt_tokens`

integer

الرموز الموجودة في prompt.

`completion_tokens`

integer

الرموز الموجودة في الاستجابة.

`total_tokens`

integer

`prompt_tokens` بالإضافة إلى `completion_tokens`.

تستخدم حالات الفشل جسم الخطأ القياسي الموضح في [الأخطاء](https://cydo73.github.io/lugha-api-docs/ar/errors.html).

## GET /v1/models[¶](#get-v1-models "Link to this heading")

**عرض النماذج**

يتطلب مفتاح API.

### الاستجابات[¶](#id1 "Link to this heading")

الحالة

المعنى

200

النماذج التي يمكنك استخدامها.

401

مفتاح API مفقود أو غير صالح.

429

تم تجاوز حد معدل الطلبات. انتظر عدد الثواني المحدد في ترويسة Retry-After.

تحتوي استجابة `200` على الحقول التالية.

الحقل

النوع

الوصف

`data`

مصفوفة من كائنات ModelInfo

النماذج المتاحة.

يحتوي كل عنصر في `data` على الحقول التالية.

الحقل

النوع

الوصف

`id`

string

معرّف النموذج. مرره كـ `model` عند توليد النص.

`max_output_tokens`

integer

أكبر قيمة لـ `max_tokens` يقبلها هذا النموذج.

`languages`

مصفوفة من السلاسل النصية

رموز اللغات التي يقبلها هذا النموذج.

تستخدم حالات الفشل جسم الخطأ القياسي الموضح في [الأخطاء](https://cydo73.github.io/lugha-api-docs/ar/errors.html).

## POST /v1/tokens/count[¶](#post-v1-tokens-count "Link to this heading")

**حساب الرموز**

يتطلب مفتاح API.

### جسم الطلب[¶](#id2 "Link to this heading")

الحقل

النوع

مطلوب

الوصف

`text`

string

نعم

النص المراد حساب رموزه. الطول من 1 إلى 20000 حرف.

مثال على جسم الطلب:

{
  "text": "Habari ya asubuhi, rafiki yangu."
}

### الاستجابات[¶](#id3 "Link to this heading")

الحالة

المعنى

200

عدد الرموز في النص.

400

الطلب غير صالح. تحقق من حقل message.

401

مفتاح API مفقود أو غير صالح.

429

تم تجاوز حد معدل الطلبات. انتظر عدد الثواني المحدد في ترويسة Retry-After.

تحتوي استجابة `200` على الحقول التالية.

الحقل

النوع

الوصف

`token_count`

integer

عدد الرموز في النص.

`word_count`

integer

عدد الكلمات في النص، مقسمة حسب المسافات البيضاء.

`tokens_per_word`

number

`token_count` مقسومًا على `word_count`، مع التقريب إلى منزلتين عشريتين.

تستخدم حالات الفشل جسم الخطأ القياسي الموضح في [الأخطاء](https://cydo73.github.io/lugha-api-docs/ar/errors.html).

## GET /health[¶](#get-health "Link to this heading")

**التحقق من حالة الخدمة**

لا يلزم وجود مفتاح API.

### الاستجابات[¶](#id4 "Link to this heading")

الحالة

المعنى

200

الخدمة قيد التشغيل.

تحتوي استجابة `200` على الحقول التالية.

الحقل

النوع

الوصف

`status`

string

تكون دائمًا `ok` عندما تكون الخدمة قيد التشغيل.

On this page

*   [مرجع واجهة برمجة التطبيقات](#)
    *   [POST /v1/generate](#post-v1-generate)
        *   [جسم الطلب](#request-body)
        *   [الاستجابات](#responses)
    *   [GET /v1/models](#get-v1-models)
        *   [الاستجابات](#id1)
    *   [POST /v1/tokens/count](#post-v1-tokens-count)
        *   [جسم الطلب](#id2)
        *   [الاستجابات](#id3)
    *   [GET /health](#get-health)
        *   [الاستجابات](#id4)