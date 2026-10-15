المصادقة - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [البدء السريع](quickstart.html)
*   [المصادقة](#)
*   [الرموز واللغات](tokens.html)
*   [الأخطاء](errors.html)
*   [قائمة التحقق للإنتاج](production.html)
*   [مرجع واجهة برمجة التطبيقات](api-reference.html)
*   [قرارات التوثيق](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/authentication.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/authentication.md "Edit this page")

# المصادقة[¶](#authentication "Link to this heading")

تحتاج جميع نقاط النهاية باستثناء `/health` إلى مفتاح API. أرسله في رأس `Authorization` باعتباره رمز Bearer.

Authorization: Bearer YOUR\_API\_KEY

مفتاح العرض التجريبي العام هو `lugha_demo_key`. وهو مشترك ويخضع لحدود معدل الاستخدام، لذا استخدمه للتجربة فقط وليس لأي غرض آخر.

## أبقِ مفتاحك خارج التعليمات البرمجية[¶](#keep-your-key-out-of-your-code "Link to this heading")

اقرأ المفتاح من متغير بيئة.

import os

api\_key \= os.environ\["LUGHA\_API\_KEY"\]

تساعد ثلاث قواعد في الحفاظ على أمان المفاتيح.

*   لا تضع مفتاحًا أبدًا في نظام التحكم بالمصدر. أضف أي ملف يحتوي على مفتاح، مثل `.env`، إلى `.gitignore`.
    
*   لا تضع مفتاحًا أبدًا في تعليمات برمجية تعمل في متصفح أو تطبيق للهواتف المحمولة. يمكن لأي شخص قراءته. استدعِ واجهة API من خادمك الخاص بدلًا من ذلك.
    
*   لا تلصق مفتاحًا أبدًا في رسالة إلى الدعم. أرسل `request_id` الموجود في الخطأ بدلًا من ذلك.
    

## قم بتدوير المفاتيح دون توقف الخدمة[¶](#rotate-keys-without-downtime "Link to this heading")

تقبل الخدمة أكثر من مفتاح واحد في الوقت نفسه. لإجراء عملية التدوير:

1.  أضف المفتاح الجديد إلى جانب المفتاح القديم.
    
2.  انشر تطبيقاتك باستخدام المفتاح الجديد.
    
3.  أزل المفتاح القديم بعد التأكد من عدم استخدام أي شيء له.
    

إذا تسرّب أحد المفاتيح، فأزله فورًا وأصدر مفتاحًا جديدًا.

## أخطاء المصادقة[¶](#authentication-errors "Link to this heading")

تعيد حالتا فشل المصادقة كلتاهما الحالة `401`.

`type`

السبب

ما يجب فعله

`authentication_required`

رأس `Authorization` مفقود أو لا يبدأ بـ `Bearer`.

أضف الرأس بالتنسيق الموضح أعلاه.

`invalid_api_key`

الرأس مُنسّق بشكل صحيح، لكن المفتاح غير معروف.

تحقق من الأخطاء الإملائية والمسافات الزائدة والمفاتيح منتهية الصلاحية.

لا تعاود محاولة طلب يعيد `401`. سيفشل الطلب نفسه بالطريقة نفسها.

{
  "error": {
    "type": "authentication\_required",
    "message": "Send your API key in the Authorization header as: Bearer YOUR\_API\_KEY.",
    "request\_id": "req\_cd80844c370a"
  }
}

On this page

*   [المصادقة](#)
    *   [أبقِ مفتاحك خارج التعليمات البرمجية](#keep-your-key-out-of-your-code)
    *   [قم بتدوير المفاتيح دون توقف الخدمة](#rotate-keys-without-downtime)
    *   [أخطاء المصادقة](#authentication-errors)

◎ العربية ⌄

Language

[English](/lugha-api-docs/authentication.html)[Français](/lugha-api-docs/fr/authentication.html)[Português](/lugha-api-docs/pt/authentication.html)[Kiswahili](/lugha-api-docs/sw/authentication.html)[Zulu](/lugha-api-docs/zu/authentication.html)[Yorùbá](/lugha-api-docs/yo/authentication.html)[العربية✓](/lugha-api-docs/ar/authentication.html)