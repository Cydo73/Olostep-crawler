البدء السريع - Lugha Reference API       Menu Expand Light mode Dark mode Auto light/dark, in light mode Auto light/dark, in dark mode   [Skip to content](#furo-main-content)

[Lugha Reference API](https://cydo73.github.io/lugha-api-docs/ar/index.html)

  

*   [البدء السريع](#)
*   [المصادقة](https://cydo73.github.io/lugha-api-docs/ar/authentication.html)
*   [الرموز واللغات](https://cydo73.github.io/lugha-api-docs/ar/tokens.html)
*   [الأخطاء](https://cydo73.github.io/lugha-api-docs/ar/errors.html)
*   [قائمة التحقق للإنتاج](https://cydo73.github.io/lugha-api-docs/ar/production.html)
*   [مرجع واجهة برمجة التطبيقات](https://cydo73.github.io/lugha-api-docs/ar/api-reference.html)
*   [قرارات التوثيق](https://cydo73.github.io/lugha-api-docs/ar/documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/quickstart.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/quickstart.md "Edit this page")

# البدء السريع[¶](#quickstart "Link to this heading")

أرسل طلبك الأول واقرأ الاستجابة في غضون خمس دقائق تقريبًا.

To run the service you need Git and Python 3.9 or later. To send requests you need one of these: curl, PowerShell (built into Windows), Python with the `requests` package, or Node.js 18 or later.

## 1\. Start the service[¶](#start-the-service "Link to this heading")

Lugha is a small service that runs on your own computer, so you can follow every example without signing up for anything. Open a terminal and run these commands. Pick the tab for your system.

 macOS and Linux

git clone https://github.com/Cydo73/lugha-api-docs.git
cd lugha-api-docs
python3 \-m venv .venv
source .venv/bin/activate
pip install \-r requirements.txt
uvicorn app.main:app

 Windows PowerShell

git clone https://github.com/Cydo73/lugha-api-docs.git
cd lugha-api-docs
python \-m venv .venv
.venv\\Scripts\\Activate.ps1
pip install \-r requirements.txt
uvicorn app.main:app

ملاحظة

If activation fails with "running scripts is disabled on this system", run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` and activate again. The change only lasts for this window.

When the service is ready, the terminal prints a line that ends with `Uvicorn running on http://127.0.0.1:8000`. Leave this window open, because the service stops when you close it. Open a second terminal window for the rest of this page.

Check that the service is running:

 macOS and Linux

curl http://localhost:8000/health

 Windows PowerShell

Invoke-RestMethod http://localhost:8000/health | ConvertTo-Json \-Compress

You should see `{"status":"ok"}`.

## 2\. Set your environment[¶](#set-your-environment "Link to this heading")

Your API key and the server address live in environment variables, so they never end up in your code. Run these in your second terminal window.

مفتاح العرض التوضيحي أدناه عام. وهو محدود بـ10 requests في الدقيقة.

 macOS and Linux

export LUGHA\_API\_KEY\="lugha\_demo\_key"
export LUGHA\_BASE\_URL\="http://localhost:8000"

 Windows PowerShell

$env:LUGHA\_API\_KEY \= "lugha\_demo\_key"
$env:LUGHA\_BASE\_URL \= "http://localhost:8000"

ملاحظة

These settings last only for the window where you ran them. If you open a new window, set them again.

## 3\. Send your first request[¶](#send-your-first-request "Link to this heading")

Ask the large model a question. Each example is a file in the `examples` folder of the repository you cloned. In your second window, go to the repository folder, then paste the code or run the file. Pick the tab for your language.

 curl

BASE\_URL\="${LUGHA\_BASE\_URL:-http://localhost:8000}"
API\_KEY\="${LUGHA\_API\_KEY:?Set LUGHA\_API\_KEY first}"

curl "$BASE\_URL/v1/generate" \\
  \-H "Authorization: Bearer $API\_KEY" \\
  \-H "Content-Type: application/json" \\
  \-d '{
    "model": "lugha-demo-large",
    "prompt": "Explain Kampala to a developer visiting Uganda for the first time.",
    "language": "en",
    "max\_tokens": 64,
    "region": "ug"
  }'

Or run the file:

bash examples/curl/quickstart.sh

 PowerShell

$baseUrl \= if ($env:LUGHA\_BASE\_URL) { $env:LUGHA\_BASE\_URL } else { "http://localhost:8000" }

if (\-not $env:LUGHA\_API\_KEY) {
    throw "Set LUGHA\_API\_KEY first"
}

$body \= @{
    model      \= "lugha-demo-large"
    prompt     \= "Explain Kampala to a developer visiting Uganda for the first time."
    language   \= "en"
    max\_tokens \= 64
    region     \= "ug"
} | ConvertTo-Json

$data \= Invoke-RestMethod \-Method Post \-Uri "$baseUrl/v1/generate" \`
    \-Headers @{ Authorization \= "Bearer $env:LUGHA\_API\_KEY" } \`
    \-ContentType "application/json" \`
    \-Body $body

Write-Output $data.output
Write-Output "Tokens used: $($data.usage.total\_tokens)"

Or run the file:

.\\examples\\powershell\\quickstart.ps1

 Python

import os

import requests

BASE\_URL \= os.environ.get("LUGHA\_BASE\_URL", "http://localhost:8000")
API\_KEY \= os.environ\["LUGHA\_API\_KEY"\]

response \= requests.post(
    f"{BASE\_URL}/v1/generate",
    headers\={"Authorization": f"Bearer {API\_KEY}"},
    json\={
        "model": "lugha-demo-large",
        "prompt": "Explain Kampala to a developer visiting Uganda for the first time.",
        "language": "en",
        "max\_tokens": 64,
        "region": "ug",
    },
    timeout\=30,
)
response.raise\_for\_status()

data \= response.json()
print(data\["output"\])
print("Tokens used:", data\["usage"\]\["total\_tokens"\])

Install the `requests` package once, then run the file. Use `python` on Windows and `python3` on macOS and Linux.

pip install requests
python3 examples/python/quickstart.py

 JavaScript

const baseUrl \= process.env.LUGHA\_BASE\_URL ?? "http://localhost:8000";
const apiKey \= process.env.LUGHA\_API\_KEY;

if (!apiKey) {
  throw new Error("Set LUGHA\_API\_KEY first");
}

const response \= await fetch(\`${baseUrl}/v1/generate\`, {
  method: "POST",
  headers: {
    Authorization: \`Bearer ${apiKey}\`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model: "lugha-demo-large",
    prompt: "Explain Kampala to a developer visiting Uganda for the first time.",
    language: "en",
    max\_tokens: 64,
    region: "ug",
  }),
});

const data \= await response.json();

if (!response.ok) {
  throw new Error(\`${data.error.type}: ${data.error.message} (${data.error.request\_id})\`);
}

console.log(data.output);
console.log("Tokens used:", data.usage.total\_tokens);

Run the file:

node examples/javascript/quickstart.mjs

## 4\. Read the response[¶](#read-the-response "Link to this heading")

يعيد request الناجح status `200` وJSON body بهذا الشكل. ستكون قيمة `id` الخاصة بك مختلفة.

{
  "id": "gen\_955dad72d7bd",
  "model": "lugha-demo-large",
  "language": "en",
  "output": "This is a mock response from lugha-demo-large. Prompt received: Explain Kampala to a developer visiting Uganda for the first time.",
  "finish\_reason": "stop",
  "usage": {
    "prompt\_tokens": 19,
    "completion\_tokens": 36,
    "total\_tokens": 55
  }
}

النموذج عبارة عن stub، لذلك يكرر `output` الـprompt الخاص بك داخل جملة ثابتة. وهذا يجعل كل مثال في هذه الصفحات قابلاً لإعادة الإنتاج. المهم هنا هو بنية response.

`id`

معرّف ID فريد لهذه generation. سجّله إذا احتجت إلى الرجوع إلى generation هذه لاحقًا.

`model`

النموذج الذي عالج request.

`language`

language code الذي أرسلته. إذا تركته، فالقيمة الافتراضية هي `en`.

`output`

النص الذي تم إنشاؤه.

`finish_reason`

سبب انتهاء response. تعني `stop` أنها انتهت بشكل طبيعي. وتعني `length` أنها وصلت إلى حد `max_tokens` الخاص بك وتم اقتطاعها.

`usage`

عدد tokens التي استخدمها request. قيمة `total_tokens` هي `prompt_tokens` بالإضافة إلى `completion_tokens`. راجع [Tokens and languages](https://cydo73.github.io/lugha-api-docs/ar/tokens.html) لمعرفة كيفية حساب tokens.

### عندما يتم اقتطاع الاستجابة[¶](#when-the-response-is-cut-off "Link to this heading")

عيّن `max_tokens` إلى 10 وأرسل الـprompt نفسه. سيتوقف output مبكرًا، وسيتغير `finish_reason` إلى `length`.

{
  "id": "gen\_6b8a83382d2d",
  "model": "lugha-demo-large",
  "language": "en",
  "output": "This is a mock response from",
  "finish\_reason": "length",
  "usage": {
    "prompt\_tokens": 19,
    "completion\_tokens": 7,
    "total\_tokens": 26
  }
}

إذا رأيت `length` وكنت تتوقع إجابة كاملة، فارفع قيمة `max_tokens`. لكل نموذج حد أقصى خاص به، وهو مذكور تحت `max_output_tokens` في [model list](#choose-a-model-and-language).

### رؤوس الاستجابة[¶](#response-headers "Link to this heading")

تحتوي كل response على headers من المفيد معرفتها.

الرأس

المعنى

`X-Request-ID`

معرّف ID فريد لهذا request. اذكره عند التواصل مع support.

`X-Data-Region`

المنطقة التي عالجت request. وهي متاحة فقط على `/v1/generate`.

`X-RateLimit-Limit`

عدد requests المسموح بها لك في الدقيقة.

`X-RateLimit-Remaining`

عدد requests المتبقية لك خلال الدقيقة الحالية.

`X-RateLimit-Reset`

عدد الثواني حتى تتم إعادة ضبط العداد.

## اختيار نموذج ولغة[¶](#choose-a-model-and-language "Link to this heading")

اعرض قائمة النماذج لمعرفة اللغات التي يقبلها كل نموذج.

 macOS and Linux

curl "$LUGHA\_BASE\_URL/v1/models" \-H "Authorization: Bearer $LUGHA\_API\_KEY"

 Windows PowerShell

Invoke-RestMethod "$env:LUGHA\_BASE\_URL/v1/models" \-Headers @{ Authorization \= "Bearer $env:LUGHA\_API\_KEY" } | ConvertTo-Json \-Depth 5

{
  "data": \[
    {
      "id": "lugha-demo-small",
      "max\_output\_tokens": 128,
      "languages": \["en", "sw", "lg"\]
    },
    {
      "id": "lugha-demo-large",
      "max\_output\_tokens": 512,
      "languages": \["en", "sw", "ha", "yo", "lg", "am"\]
    }
  \]
}

رموز اللغات هي `en` للإنجليزية، و`sw` للسواحيلية، و`ha` للهوسا، و`yo` لليوروبا، و`lg` للوغندا، و`am` للأمهرية. إذا أرسلت لغة لا يدعمها النموذج، فستحصل على خطأ `unsupported_language` يعرض اللغات التي يدعمها. راجع [Errors](https://cydo73.github.io/lugha-api-docs/ar/errors.html).

## اختيار منطقة[¶](#choose-a-region "Link to this heading")

يحدد معامل `region` للخدمة المكان الذي تتم فيه معالجة request. استخدم `ke` لكينيا، و`ug` لأوغندا، و`ma` للمغرب، أو `mu` لموريشيوس. إذا تركته، فالقيمة الافتراضية هي `ke`. ويؤكد response header `X-Data-Region` المكان الذي تم فيه تنفيذ request.

## الخطوات التالية[¶](#next-steps "Link to this heading")

*   [Authentication](https://cydo73.github.io/lugha-api-docs/ar/authentication.html) يشرح المفاتيح بمزيد من التفصيل.
    
*   [Errors](https://cydo73.github.io/lugha-api-docs/ar/errors.html) يغطي جميع الأخطاء والأخطاء التي يمكن إعادة محاولة تنفيذها.
    
*   [Production checklist](https://cydo73.github.io/lugha-api-docs/ar/production.html) يوضح ما يجب مراجعته قبل نشر التطبيق.
    

On this page

*   [البدء السريع](#)
    *   [1\. Start the service](#start-the-service)
    *   [2\. Set your environment](#set-your-environment)
    *   [3\. Send your first request](#send-your-first-request)
    *   [4\. Read the response](#read-the-response)
        *   [عندما يتم اقتطاع الاستجابة](#when-the-response-is-cut-off)
        *   [رؤوس الاستجابة](#response-headers)
    *   [اختيار نموذج ولغة](#choose-a-model-and-language)
    *   [اختيار منطقة](#choose-a-region)
    *   [الخطوات التالية](#next-steps)