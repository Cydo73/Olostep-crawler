Início rápido - Lugha Reference API         [Skip to content](#furo-main-content)

[

Lugha Reference API

](index.html)

[Lugha Reference API](index.html)

  

*   [Início rápido](#)
*   [Autenticação](authentication.html)
*   [Tokens e idiomas](tokens.html)
*   [Erros](errors.html)
*   [Lista de verificação de produção](production.html)
*   [Referência da API](api-reference.html)
*   [Decisões de documentação](documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/quickstart.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/quickstart.md "Edit this page")

Início rápido[¶](#quickstart "Link to this heading")
====================================================

Faça sua primeira requisição e leia a resposta em cerca de cinco minutos.

To run the service you need Git and Python 3.9 or later. To send requests you need one of these: curl, PowerShell (built into Windows), Python with the `requests` package, or Node.js 18 or later.

1\. Start the service[¶](#start-the-service "Link to this heading")
-------------------------------------------------------------------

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

Nota

If activation fails with «running scripts is disabled on this system», run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` and activate again. The change only lasts for this window.

When the service is ready, the terminal prints a line that ends with `Uvicorn running on http://127.0.0.1:8000`. Leave this window open, because the service stops when you close it. Open a second terminal window for the rest of this page.

Check that the service is running:

 macOS and Linux

curl http://localhost:8000/health

 Windows PowerShell

Invoke-RestMethod http://localhost:8000/health | ConvertTo-Json \-Compress

You should see `{"status":"ok"}`.

2\. Set your environment[¶](#set-your-environment "Link to this heading")
-------------------------------------------------------------------------

Your API key and the server address live in environment variables, so they never end up in your code. Run these in your second terminal window.

A chave de demonstração abaixo é pública. Ela é limitada a 10 requisições por minuto.

 macOS and Linux

export LUGHA\_API\_KEY\="lugha\_demo\_key"
export LUGHA\_BASE\_URL\="http://localhost:8000"

 Windows PowerShell

$env:LUGHA\_API\_KEY \= "lugha\_demo\_key"
$env:LUGHA\_BASE\_URL \= "http://localhost:8000"

Nota

These settings last only for the window where you ran them. If you open a new window, set them again.

3\. Send your first request[¶](#send-your-first-request "Link to this heading")
-------------------------------------------------------------------------------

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

4\. Read the response[¶](#read-the-response "Link to this heading")
-------------------------------------------------------------------

Uma requisição bem-sucedida retorna o status `200` e um corpo JSON como este. Seu `id` será diferente.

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

O modelo é um stub, então `output` repete seu prompt dentro de uma frase fixa. Isso mantém todos os exemplos destas páginas reproduzíveis. O que importa aqui é a estrutura da resposta.

`id`

Um ID exclusivo para esta geração. Registre-o nos logs se precisar referenciar essa geração posteriormente.

`model`

O modelo que processou a requisição.

`language`

O código de idioma que você enviou. Se você não o informar, o padrão será `en`.

`output`

O texto gerado.

`finish_reason`

O motivo pelo qual a resposta terminou. `stop` significa que ela terminou naturalmente. `length` significa que atingiu seu limite `max_tokens` e foi interrompida.

`usage`

Quantos tokens a requisição utilizou. `total_tokens` é `prompt_tokens` mais `completion_tokens`. Consulte [Tokens and languages](tokens.html) para saber como os tokens são contabilizados.

### Quando a resposta é interrompida[¶](#when-the-response-is-cut-off "Link to this heading")

Defina `max_tokens` como 10 e envie o mesmo prompt. A saída será encerrada mais cedo e `finish_reason` mudará para `length`.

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

Se você vir `length` e esperava uma resposta completa, aumente `max_tokens`. Cada modelo tem seu próprio limite máximo, listado em `max_output_tokens` na [lista de modelos](#choose-a-model-and-language).

### Cabeçalhos da resposta[¶](#response-headers "Link to this heading")

Toda resposta contém cabeçalhos que vale a pena conhecer.

Cabeçalho

Significado

`X-Request-ID`

ID exclusivo desta requisição. Informe-o quando entrar em contato com o suporte.

`X-Data-Region`

A região que processou a requisição. Disponível apenas em `/v1/generate`.

`X-RateLimit-Limit`

Quantas requisições você pode fazer por minuto.

`X-RateLimit-Remaining`

Quantas requisições você ainda tem na minuto atual.

`X-RateLimit-Reset`

Segundos até o contador ser redefinido.

Escolha um modelo e um idioma[¶](#choose-a-model-and-language "Link to this heading")
-------------------------------------------------------------------------------------

Liste os modelos para ver quais idiomas cada um aceita.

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

Os códigos de idioma são `en` inglês, `sw` suaíli, `ha` hauçá, `yo` iorubá, `lg` luganda e `am` amárico. Se você enviar um idioma que o modelo não oferece suporte, receberá um erro `unsupported_language` que lista os idiomas aceitos. Consulte [Errors](errors.html).

Escolha uma região[¶](#choose-a-region "Link to this heading")
--------------------------------------------------------------

O parâmetro `region` informa ao serviço onde processar sua requisição. Use `ke` para o Quênia, `ug` para Uganda, `ma` para Marrocos ou `mu` para Maurício. Se você não o informar, o padrão será `ke`. O cabeçalho de resposta `X-Data-Region` confirma onde a requisição foi executada.

Próximos passos[¶](#next-steps "Link to this heading")
------------------------------------------------------

*   [Authentication](authentication.html) explica as chaves em mais detalhes.
    
*   [Errors](errors.html) aborda todos os erros e quais devem ser repetidos.
    
*   [Production checklist](production.html) mostra o que revisar antes de publicar.
    

On this page

*   [Início rápido](#)
    *   [1\. Start the service](#start-the-service)
    *   [2\. Set your environment](#set-your-environment)
    *   [3\. Send your first request](#send-your-first-request)
    *   [4\. Read the response](#read-the-response)
        *   [Quando a resposta é interrompida](#when-the-response-is-cut-off)
        *   [Cabeçalhos da resposta](#response-headers)
    *   [Escolha um modelo e um idioma](#choose-a-model-and-language)
    *   [Escolha uma região](#choose-a-region)
    *   [Próximos passos](#next-steps)

◎ Português ⌄

Language

[English](/lugha-api-docs/quickstart.html)[Français](/lugha-api-docs/fr/quickstart.html)[Português✓](/lugha-api-docs/pt/quickstart.html)[Kiswahili](/lugha-api-docs/sw/quickstart.html)[Zulu](/lugha-api-docs/zu/quickstart.html)[Yorùbá](/lugha-api-docs/yo/quickstart.html)[العربية](/lugha-api-docs/ar/quickstart.html)