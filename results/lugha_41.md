Ìbẹ̀rẹ̀ kíákíá - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Ìbẹ̀rẹ̀ kíákíá](#)
*   [Ìmúdájú](authentication.html)
*   [Àwọn token àti àwọn èdè](tokens.html)
*   [Àṣìṣe](errors.html)
*   [Àkójọ ìṣàyẹ̀wò production](production.html)
*   [Ìtọ́kasí API](api-reference.html)
*   [Àwọn ìpinnu lórí ìwé àlàyé](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/quickstart.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/quickstart.md "Edit this page")

# Ìbẹ̀rẹ̀ kíákíá[¶](#quickstart "Link to this heading")

Ṣe request rẹ àkọ́kọ́ kí o sì ka response rẹ̀ ní nǹkan bí ìṣẹ́jú márùn-ún.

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

Demo key tó wà nísàlẹ̀ jẹ́ ti gbogbo ènìyàn. Ó ní ààlà requests mẹ́wàá fún ìṣẹ́jú kan.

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

Request tí ó ṣàṣeyọrí máa ń dá status `200` àti JSON body bí èyí padà. `id` rẹ yóò yàtọ̀.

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

Model náà jẹ́ stub, nítorí náà `output` máa ń tún prompt rẹ ṣe nínú gbolóhùn tí a ti ṣètò. Èyí ń jẹ́ kí gbogbo àpẹẹrẹ tó wà lórí àwọn ojúewé wọ̀nyí ṣeé tún ṣe. Àkópọ̀ response náà ni ohun tó ṣe pàtàkì níbí.

`id`

ID aláìlẹ́gbẹ́ fún generation yìí. Ṣe log rẹ̀ tí o bá nílò láti tọ́ka sí generation náà lẹ́yìn náà.

`model`

Model tó bójú tó request náà.

`language`

Language code tí o rán. Tí o bá fi sílẹ̀, iye àkọ́kọ́ rẹ̀ yóò jẹ́ `en`.

`output`

Ọ̀rọ̀ tí a ṣe jáde.

`finish_reason`

Ìdí tí response fi parí. `stop` túmọ̀ sí pé ó parí lọ́nà àdáyébá. `length` túmọ̀ sí pé ó dé ààlà `max_tokens` rẹ̀ tí a sì gé e kúrò.

`usage`

Iye tokens tí request náà lò. `total_tokens` jẹ́ `prompt_tokens` àti `completion_tokens` papọ̀. Wo [Tokens and languages](tokens.html) láti mọ bí a ṣe ń ka tokens.

### Nígbà tí a bá gé response kúrò[¶](#when-the-response-is-cut-off "Link to this heading")

Ṣètò `max_tokens` sí 10 kí o sì rán prompt kan náà. Output yóò dáwọ́ dúró ní kùtùkùtù, `finish_reason` yóò sì yí padà sí `length`.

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

Tí o bá rí `length` tí o sì ń retí ìdáhùn pípé, gbé `max_tokens` sókè. Model kọ̀ọ̀kan ní ààlà tirẹ̀, èyí tí a ṣe àkójọ lábẹ́ `max_output_tokens` ní [model list](#choose-a-model-and-language).

### Response headers[¶](#response-headers "Link to this heading")

Gbogbo response ní àwọn headers tí ó yẹ kí o mọ̀ nípa wọn.

Header

Ìtumọ̀

`X-Request-ID`

ID aláìlẹ́gbẹ́ fún request yìí. Tọ́ka sí i nígbà tí o bá kàn sí support.

`X-Data-Region`

Region tó ṣe request náà. Ó wà lórí `/v1/generate` nìkan.

`X-RateLimit-Limit`

Iye requests tí o lè ṣe fún ìṣẹ́jú kan.

`X-RateLimit-Remaining`

Iye requests tó kù fún ọ nínú ìṣẹ́jú tó wà lọ́wọ́.

`X-RateLimit-Reset`

Iṣẹ́jú-aaya mélòó kan ló kù kí counter tún bẹ̀rẹ̀.

## Yan model àti èdè[¶](#choose-a-model-and-language "Link to this heading")

Ṣe àkójọ models láti rí àwọn èdè tí ọkọ̀ọ̀kan gba.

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

Àwọn language codes ni `en` English, `sw` Swahili, `ha` Hausa, `yo` Yoruba, `lg` Luganda àti `am` Amharic. Tí o bá rán èdè tí model kò ṣe àtìlẹ́yìn fún, o máa gba error `unsupported_language` tí ó ṣe àkójọ àwọn èdè tí ó ń ṣe àtìlẹ́yìn fún. Wo [Errors](errors.html).

## Yan region[¶](#choose-a-region "Link to this heading")

Parameter `region` ń sọ fún service ibi tí ó yẹ kí ó ṣe request rẹ. Lo `ke` fún Kenya, `ug` fún Uganda, `ma` fún Morocco tàbí `mu` fún Mauritius. Tí o bá fi sílẹ̀, ààyè àkọ́kọ́ jẹ́ `ke`. Response header `X-Data-Region` máa ń jẹ́rìí ibi tí request náà ti ṣiṣẹ́.

## Àwọn ìgbésẹ̀ tó kàn[¶](#next-steps "Link to this heading")

*   [Authentication](authentication.html) ṣàlàyé keys ní kíkún síi.
    
*   [Errors](errors.html) bo gbogbo errors àti àwọn tí o yẹ kí o gbìyànjú lẹ́ẹ̀kansi.
    
*   [Production checklist](production.html) ni ohun tí o yẹ kí o ṣàyẹ̀wò kí o tó tu ohun èlò náà jáde.
    

On this page

*   [Ìbẹ̀rẹ̀ kíákíá](#)
    *   [1\. Start the service](#start-the-service)
    *   [2\. Set your environment](#set-your-environment)
    *   [3\. Send your first request](#send-your-first-request)
    *   [4\. Read the response](#read-the-response)
        *   [Nígbà tí a bá gé response kúrò](#when-the-response-is-cut-off)
        *   [Response headers](#response-headers)
    *   [Yan model àti èdè](#choose-a-model-and-language)
    *   [Yan region](#choose-a-region)
    *   [Àwọn ìgbésẹ̀ tó kàn](#next-steps)

◎ Yorùbá ⌄

Language

[English](/lugha-api-docs/quickstart.html)[Français](/lugha-api-docs/fr/quickstart.html)[Português](/lugha-api-docs/pt/quickstart.html)[Kiswahili](/lugha-api-docs/sw/quickstart.html)[Zulu](/lugha-api-docs/zu/quickstart.html)[Yorùbá✓](/lugha-api-docs/yo/quickstart.html)[العربية](/lugha-api-docs/ar/quickstart.html)