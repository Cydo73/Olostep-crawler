قرارات التوثيق - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [البدء السريع](quickstart.html)
*   [المصادقة](authentication.html)
*   [الرموز واللغات](tokens.html)
*   [الأخطاء](errors.html)
*   [قائمة التحقق للإنتاج](production.html)
*   [مرجع واجهة برمجة التطبيقات](api-reference.html)
*   [قرارات التوثيق](#)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/documentation-decisions.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/documentation-decisions.md "Edit this page")

# قرارات التوثيق[¶](#documentation-decisions "Link to this heading")

كتبت هذه الصفحات كنموذج للطريقة التي أوثّق بها واجهة API للمطورين. تشرح هذه الصفحة الاختيارات التي اتخذتها، حتى تتمكن من تقييم طريقة تفكيري وأسلوبي في الكتابة.

## لماذا يأتي دليل البدء السريع أولًا[¶](#why-the-quickstart-comes-first "Link to this heading")

يريد الشخص الذي يقيّم واجهة API التأكد من أنها تعمل قبل قراءة أي شيء آخر. يسمح دليل البدء السريع بتشغيل طلب حقيقي خلال بضع دقائق، ثم يشرح كل حقل في الاستجابة. وترتبط جميع الصفحات الأخرى به.

## لماذا الأمثلة ملفات حقيقية[¶](#why-the-examples-are-real-files "Link to this heading")

الكود الموجود في هذه الصفحات مأخوذ مباشرة من مجلد `examples`. شغّلت كل مثال مقابل الخدمة قيد التشغيل باستخدام curl وPython وJavaScript. تعرض الوثائق الكود نفسه الذي تم تشغيله بالضبط، ولا توجد نسخة ثانية يمكن أن تصبح قديمة. ويُعد ابتعاد الكود النموذجي عن الوثائق أحد أكثر الأسباب شيوعًا لفقدان وثائق المطورين لمصداقيتها.

## لماذا للأخطاء صفحة خاصة بها[¶](#why-errors-get-their-own-page "Link to this heading")

الأخطاء هي من أكثر الأمور التي يقضي المطورون وقتهم في تصحيحها. يستخدم كل فشل بنية واحدة، تتضمن `type` لتحديد مسار المعالجة، و`message` للمستخدمين، و`request_id` للدعم. يوضح الجدول الأخطاء التي تستحق إعادة المحاولة، لأن هذا هو السؤال الذي يواجهه المطور فعليًا في تلك اللحظة.

## لماذا يتم إنشاء المرجع تلقائيًا[¶](#why-the-reference-is-generated "Link to this heading")

يأتي مرجع API من `openapi/openapi.yaml`، ويتم تصدير هذا الملف من كود الخدمة. يفشل فحص التكامل المستمر إذا كان الملف غير محدث. أفضل شرح واجهة API بالنص وترك أداة تقوم بسرد المعلمات، لأن نسخ المعلمات يدويًا هو أحد أسباب انتهاء المراجع بشكل غير صحيح.

## لماذا النموذج عبارة عن stub[¶](#why-the-model-is-a-stub "Link to this heading")

لا أمتلك نموذجًا حقيقيًا، واختلاق سلوك لا يمكنني التحقق منه سيجعل هذه الوثائق غير موثوقة. يعيد الـstub نصًا يمكن التنبؤ به، ولذلك فإن كل استجابة في هذه الصفحات هي بالضبط ما تحصل عليه عند تشغيل الطلب. كما أن أداة تقسيم الرموز بسيطة للسبب نفسه، وتوضح صفحة tokens ذلك صراحةً.

## لماذا تحظى الرموز والمناطق بالاهتمام[¶](#why-tokens-and-regions-get-attention "Link to this heading")

بالنسبة للمطورين الذين يبنون باستخدام اللغات الأفريقية، يظهر سؤالان في مرحلة مبكرة: كم عدد الرموز التي سيستخدمها النص، وأين تتم معالجة البيانات. أضفت نقطة نهاية لحساب الرموز ومعلمة `region` لإتاحة مكان لهذه الأسئلة في الوثائق. هذه اختيارات تصميم توضيحية لهذا النموذج، وليست ادعاءات بشأن أي خدمة حقيقية.

## ما تركته عمدًا[¶](#what-i-left-out-on-purpose "Link to this heading")

تركت البث المباشر، وحزم SDK الرسمية، والفوترة، وتقسيم الصفحات خارج النطاق عمدًا. مجموعة صغيرة من الصفحات المنفذة بشكل جيد أكثر فائدة من مجموعة كبيرة تم إنجازها بسرعة. وسيكون البث المباشر الإضافة التالية التي سأعمل عليها، لأنه يغيّر شكل دليل البدء السريع.

## ما الذي سأفعله مع منتج حقيقي[¶](#what-i-would-do-with-a-real-product "Link to this heading")

سأجلس مع المهندسين وأقرأ الكود قبل كتابة أي كلمة. سأشغّل كل مثال بنفسي، وسأستخدم تذاكر الدعم وبيانات الاستخدام لتحديد ما ينبغي توثيقه أولًا. وسأحتفظ أيضًا بسجل تغييرات، حتى يتمكن المطورون من رؤية ما تغير بين الإصدارات.

On this page

*   [قرارات التوثيق](#)
    *   [لماذا يأتي دليل البدء السريع أولًا](#why-the-quickstart-comes-first)
    *   [لماذا الأمثلة ملفات حقيقية](#why-the-examples-are-real-files)
    *   [لماذا للأخطاء صفحة خاصة بها](#why-errors-get-their-own-page)
    *   [لماذا يتم إنشاء المرجع تلقائيًا](#why-the-reference-is-generated)
    *   [لماذا النموذج عبارة عن stub](#why-the-model-is-a-stub)
    *   [لماذا تحظى الرموز والمناطق بالاهتمام](#why-tokens-and-regions-get-attention)
    *   [ما تركته عمدًا](#what-i-left-out-on-purpose)
    *   [ما الذي سأفعله مع منتج حقيقي](#what-i-would-do-with-a-real-product)

◎ العربية ⌄

Language

[English](/lugha-api-docs/documentation-decisions.html)[Français](/lugha-api-docs/fr/documentation-decisions.html)[Português](/lugha-api-docs/pt/documentation-decisions.html)[Kiswahili](/lugha-api-docs/sw/documentation-decisions.html)[Zulu](/lugha-api-docs/zu/documentation-decisions.html)[Yorùbá](/lugha-api-docs/yo/documentation-decisions.html)[العربية✓](/lugha-api-docs/ar/documentation-decisions.html)