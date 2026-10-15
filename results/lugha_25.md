Mwanzo wa haraka - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Mwanzo wa haraka](#)
*   [Uthibitishaji](authentication.html)
*   [Tokeni na lugha](tokens.html)
*   [Makosa](errors.html)
*   [Orodha ya ukaguzi wa production](production.html)
*   [Marejeleo ya API](api-reference.html)
*   [Maamuzi ya nyaraka](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/quickstart.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/quickstart.md "Edit this page")

# Mwanzo wa haraka[¶](#quickstart "Link to this heading")

Fanya ombi lako la kwanza na usome jibu ndani ya takriban dakika tano.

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

Demo key iliyo hapa chini ni ya umma. Ina kikomo cha requests 10 kwa dakika.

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

Request iliyofanikiwa hurudisha status `200` na JSON body kama hii. `id` yako itakuwa tofauti.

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

Model ni stub, kwa hivyo `output` hurudia prompt yako ndani ya sentensi iliyowekwa. Hii hufanya kila mfano kwenye kurasa hizi uweze kurudiwa kwa matokeo yale yale. Kinachojalisha hapa ni muundo wa response.

`id`

ID ya kipekee ya generation hii. Iweke kwenye log ikiwa utahitaji kurejelea generation hii baadaye.

`model`

Model iliyoshughulikia request.

`language`

Language code uliyotuma. Ukiiacha, thamani ya kawaida huwa `en`.

`output`

Maandishi yaliyotengenezwa.

`finish_reason`

Sababu iliyofanya response iishe. `stop` inamaanisha iliisha kawaida. `length` inamaanisha ilifikia kikomo chako cha `max_tokens` na ikakatwa.

`usage`

Idadi ya tokens zilizotumiwa na request. `total_tokens` ni `prompt_tokens` pamoja na `completion_tokens`. Angalia [Tokens and languages](tokens.html) kwa maelezo ya jinsi tokens zinavyohesabiwa.

### Wakati response inakatwa[¶](#when-the-response-is-cut-off "Link to this heading")

Weka `max_tokens` kuwa 10 na utume prompt hiyo hiyo. Output itaacha mapema na `finish_reason` itabadilika kuwa `length`.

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

Ukiona `length` na ulitarajia jibu kamili, ongeza `max_tokens`. Kila model ina kikomo chake, kilichoonyeshwa chini ya `max_output_tokens` katika [model list](#choose-a-model-and-language).

### Response headers[¶](#response-headers "Link to this heading")

Kila response ina headers ambazo ni muhimu kuzifahamu.

Header

Maana

`X-Request-ID`

ID ya kipekee ya request hii. Itaje unapowasiliana na support.

`X-Data-Region`

Region iliyochakata request. Inapatikana tu kwenye `/v1/generate`.

`X-RateLimit-Limit`

Idadi ya requests unazopata kwa dakika.

`X-RateLimit-Remaining`

Idadi ya requests zilizobaki katika dakika ya sasa.

`X-RateLimit-Reset`

Idadi ya sekunde hadi counter ijipange upya.

## Chagua model na lugha[¶](#choose-a-model-and-language "Link to this heading")

Orodhesha models ili kuona kila moja inakubali lugha zipi.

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

Language codes ni `en` English, `sw` Swahili, `ha` Hausa, `yo` Yoruba, `lg` Luganda na `am` Amharic. Ukituma lugha ambayo model haiungi mkono, utapata error ya `unsupported_language` inayoorodhesha lugha inazounga mkono. Angalia [Errors](errors.html).

## Chagua region[¶](#choose-a-region "Link to this heading")

Parameter ya `region` huiambia service mahali pa kuchakata request yako. Tumia `ke` kwa Kenya, `ug` kwa Uganda, `ma` kwa Morocco au `mu` kwa Mauritius. Ukiiacha, default ni `ke`. Response header ya `X-Data-Region` huthibitisha mahali request ilitekelezwa.

## Hatua zinazofuata[¶](#next-steps "Link to this heading")

*   [Authentication](authentication.html) inaeleza keys kwa undani zaidi.
    
*   [Errors](errors.html) inaeleza kila error na ni zipi za kujaribu tena.
    
*   [Production checklist](production.html) ndiyo ya kukagua kabla ya ku-release.
    

On this page

*   [Mwanzo wa haraka](#)
    *   [1\. Start the service](#start-the-service)
    *   [2\. Set your environment](#set-your-environment)
    *   [3\. Send your first request](#send-your-first-request)
    *   [4\. Read the response](#read-the-response)
        *   [Wakati response inakatwa](#when-the-response-is-cut-off)
        *   [Response headers](#response-headers)
    *   [Chagua model na lugha](#choose-a-model-and-language)
    *   [Chagua region](#choose-a-region)
    *   [Hatua zinazofuata](#next-steps)

◎ Kiswahili ⌄

Language

[English](/lugha-api-docs/quickstart.html)[Français](/lugha-api-docs/fr/quickstart.html)[Português](/lugha-api-docs/pt/quickstart.html)[Kiswahili✓](/lugha-api-docs/sw/quickstart.html)[Zulu](/lugha-api-docs/zu/quickstart.html)[Yorùbá](/lugha-api-docs/yo/quickstart.html)[العربية](/lugha-api-docs/ar/quickstart.html)