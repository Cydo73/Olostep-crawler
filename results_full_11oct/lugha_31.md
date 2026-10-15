Quickstart - Lugha Reference API       Menu Expand Light mode Dark mode Auto light/dark, in light mode Auto light/dark, in dark mode   [Skip to content](#furo-main-content)

[Lugha Reference API](https://cydo73.github.io/lugha-api-docs/index.html)

  

*   [Quickstart](#)
*   [Authentication](https://cydo73.github.io/lugha-api-docs/authentication.html)
*   [Tokens and languages](https://cydo73.github.io/lugha-api-docs/tokens.html)
*   [Errors](https://cydo73.github.io/lugha-api-docs/errors.html)
*   [Production checklist](https://cydo73.github.io/lugha-api-docs/production.html)
*   [API reference](https://cydo73.github.io/lugha-api-docs/api-reference.html)
*   [Documentation decisions](https://cydo73.github.io/lugha-api-docs/documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/quickstart.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/quickstart.md "Edit this page")

# Quickstart[¶](#quickstart "Link to this heading")

Make your first request and read the response in about five minutes.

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

If activation fails with “running scripts is disabled on this system”, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` and activate again. The change only lasts for this window.

When the service is ready, the terminal prints a line that ends with `Uvicorn running on http://127.0.0.1:8000`. Leave this window open, because the service stops when you close it. Open a second terminal window for the rest of this page.

Check that the service is running:

 macOS and Linux

curl http://localhost:8000/health

 Windows PowerShell

Invoke-RestMethod http://localhost:8000/health | ConvertTo-Json \-Compress

You should see `{"status":"ok"}`.

## 2\. Set your environment[¶](#set-your-environment "Link to this heading")

Your API key and the server address live in environment variables, so they never end up in your code. Run these in your second terminal window.

The demo key below is public. It is limited to 10 requests per minute.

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

A successful request returns status `200` and a JSON body like this. Your `id` will differ.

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

The model is a stub, so `output` repeats your prompt inside a fixed sentence. That keeps every example on these pages reproducible. The shape of the response is what matters here.

`id`

A unique ID for this generation. Log it if you need to refer to the generation later.

`model`

The model that handled the request.

`language`

The language code you sent. If you leave it out, it defaults to `en`.

`output`

The generated text.

`finish_reason`

Why the response ended. `stop` means it finished naturally. `length` means it hit your `max_tokens` limit and was cut off.

`usage`

How many tokens the request used. `total_tokens` is `prompt_tokens` plus `completion_tokens`. See [Tokens and languages](https://cydo73.github.io/lugha-api-docs/tokens.html) for how tokens are counted.

### When the response is cut off[¶](#when-the-response-is-cut-off "Link to this heading")

Set `max_tokens` to 10 and send the same prompt. The output stops early and `finish_reason` changes to `length`.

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

If you see `length` and you expected a full answer, raise `max_tokens`. Each model has its own ceiling, listed under `max_output_tokens` in the [model list](#choose-a-model-and-language).

### Response headers[¶](#response-headers "Link to this heading")

Every response carries headers worth knowing about.

Header

Meaning

`X-Request-ID`

Unique ID for this request. Quote it when you contact support.

`X-Data-Region`

The region that processed the request. Only on `/v1/generate`.

`X-RateLimit-Limit`

How many requests you get per minute.

`X-RateLimit-Remaining`

How many you have left in the current minute.

`X-RateLimit-Reset`

Seconds until the counter resets.

## Choose a model and language[¶](#choose-a-model-and-language "Link to this heading")

List the models to see which languages each one accepts.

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

The language codes are `en` English, `sw` Swahili, `ha` Hausa, `yo` Yoruba, `lg` Luganda and `am` Amharic. If you send a language the model does not support, you get an `unsupported_language` error that lists the ones it does. See [Errors](https://cydo73.github.io/lugha-api-docs/errors.html).

## Choose a region[¶](#choose-a-region "Link to this heading")

The `region` parameter tells the service where to process your request. Use `ke` for Kenya, `ug` for Uganda, `ma` for Morocco or `mu` for Mauritius. If you leave it out, the default is `ke`. The `X-Data-Region` response header confirms where the request ran.

## Next steps[¶](#next-steps "Link to this heading")

*   [Authentication](https://cydo73.github.io/lugha-api-docs/authentication.html) explains keys in more detail.
    
*   [Errors](https://cydo73.github.io/lugha-api-docs/errors.html) covers every error and which ones to retry.
    
*   [Production checklist](https://cydo73.github.io/lugha-api-docs/production.html) is what to review before you ship.
    

On this page

*   [Quickstart](#)
    *   [1\. Start the service](#start-the-service)
    *   [2\. Set your environment](#set-your-environment)
    *   [3\. Send your first request](#send-your-first-request)
    *   [4\. Read the response](#read-the-response)
        *   [When the response is cut off](#when-the-response-is-cut-off)
        *   [Response headers](#response-headers)
    *   [Choose a model and language](#choose-a-model-and-language)
    *   [Choose a region](#choose-a-region)
    *   [Next steps](#next-steps)