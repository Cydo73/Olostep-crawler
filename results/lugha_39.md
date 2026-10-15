Ukuqalisa ngokushesha - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ukuqalisa ngokushesha](#)
*   [Ukuqinisekiswa](authentication.html)
*   [Ama-token nezilimi](tokens.html)
*   [Amaphutha](errors.html)
*   [Uhlu lokuhlola lwe-production](production.html)
*   [Ireferensi ye-API](api-reference.html)
*   [Izinqumo zedokhumenti](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/quickstart.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/quickstart.md "Edit this page")

# Ukuqalisa ngokushesha[¶](#quickstart "Link to this heading")

Yenza i-request yakho yokuqala bese ufunda impendulo cishe emizuzwini emihlanu.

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

Note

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

I-demo key engezansi isesidlangalaleni. Inomkhawulo wama-request angu-10 ngomzuzu.

 macOS and Linux

export LUGHA\_API\_KEY\="lugha\_demo\_key"
export LUGHA\_BASE\_URL\="http://localhost:8000"

 Windows PowerShell

$env:LUGHA\_API\_KEY \= "lugha\_demo\_key"
$env:LUGHA\_BASE\_URL \= "http://localhost:8000"

Note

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

I-request ephumelele ibuyisa i-status `200` kanye ne-JSON body efana nale. I-`id` yakho izohluka.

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

I-model iyi-stub, ngakho i-`output` iphinda i-prompt yakho ngaphakathi komusho ongaguquki. Lokhu kwenza zonke izibonelo kula makhasi ziphindaphindeke. Okubalulekile lapha ukwakheka kwe-response.

`id`

I-ID eyingqayizivele yalokhu kukhiqizwa. Yifake ku-log uma uzodinga ukubhekisela kulokhu kukhiqizwa kamuva.

`model`

I-model ephethe i-request.

`language`

I-language code oyithumile. Uma uyishiya ngaphandle, okuzenzakalelayo ngu-`en`.

`output`

Umbhalo okhiqiziwe.

`finish_reason`

Isizathu sokuthi i-response iphele. `stop` kusho ukuthi iphele ngokwemvelo. `length` kusho ukuthi ifinyelele kumkhawulo wakho we-`max_tokens` yabe isikwa.

`usage`

Inani lama-token asetshenziswe yi-request. `total_tokens` yi-`prompt_tokens` kanye ne-`completion_tokens`. Bheka [Tokens and languages](tokens.html) ukuze ubone ukuthi ama-token abalwa kanjani.

### Lapho i-response isikwa[¶](#when-the-response-is-cut-off "Link to this heading")

Setha i-`max_tokens` ibe ngu-10 bese uthumela i-prompt efanayo. I-output izoma kusenesikhathi futhi i-`finish_reason` ishintshe ibe yi-`length`.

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

Uma ubona `length` futhi ubulindele impendulo ephelele, khulisa `max_tokens`. I-model ngayinye inomkhawulo wayo, obhalwe ngaphansi kwama-`max_output_tokens` ku-[model list](#choose-a-model-and-language).

### Ama-response headers[¶](#response-headers "Link to this heading")

Yonke i-response inama-header okufanele uwazi.

I-Header

Incazelo

`X-Request-ID`

I-ID eyingqayizivele yale request. Yisho uma uxhumana ne-support.

`X-Data-Region`

I-region ecubungule i-request. Itholakala kuphela ku-`/v1/generate`.

`X-RateLimit-Limit`

Inani lama-request owatholayo ngomzuzu.

`X-RateLimit-Remaining`

Inani lama-request asele kuwe kule minithi.

`X-RateLimit-Reset`

Inani lamasekhondi kuze i-counter iqale kabusha.

## Khetha i-model nolimi[¶](#choose-a-model-and-language "Link to this heading")

Bhala uhlu lwama-model ukuze ubone ukuthi ngayinye yamukela ziphi izilimi.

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

Ama-language codes yi-`en` English, `sw` Swahili, `ha` Hausa, `yo` Yoruba, `lg` Luganda kanye ne-`am` Amharic. Uma uthumela ulimi i-model engalusekeli, uzothola i-error `unsupported_language` ebala izilimi elizisekelayo. Bheka [Errors](errors.html).

## Khetha i-region[¶](#choose-a-region "Link to this heading")

I-parameter `region` itshela i-service ukuthi i-request yakho icutshungulwe kuphi. Sebenzisa `ke` eKenya, `ug` e-Uganda, `ma` e-Morocco noma `mu` eMauritius. Uma uyishiya ngaphandle, okuzenzakalelayo ngu-`ke`. I-response header `X-Data-Region` iqinisekisa ukuthi i-request yenzeke kuphi.

## Izinyathelo ezilandelayo[¶](#next-steps "Link to this heading")

*   [Authentication](authentication.html) ichaza ama-key ngokuningiliziwe.
    
*   [Errors](errors.html) ichaza wonke ama-error nokuthi yimaphi okufanele uzame futhi.
    
*   [Production checklist](production.html) yilokho okufanele ukubuyekeze ngaphambi kokuthi ukhiphe uhlelo.
    

On this page

*   [Ukuqalisa ngokushesha](#)
    *   [1\. Start the service](#start-the-service)
    *   [2\. Set your environment](#set-your-environment)
    *   [3\. Send your first request](#send-your-first-request)
    *   [4\. Read the response](#read-the-response)
        *   [Lapho i-response isikwa](#when-the-response-is-cut-off)
        *   [Ama-response headers](#response-headers)
    *   [Khetha i-model nolimi](#choose-a-model-and-language)
    *   [Khetha i-region](#choose-a-region)
    *   [Izinyathelo ezilandelayo](#next-steps)

◎ Zulu ⌄

Language

[English](/lugha-api-docs/quickstart.html)[Français](/lugha-api-docs/fr/quickstart.html)[Português](/lugha-api-docs/pt/quickstart.html)[Kiswahili](/lugha-api-docs/sw/quickstart.html)[Zulu✓](/lugha-api-docs/zu/quickstart.html)[Yorùbá](/lugha-api-docs/yo/quickstart.html)[العربية](/lugha-api-docs/ar/quickstart.html)