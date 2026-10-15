قائمة التحقق للإنتاج - Lugha Reference API       Menu Expand Light mode Dark mode Auto light/dark, in light mode Auto light/dark, in dark mode   [Skip to content](#furo-main-content)

[Lugha Reference API](https://cydo73.github.io/lugha-api-docs/ar/index.html)

  

*   [البدء السريع](https://cydo73.github.io/lugha-api-docs/ar/quickstart.html)
*   [المصادقة](https://cydo73.github.io/lugha-api-docs/ar/authentication.html)
*   [الرموز واللغات](https://cydo73.github.io/lugha-api-docs/ar/tokens.html)
*   [الأخطاء](https://cydo73.github.io/lugha-api-docs/ar/errors.html)
*   [قائمة التحقق للإنتاج](#)
*   [مرجع واجهة برمجة التطبيقات](https://cydo73.github.io/lugha-api-docs/ar/api-reference.html)
*   [قرارات التوثيق](https://cydo73.github.io/lugha-api-docs/ar/documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/production.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/production.md "Edit this page")

# قائمة التحقق للإنتاج[¶](#production-checklist "Link to this heading")

راجع هذه القائمة قبل نشر التطبيق. كل بند فيها مبني على مشكلة قد تحدث في عمليات التكامل الحقيقية.

## قبل النشر[¶](#before-you-deploy "Link to this heading")

*   خزّن مفاتيح API في environment variables أو secrets manager، وليس مطلقًا داخل source code.
    
*   لا تكشف عن أي key داخل browser أو mobile app. استدعِ API من الخادم الخاص بك.
    
*   عيّن timeout لكل request. من دونه، قد يؤدي اتصال متوقف إلى تعليق التطبيق.
    
*   أعد محاولة responses ذات الرمزين `429` و`500` وأخطاء الشبكة. لا تعاود محاولة أخطاء `4xx` الأخرى.
    
*   انتظر قيمة `Retry-After` عند استلام `429`، واستخدم exponential backoff مع قدر صغير من random jitter لكل ما عدا ذلك.
    
*   سجّل `request_id` لكل request فاشل حتى يتمكن فريق الدعم من العثور عليه.
    
*   لا تسجّل prompts أو responses. فقد تحتوي على بيانات شخصية.
    
*   تحقق من `finish_reason`. تعني القيمة `length` أن response تم اقتطاعه.
    
*   سجّل `usage.total_tokens` حتى تتمكن من معرفة مقدار ما تستخدمه كل feature.
    
*   اختر `region` عن قصد، وتأكد من أن header `X-Data-Region` يطابق ما تتوقعه.
    
*   تعامل مع `model_not_found`. لا تفترض أن model ID سيظل موجودًا إلى الأبد. اعرض قائمة models عند بدء التشغيل إذا أمكن.
    
*   راقب المدة التي تستغرقها requests، وأرسل تنبيهًا عندما تصبح أبطأ.
    

## عميل يتبع القائمة[¶](#a-client-that-follows-the-list "Link to this heading")

يتضمن repository عميل Python صغيرًا يغطي عناصر timeout وretry وbackoff وlogging. هذه هي request method الخاصة به.

    def \_post(self, path: str, body: dict) \-> dict:
        for attempt in range(self.max\_retries + 1):
            try:
                response \= self.session.post(
                    f"{self.base\_url}{path}",
                    headers\={"Authorization": f"Bearer {self.api\_key}"},
                    json\=body,
                    timeout\=self.timeout,
                )
            except requests.exceptions.RequestException as exc:
                \# Network failures and timeouts are worth retrying.
                if attempt \== self.max\_retries:
                    raise
                self.\_sleep(attempt, None, f"network error {type(exc).\_\_name\_\_}")
                continue

            if response.status\_code < 400:
                return response.json()

            error \= response.json().get("error", {})
            failure \= LughaError(
                response.status\_code,
                error.get("type", "unknown"),
                error.get("message", ""),
                error.get("request\_id", response.headers.get("X-Request-ID", "unknown")),
            )
            log.warning("Request failed: status=%s type=%s request\_id=%s", failure.status, failure.error\_type, failure.request\_id)

            if response.status\_code not in RETRYABLE\_STATUS or attempt \== self.max\_retries:
                raise failure

            retry\_after \= response.headers.get("Retry-After")
            if retry\_after and float(retry\_after) \> self.max\_retry\_wait:
                raise failure
            self.\_sleep(attempt, retry\_after, f"status {response.status\_code}")

        raise RuntimeError("unreachable")

بعض الخيارات التي تستحق الإشارة إليها:

*   يتوقف مباشرةً إذا طلب server الانتظار لمدة أطول من `max_retry_wait`. عادةً ما يكون request الذي يتوقف لمدة دقيقة أسوأ من فشل واضح.
    
*   يسجّل status وerror type وrequest ID. ولا يسجّل prompt أو response مطلقًا.
    
*   يعيد المحاولة فقط للحالات الموجودة في `RETRYABLE_STATUS`. لن تنجح `400` عند المحاولة الثانية، لذلك يرفعها client مباشرةً.
    

On this page

*   [قائمة التحقق للإنتاج](#)
    *   [قبل النشر](#before-you-deploy)
    *   [عميل يتبع القائمة](#a-client-that-follows-the-list)