Démarrage rapide - Lugha Reference API       Menu Expand Light mode Dark mode Auto light/dark, in light mode Auto light/dark, in dark mode   [Skip to content](#furo-main-content)

[Lugha Reference API](https://cydo73.github.io/lugha-api-docs/fr/index.html)

  

*   [Démarrage rapide](#)
*   [Authentification](https://cydo73.github.io/lugha-api-docs/fr/authentication.html)
*   [Tokens et langues](https://cydo73.github.io/lugha-api-docs/fr/tokens.html)
*   [Erreurs](https://cydo73.github.io/lugha-api-docs/fr/errors.html)
*   [Liste de contrôle de production](https://cydo73.github.io/lugha-api-docs/fr/production.html)
*   [Référence de l’API](https://cydo73.github.io/lugha-api-docs/fr/api-reference.html)
*   [Décisions de documentation](https://cydo73.github.io/lugha-api-docs/fr/documentation-decisions.html)

[Back to top](#)

[View this page](https://github.com/Cydo73/lugha-api-docs/blob/main/docs/quickstart.md?plain=true "View this page")

[Edit this page](https://github.com/Cydo73/lugha-api-docs/edit/main/docs/quickstart.md "Edit this page")

# Démarrage rapide[¶](#quickstart "Lien vers cette rubrique")

Effectuez votre première requête et lisez la réponse en environ cinq minutes.

To run the service you need Git and Python 3.9 or later. To send requests you need one of these: curl, PowerShell (built into Windows), Python with the `requests` package, or Node.js 18 or later.

## 1\. Start the service[¶](#start-the-service "Lien vers cette rubrique")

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

If activation fails with « running scripts is disabled on this system », run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` and activate again. The change only lasts for this window.

When the service is ready, the terminal prints a line that ends with `Uvicorn running on http://127.0.0.1:8000`. Leave this window open, because the service stops when you close it. Open a second terminal window for the rest of this page.

Check that the service is running:

 macOS and Linux

curl http://localhost:8000/health

 Windows PowerShell

Invoke-RestMethod http://localhost:8000/health | ConvertTo-Json \-Compress

You should see `{"status":"ok"}`.

## 2\. Set your environment[¶](#set-your-environment "Lien vers cette rubrique")

Your API key and the server address live in environment variables, so they never end up in your code. Run these in your second terminal window.

La clé de démonstration ci-dessous est publique. Elle est limitée à 10 requêtes par minute.

 macOS and Linux

export LUGHA\_API\_KEY\="lugha\_demo\_key"
export LUGHA\_BASE\_URL\="http://localhost:8000"

 Windows PowerShell

$env:LUGHA\_API\_KEY \= "lugha\_demo\_key"
$env:LUGHA\_BASE\_URL \= "http://localhost:8000"

Note

These settings last only for the window where you ran them. If you open a new window, set them again.

## 3\. Send your first request[¶](#send-your-first-request "Lien vers cette rubrique")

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

## 4\. Read the response[¶](#read-the-response "Lien vers cette rubrique")

Une requête réussie renvoie le statut `200` et un corps JSON comme celui-ci. Votre `id` sera différent.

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

Le modèle est un stub, donc `output` répète votre prompt dans une phrase fixe. Cela permet de reproduire chaque exemple de ces pages. C’est la structure de la réponse qui importe ici.

`id`

Un ID unique pour cette génération. Enregistrez-le dans les logs si vous devez faire référence à cette génération plus tard.

`model`

Le modèle qui a traité la requête.

`language`

Le code de langue que vous avez envoyé. Si vous ne le renseignez pas, la valeur par défaut est `en`.

`output`

Le texte généré.

`finish_reason`

La raison pour laquelle la réponse s’est terminée. `stop` signifie qu’elle s’est terminée naturellement. `length` signifie qu’elle a atteint votre limite `max_tokens` et a été tronquée.

`usage`

Le nombre de tokens utilisés par la requête. `total_tokens` correspond à `prompt_tokens` plus `completion_tokens`. Consultez [Tokens and languages](https://cydo73.github.io/lugha-api-docs/fr/tokens.html) pour savoir comment les tokens sont comptés.

### Lorsque la réponse est tronquée[¶](#when-the-response-is-cut-off "Lien vers cette rubrique")

Définissez `max_tokens` sur 10 et envoyez le même prompt. La sortie s’arrête plus tôt et `finish_reason` devient `length`.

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

Si vous voyez `length` alors que vous attendiez une réponse complète, augmentez `max_tokens`. Chaque modèle possède sa propre limite maximale, indiquée sous `max_output_tokens` dans la [liste des modèles](#choose-a-model-and-language).

### En-têtes de réponse[¶](#response-headers "Lien vers cette rubrique")

Chaque réponse contient des en-têtes qu’il est utile de connaître.

En-tête

Signification

`X-Request-ID`

ID unique de cette requête. Indiquez-le lorsque vous contactez le support.

`X-Data-Region`

La région qui a traité la requête. Disponible uniquement sur `/v1/generate`.

`X-RateLimit-Limit`

Le nombre de requêtes dont vous disposez par minute.

`X-RateLimit-Remaining`

Le nombre de requêtes qu’il vous reste pendant la minute en cours.

`X-RateLimit-Reset`

Nombre de secondes avant la réinitialisation du compteur.

## Choisissez un modèle et une langue[¶](#choose-a-model-and-language "Lien vers cette rubrique")

Répertoriez les modèles pour voir quelles langues chacun d’eux accepte.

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

Les codes de langue sont `en` pour l’anglais, `sw` pour le swahili, `ha` pour le haoussa, `yo` pour le yoruba, `lg` pour le luganda et `am` pour l’amharique. Si vous envoyez une langue que le modèle ne prend pas en charge, vous obtenez une erreur `unsupported_language` qui indique les langues prises en charge. Consultez [Errors](https://cydo73.github.io/lugha-api-docs/fr/errors.html).

## Choisissez une région[¶](#choose-a-region "Lien vers cette rubrique")

Le paramètre `region` indique au service où traiter votre requête. Utilisez `ke` pour le Kenya, `ug` pour l’Ouganda, `ma` pour le Maroc ou `mu` pour l’île Maurice. Si vous ne le renseignez pas, la valeur par défaut est `ke`. L’en-tête de réponse `X-Data-Region` confirme l’endroit où la requête a été exécutée.

## Étapes suivantes[¶](#next-steps "Lien vers cette rubrique")

*   [Authentication](https://cydo73.github.io/lugha-api-docs/fr/authentication.html) explique les clés plus en détail.
    
*   [Errors](https://cydo73.github.io/lugha-api-docs/fr/errors.html) couvre toutes les erreurs et celles qu’il faut réessayer.
    
*   [Production checklist](https://cydo73.github.io/lugha-api-docs/fr/production.html) indique ce qu’il faut vérifier avant de publier.
    

On this page

*   [Démarrage rapide](#)
    *   [1\. Start the service](#start-the-service)
    *   [2\. Set your environment](#set-your-environment)
    *   [3\. Send your first request](#send-your-first-request)
    *   [4\. Read the response](#read-the-response)
        *   [Lorsque la réponse est tronquée](#when-the-response-is-cut-off)
        *   [En-têtes de réponse](#response-headers)
    *   [Choisissez un modèle et une langue](#choose-a-model-and-language)
    *   [Choisissez une région](#choose-a-region)
    *   [Étapes suivantes](#next-steps)