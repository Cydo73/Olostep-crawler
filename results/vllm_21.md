Tool Calling - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/tool_calling/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Ftool_calling%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Ftool_calling%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/tool_calling.md "Edit this page")

# Tool Calling[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#tool-calling "Permanent link")

vLLM currently supports named function calling, as well as the `auto`, `required` (as of `vllm>=0.8.3`), and `none` options for the `tool_choice` field in the chat completion API.

## Quickstart[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#quickstart "Permanent link")

Start the server with tool calling enabled. This example uses Meta's Llama 3.1 8B model, so we need to use the `llama3_json` tool calling chat template from the vLLM examples directory:

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-0-1)vllm serve meta-llama/Llama-3.1-8B-Instruct \     [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-0-2)    --enable-auto-tool-choice \    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-0-3)    --tool-call-parser llama3_json \    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-0-4)    --chat-template examples/tool_chat_template_llama3.1_json.jinja`

Next, make a request that triggers the model to use the available tools:

Code

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-2)import json [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-3)[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-4)client = OpenAI(base_url="http://localhost:8000/v1", api_key="dummy") [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-5)[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-6)def get_weather(location: str, unit: str):     [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-7)    return f"Getting the weather for {location} in {unit}..." [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-8)tool_functions = {"get_weather": get_weather} [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-9)[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-10)tools = [     [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-11)    {        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-12)        "type": "function",        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-13)        "function": {            [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-14)            "name": "get_weather",            [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-15)            "description": "Get the current weather in a given location",            [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-16)            "parameters": {                [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-17)                "type": "object",                [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-18)                "properties": {                    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-19)                    "location": {"type": "string", "description": "City and state, e.g., 'San Francisco, CA'"},                    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-20)                    "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}                [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-21)                },                [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-22)                "required": ["location", "unit"],            [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-23)            },        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-24)        },    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-25)    }, [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-26)] [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-27)[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-28)response = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-29)    model=client.models.list().data[0].id,    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-30)    messages=[{"role": "user", "content": "What's the weather like in San Francisco?"}],    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-31)    tools=tools,    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-32)    tool_choice="auto", [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-33)) [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-34)[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-35)tool_call = response.choices[0].message.tool_calls[0].function [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-36)print(f"Function called: {tool_call.name}") [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-37)print(f"Arguments: {tool_call.arguments}") [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-1-38)print(f"Result: {tool_functions[tool_call.name](**json.loads(tool_call.arguments))}")`

Example output:

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-2-1)Function called: get_weather [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-2-2)Arguments: {"location": "San Francisco, CA", "unit": "fahrenheit"} [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-2-3)Result: Getting the weather for San Francisco, CA in fahrenheit...`

This example demonstrates:

*   Setting up the server with tool calling enabled
*   Defining an actual function to handle tool calls
*   Making a request with `tool_choice="auto"`
*   Handling the structured response and executing the corresponding function

You can also specify a particular function using named function calling by setting `tool_choice={"type": "function", "function": {"name": "get_weather"}}`. Note that this will use the structured outputs backend - so the first time this is used, there will be several seconds of latency (or more) as the FSM is compiled for the first time before it is cached for subsequent requests.

Remember that it's the caller's responsibility to:

1.  Define appropriate tools in the request
2.  Include relevant context in the chat messages
3.  Handle the tool calls in your application logic

For more advanced usage, including parallel tool calls and different model-specific parsers, see the sections below.

## Named Function Calling[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#named-function-calling "Permanent link")

vLLM supports named function calling in the chat completion API by default. This should work with most structured outputs backends supported by vLLM. You are guaranteed a validly-parsable function call - not a high-quality one.

vLLM will use structured outputs to ensure the response matches the tool parameter object defined by the JSON schema in the `tools` parameter. For best results, we recommend ensuring that the expected output format / schema is specified in the prompt to ensure that the model's intended generation is aligned with the schema that it's being forced to generate by the structured outputs backend.

To use a named function, you need to define the functions in the `tools` parameter of the chat completion request, and specify the `name` of one of the tools in the `tool_choice` parameter of the chat completion request.

In the Responses API, `tool_choice={"type": "function", "name": "..."}` can select a function inside a namespace by its full `namespace__function` name or by its local name. Names are matched literally first, so a plain function named `other__add` never stands in for `add`. A local name defined in more than one namespace must be selected by its full name.

## Required Function Calling[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#required-function-calling "Permanent link")

vLLM supports the `tool_choice='required'` option in the chat completion API. Similar to the named function calling, it also uses structured outputs, so this is enabled by default and will work with any supported model. However, support for alternative decoding backends are on the [roadmap](https://docs.vllm.ai/en/latest/usage/v1_guide/#features) for the V1 engine.

When tool\_choice='required' is set, the model is guaranteed to generate one or more tool calls based on the specified tool list in the `tools` parameter. The number of tool calls depends on the user's query. The output format strictly follows the schema defined in the `tools` parameter.

## None Function Calling[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#none-function-calling "Permanent link")

vLLM supports the `tool_choice='none'` option in the chat completion API. When this option is set, the model will not generate any tool calls and will respond with regular text content only, even if tools are defined in the request.

Note

When tools are specified in the request, vLLM includes tool definitions in the prompt by default, regardless of the `tool_choice` setting. To exclude tool definitions when `tool_choice='none'`, use the `--exclude-tools-when-tool-choice-none` option.

## Constrained Decoding Behavior[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#constrained-decoding-behavior "Permanent link")

Structural-tag parsers resolve call obligation, grammar activation, and argument-schema enforcement separately. With structural-tag enforcement enabled:

`tool_choice` value

Call obligation

Structural-tag activation

Named function

Call the selected function

Always

`"required"`

Produce at least one tool call

Always

`"auto"`

Tool calls are optional

When at least one tool sets `strict: true`, or `--tool-strict-level` is `function` or `parameter`

`"none"`

Tool calling is disabled

Disabled

When a structural tag applies, each tool's declared parameter schema is enforced only when that tool sets `strict: true` or the server uses `--tool-strict-level parameter`. Tools with omitted or false `strict` receive broad argument-syntax constraints at levels `auto` and `function`, including for required and named calls.

For parsers using schema-derived JSON constraints, required and named calls continue to enforce the declared parameter schemas.

### Strict Mode[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#strict-mode "Permanent link")

Structural-tag constraints have two layers. The tool-call _envelope_ (markup and function name) is constrained whenever a structural tag applies: always for `tool_choice="required"` and named function calling, and for `tool_choice="auto"` once at least one tool sets `strict: true` or the server raises the floor. The _argument schema_ of an individual tool is pinned only when that tool sets `strict: true` (or under `--tool-strict-level parameter`); a tool that omits `strict` keeps its arguments unconstrained, even when another tool in the same request is strict. The `strict` field is supported across all three API surfaces: Chat Completion, Responses, and Anthropic Messages.

For best compatibility with strict schema enforcement, define tool parameter schemas in the OpenAI strict-schema style:

*   Set `additionalProperties` to `false` for each object in `parameters`.
*   Mark all fields in `properties` as required.
*   Represent optional fields by allowing `null`, for example `{"type": ["string", "null"]}`.

vLLM also provides a global toggle via the `VLLM_ENFORCE_STRICT_TOOL_CALLING` environment variable (defaults to `true`). When set to `false`, vLLM does not attach structural tags for tool calling regardless of the per-tool `strict` field. This environment variable only affects structural-tag based tool calling; it does not change schema-derived structured outputs used by named function calling or `tool_choice="required"`.

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-3-1)VLLM_ENFORCE_STRICT_TOOL_CALLING=false vllm serve ...`

### Server-Side Strictness Floor[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#server-side-strictness-floor "Permanent link")

Most OpenAI-compatible clients and agent frameworks never set `strict` on their tools, so with `tool_choice="auto"` the model generates tool calls without any grammar and malformed markup can leak into the response. The `--tool-strict-level` option lets the server operator raise the floor for every request that carries tools, independently of what the client declares:

Value

Behavior

`auto` (default)

Follow the request's tool choice and per-tool strictness. Required/named choices activate structural tags; `tool_choice="auto"` activates them when at least one tool sets `strict: true`.

`function`

Constrain the tool-call envelope (markup and the function name) for every request with tools, leaving argument contents free unless the client marked the tool `strict: true`.

`parameter`

Additionally pin argument schemas for every tool, as if every tool had `strict: true`.

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-4-1)vllm serve ... --tool-strict-level function`

The floor never relaxes a constraint the request would already receive: tools the client marked `strict: true` keep their schemas at every level. With `tool_choice="auto"`, the grammar does not force a tool call; a plain text response stays valid. `VLLM_ENFORCE_STRICT_TOOL_CALLING=false` disables structural tags entirely and takes precedence over this option.

## Automatic Function Calling[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#automatic-function-calling "Permanent link")

To enable this feature, you should set the following flags:

*   `--enable-auto-tool-choice` -- **mandatory** Auto tool choice. It tells vLLM that you want to enable the model to generate its own tool calls when it deems appropriate.
*   `--tool-call-parser` -- select the tool parser to use (listed below). Additional tool parsers will continue to be added in the future. You can also register your own tool parsers in the `--tool-parser-plugin`.
*   `--tool-parser-plugin` -- **optional** tool parser plugin used to register user defined tool parsers into vllm, the registered tool parser name can be specified in `--tool-call-parser`.
*   `--chat-template` -- **optional** for auto tool choice. It's the path to the chat template which handles `tool`\-role messages and `assistant`\-role messages that contain previously generated tool calls. Hermes, Mistral and Llama models have tool-compatible chat templates in their `tokenizer_config.json` files, but you can specify a custom template. This argument can be set to `tool_use` if your model has a tool use-specific chat template configured in the `tokenizer_config.json`. In this case, it will be used per the `transformers` specification. More on this [here](https://huggingface.co/docs/transformers/en/chat_templating#why-do-some-models-have-multiple-templates) from HuggingFace; and you can find an example of this in a `tokenizer_config.json` [here](https://huggingface.co/NousResearch/Hermes-2-Pro-Llama-3-8B/blob/main/tokenizer_config.json).

If your favorite tool-calling model is not supported, please feel free to contribute a parser & tool use chat template!

### Checkpoint Response Templates (`hf`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#checkpoint-response-templates-hf "Permanent link")

Checkpoints can define a `response_template` in `tokenizer_config.json` to describe their reasoning, content, and tool-call wire format. Select the `hf` parser to parse output from this metadata instead of a model-specific parser. Like `--tokenizer-mode hf`, it relies on the checkpoint's Hugging Face metadata rather than model-specific code:

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-5-1)vllm serve <model> \     [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-5-2)    --enable-auto-tool-choice \    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-5-3)    --tool-call-parser hf \    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-5-4)    --reasoning-parser hf`

Either parser can be selected on its own. Startup fails if the tokenizer has no `response_template`, or if it lacks the `thinking` or `tool_calls` field the selected parser needs. The `hf` parser cannot be combined with other reasoning or tool call parsers.

When streaming, each tool call is emitted whole once its region parses. A call cut off before its closer, for example by a closer that is also a stop token, is parsed from the text generated so far; a call that does not parse is dropped.

Response templates currently provide parsing, not format-specific constrained decoding. The parser therefore rejects requests for strict tools, required or named tool choice, or `parallel_tool_calls=false`. A custom server or request chat template is allowed, but the parser still expects the checkpoint's output format.

Note

With `tool_choice="auto"`, structural-tag constraints require both `VLLM_ENFORCE_STRICT_TOOL_CALLING=true` (the default) and at least one tool with `strict: true`, or a server-side floor set via `--tool-strict-level`. When these conditions are met and the selected parser supports structural tags, vLLM constrains the tool-call envelope and pins the argument schema of each tool that sets `strict: true` (or of every tool under `--tool-strict-level parameter`). Otherwise, vLLM extracts tool calls from raw text, so arguments may occasionally be malformed or violate the function's parameter schema.

### Hermes Models (`hermes`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#hermes-models-hermes "Permanent link")

All Nous Research Hermes-series models newer than Hermes 2 Pro should be supported.

*   `NousResearch/Hermes-2-Pro-*`
*   `NousResearch/Hermes-2-Theta-*`
*   `NousResearch/Hermes-3-*`

_Note that the Hermes 2_ _Theta_ _models are known to have degraded tool call quality and capabilities due to the merge step in their creation_.

Flags: `--tool-call-parser hermes`

### Mistral Models (`mistral`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#mistral-models-mistral "Permanent link")

Supported models:

*   `mistralai/Mistral-7B-Instruct-v0.3` (confirmed)
*   Additional Mistral function-calling models are compatible as well.

Known issues:

1.  Mistral 7B struggles to generate parallel tool calls correctly.
2.  **For Transformers tokenization backend only**: Mistral's `tokenizer_config.json` chat template requires tool call IDs that are exactly 9 digits, which is much shorter than what vLLM generates. Since an exception is thrown when this condition is not met, the following additional chat templates are provided:
    
    *   [examples/tool\_chat\_template\_mistral.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_mistral.jinja) - this is the "official" Mistral chat template, but tweaked so that it works with vLLM's tool call IDs (provided `tool_call_id` fields are truncated to the last 9 digits)
    *   [examples/tool\_chat\_template\_mistral\_parallel.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_mistral_parallel.jinja) - this is a "better" version that adds a tool-use system prompt when tools are provided, that results in much better reliability when working with parallel tool calling.

Recommended flags:

1.  To use the official Mistral AI's format:
    
    `--tool-call-parser mistral`
    
2.  To use the Transformers format when available:
    
    `--tokenizer_mode hf --config_format hf --load_format hf --tool-call-parser mistral --chat-template examples/tool_chat_template_mistral_parallel.jinja`
    

Note

Models officially released by Mistral AI have two possible formats:

1.  The official format that is used by default with `auto` or `mistral` arguments:
    
    `--tokenizer_mode mistral --config_format mistral --load_format mistral` This format uses [mistral-common](https://github.com/mistralai/mistral-common), the Mistral AI's tokenizer backend.
    
2.  The Transformers format, when available, that is used with `hf` arguments:
    
    `--tokenizer_mode hf --config_format hf --load_format hf --chat-template examples/tool_chat_template_mistral_parallel.jinja`
    

### Llama Models (`llama3_json`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#llama-models-llama3_json "Permanent link")

Supported models:

All Llama 3.1, 3.2 and 4 models should be supported.

*   `meta-llama/Llama-3.1-*`
*   `meta-llama/Llama-3.2-*`
*   `meta-llama/Llama-4-*`

The tool calling that is supported is the [JSON-based tool calling](https://llama.meta.com/docs/model-cards-and-prompt-formats/llama3_1/#json-based-tool-calling). For [pythonic tool calling](https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/text_prompt_format.md#zero-shot-function-calling) introduced by the Llama-3.2 models, see the `pythonic` tool parser below. As for Llama 4 models, it is recommended to use the `llama4_pythonic` tool parser.

Other tool calling formats like the built-in python tool calling or custom tool calling are not supported.

Known issues:

1.  Parallel tool calls are not supported for Llama 3, but it is supported in Llama 4 models.
2.  The model can generate parameters in an incorrect format, such as generating an array serialized as string instead of an array.

VLLM provides two JSON-based chat templates for Llama 3.1 and 3.2:

*   [examples/tool\_chat\_template\_llama3.1\_json.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_llama3.1_json.jinja) - this is the "official" chat template for the Llama 3.1 models, but tweaked so that it works better with vLLM.
*   [examples/tool\_chat\_template\_llama3.2\_json.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_llama3.2_json.jinja) - this extends upon the Llama 3.1 chat template by adding support for images.

Recommended flags: `--tool-call-parser llama3_json --chat-template {see_above}`

VLLM also provides a pythonic and JSON-based chat template for Llama 4, but pythonic tool calling is recommended:

*   [examples/tool\_chat\_template\_llama4\_pythonic.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_llama4_pythonic.jinja) - this is based on the [official chat template](https://www.llama.com/docs/model-cards-and-prompt-formats/llama4/) for the Llama 4 models.

For Llama 4 model, use `--tool-call-parser llama4_pythonic --chat-template examples/tool_chat_template_llama4_pythonic.jinja`.

### IBM Granite[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#ibm-granite "Permanent link")

Supported models:

*   `ibm-granite/granite-4.0-h-small` and other Granite 4.0 models
    
    Recommended flags: `--tool-call-parser granite4`
    
*   `ibm-granite/granite-3.0-8b-instruct`
    
    Recommended flags: `--tool-call-parser granite --chat-template examples/tool_chat_template_granite.jinja`
    
    [examples/tool\_chat\_template\_granite.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_granite.jinja): this is a modified chat template from the original on Hugging Face. Parallel function calls are supported.
    
*   `ibm-granite/granite-3.1-8b-instruct`
    
    Recommended flags: `--tool-call-parser granite`
    
    The chat template from Huggingface can be used directly. Parallel function calls are supported.
    
*   `ibm-granite/granite-20b-functioncalling`
    
    Recommended flags: `--tool-call-parser granite-20b-fc --chat-template examples/tool_chat_template_granite_20b_fc.jinja`
    
    [examples/tool\_chat\_template\_granite\_20b\_fc.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_granite_20b_fc.jinja): this is a modified chat template from the original on Hugging Face, which is not vLLM-compatible. It blends function description elements from the Hermes template and follows the same system prompt as "Response Generation" mode from [the paper](https://arxiv.org/abs/2407.00121). Parallel function calls are supported.
    

### InternLM Models (`internlm`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#internlm-models-internlm "Permanent link")

Supported models:

*   `internlm/internlm2_5-7b-chat` (confirmed)
*   Additional internlm2.5 function-calling models are compatible as well

Known issues:

*   Although this implementation also supports InternLM2, the tool call results are not stable when testing with the `internlm/internlm2-chat-7b` model.

Recommended flags: `--tool-call-parser internlm --chat-template examples/tool_chat_template_internlm2_tool.jinja`

### Jamba Models (`jamba`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#jamba-models-jamba "Permanent link")

AI21's Jamba-1.5 models are supported.

*   `ai21labs/AI21-Jamba-1.5-Mini`
*   `ai21labs/AI21-Jamba-1.5-Large`

Flags: `--tool-call-parser jamba`

### xLAM Models (`xlam`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#xlam-models-xlam "Permanent link")

The xLAM tool parser is designed to support models that generate tool calls in various JSON formats. It detects function calls in several different output styles:

1.  Direct JSON arrays: Output strings that are JSON arrays starting with `[` and ending with `]`
2.  Thinking tags: Using `<think>...</think>` tags containing JSON arrays
3.  Code blocks: JSON in code blocks (`json ...`)
4.  Tool calls tags: Using `[TOOL_CALLS]` or `<tool_call>...</tool_call>` tags

Parallel function calls are supported, and the parser can effectively separate text content from tool calls.

Supported models:

*   Salesforce Llama-xLAM models: `Salesforce/Llama-xLAM-2-8B-fc-r`, `Salesforce/Llama-xLAM-2-70B-fc-r`
*   Qwen-xLAM models: `Salesforce/xLAM-1B-fc-r`, `Salesforce/xLAM-3B-fc-r`, `Salesforce/Qwen-xLAM-32B-fc-r`

Flags:

*   For Llama-based xLAM models: `--tool-call-parser xlam --chat-template examples/tool_chat_template_xlam_llama.jinja`
*   For Qwen-based xLAM models: `--tool-call-parser xlam --chat-template examples/tool_chat_template_xlam_qwen.jinja`

### Qwen Models[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#qwen-models "Permanent link")

For Qwen2.5, the chat template in tokenizer\_config.json has already included support for the Hermes-style tool use. Therefore, you can use the `hermes` parser to enable tool calls for Qwen models. For more detailed information, please refer to the official [Qwen documentation](https://qwen.readthedocs.io/en/latest/framework/function_call.html#vllm)

*   `Qwen/Qwen2.5-*`
*   `Qwen/QwQ-32B`

Flags: `--tool-call-parser hermes`

### DeepSeek-V3 Models (`deepseek_v3`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#deepseek-v3-models-deepseek_v3 "Permanent link")

Supported models:

*   `deepseek-ai/DeepSeek-V3-0324` (use with [examples/tool\_chat\_template\_deepseekv3.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_deepseekv3.jinja))
*   `deepseek-ai/DeepSeek-R1-0528` (use with [examples/tool\_chat\_template\_deepseekr1.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_deepseekr1.jinja))

Flags: `--tool-call-parser deepseek_v3 --chat-template {see_above}`

### DeepSeek-V3.1 Models (`deepseek_v31`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#deepseek-v31-models-deepseek_v31 "Permanent link")

Supported models:

*   `deepseek-ai/DeepSeek-V3.1` (use with [examples/tool\_chat\_template\_deepseekv31.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_deepseekv31.jinja))

Flags: `--tool-call-parser deepseek_v31 --chat-template {see_above}`

### OpenAI OSS Models (`openai`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#openai-oss-models-openai "Permanent link")

Supported models:

*   `openai/gpt-oss-20b`
*   `openai/gpt-oss-120b`

Flags: `--tool-call-parser openai`

### Kimi-K2 Models (`kimi_k2`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#kimi-k2-models-kimi_k2 "Permanent link")

Supported models:

*   `moonshotai/Kimi-K2-Instruct`

Flags: `--tool-call-parser kimi_k2`

### Hunyuan Models (`hunyuan_a13b`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#hunyuan-models-hunyuan_a13b "Permanent link")

Supported models:

*   `tencent/Hunyuan-A13B-Instruct` (The chat template is already included in the Hugging Face model files.)

Flags:

*   For non-reasoning: `--tool-call-parser hunyuan_a13b`
*   For reasoning: `--tool-call-parser hunyuan_a13b --reasoning-parser hunyuan_a13b`

### Cohere Command (`cohere_command3` / `cohere_command4`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#cohere-command-cohere_command3-cohere_command4 "Permanent link")

Supported models:

*   [`CohereLabs/command-a-reasoning-08-2025`](https://huggingface.co/CohereLabs/command-a-reasoning-08-2025) (`cohere_command3`)
*   [`CohereLabs/command-a-plus-05-2026`](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) and [`CohereLabs/North-Mini-Code-1.0`](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) (`cohere_command4`)

Flags: `--tool-call-parser cohere_command4 --reasoning-parser cohere_command4`.

Note: the Cohere parser requires the `cohere_melody` package, which is not installed by default. Before using this parser please install the [cohere\_melody](https://pypi.org/project/cohere-melody/) package.

### LongCat-Flash-Chat Models (`longcat`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#longcat-flash-chat-models-longcat "Permanent link")

Supported models:

*   `meituan-longcat/LongCat-Flash-Chat`
*   `meituan-longcat/LongCat-Flash-Chat-FP8`

Flags: `--tool-call-parser longcat`

### GLM-4.5 Models (`glm45`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#glm-45-models-glm45 "Permanent link")

Supported models:

*   `zai-org/GLM-4.5`
*   `zai-org/GLM-4.5-Air`
*   `zai-org/GLM-4.6`

Flags: `--tool-call-parser glm45`

### GLM-4.7 Models (`glm47`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#glm-47-models-glm47 "Permanent link")

Supported models:

*   `zai-org/GLM-4.7`
*   `zai-org/GLM-4.7-Flash`

Flags: `--tool-call-parser glm47`

### FunctionGemma Models (`functiongemma`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#functiongemma-models-functiongemma "Permanent link")

Google's FunctionGemma is a lightweight (270M parameter) model specifically designed for function calling. It's built on Gemma 3 and optimized for edge deployment on devices like laptops and phones.

Supported models:

*   `google/functiongemma-270m-it`

FunctionGemma uses a unique output format with `<start_function_call>` and `<end_function_call>` tags:

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-6-1)<start_function_call>call:get_weather{location:<escape>London<escape>}<end_function_call>`

The model is designed to be fine-tuned for specific function-calling tasks for best results.

Flags: `--tool-call-parser functiongemma --chat-template examples/tool_chat_template_functiongemma.jinja`

Note

FunctionGemma is intended to be fine-tuned for your specific function-calling task. The base model provides general function calling capabilities, but best results are achieved with task-specific fine-tuning. See Google's [FunctionGemma documentation](https://ai.google.dev/gemma/docs/functiongemma) for fine-tuning guides.

### Qwen3-Coder Models (`qwen3_xml`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#qwen3-coder-models-qwen3_xml "Permanent link")

Supported models:

*   `Qwen/Qwen3-Coder-480B-A35B-Instruct`
*   `Qwen/Qwen3-Coder-30B-A3B-Instruct`

Flags: `--tool-call-parser qwen3_xml`

### MiMo-V2.6 Models (`mimo`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#mimo-v26-models-mimo "Permanent link")

Supported models:

*   `XiaomiMiMo/MiMo-V2.6-Pro-RL`
*   `XiaomiMiMo/MiMo-V2.6-Flash-RL`

Use the checkpoint's chat template with `--tool-call-parser mimo --reasoning-parser mimo --enable-auto-tool-choice`. For schema-constrained tool arguments, set `strict: true` inside each tool's `function`, or use `--tool-strict-level parameter`. The parser supports `auto`, `required`, named tools, and `parallel_tool_calls=False`, preserving leading/trailing whitespace in string arguments.

### Step-3.5 and Step-3.7 Models (`step3p5`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#step-35-and-step-37-models-step3p5 "Permanent link")

Supported models:

*   `stepfun-ai/Step-3.5-Flash`
*   `stepfun-ai/Step-3.5-Flash-FP8`
*   `stepfun-ai/Step-3.7-Flash`

Flags: `--tool-call-parser step3p5 --reasoning-parser step3p5 --enable-auto-tool-choice`

The parser supports `auto`, `required`, and named tools.

### Olmo 3 Models (`olmo3`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#olmo-3-models-olmo3 "Permanent link")

Olmo 3 models output tool calls in a format that is very similar to the one expected by the `pythonic` parser (see below), with a few differences. Each tool call is a pythonic string, but the parallel tool calls are newline-delimited, and the calls are wrapped within XML tags as `<function_calls>..</function_calls>`. In addition, the parser also allows JSON boolean and null literals (`true`, `false`, and `null`) in addition to the pythonic ones (`True`, `False`, and `None`).

Supported models:

*   `allenai/Olmo-3-7B-Instruct`
*   `allenai/Olmo-3-32B-Think`

Flags: `--tool-call-parser olmo3`

### Gigachat 3 Models (`gigachat3`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#gigachat-3-models-gigachat3 "Permanent link")

Use chat template from the Hugging Face model files.

Supported models:

*   `ai-sage/GigaChat3-702B-A36B-preview`
*   `ai-sage/GigaChat3-702B-A36B-preview-bf16`
*   `ai-sage/GigaChat3-10B-A1.8B`
*   `ai-sage/GigaChat3-10B-A1.8B-bf16`

Flags: `--tool-call-parser gigachat3`

### Apertus Models (`apertus`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#apertus-models-apertus "Permanent link")

Use the chat template from the examples folder; it fixes several OpenAI compatibility issues: `--chat-template /vllm-workspace/examples/tool_chat_template_apertus.jinja`

Supported models:

*   `swiss-ai/Apertus-8B-Instruct-2509`
*   `swiss-ai/Apertus-70B-Instruct-2509`

Flags: `--tool-call-parser apertus`

### Models with Pythonic Tool Calls (`pythonic`)[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#models-with-pythonic-tool-calls-pythonic "Permanent link")

A growing number of models output a python list to represent tool calls instead of using JSON. This has the advantage of inherently supporting parallel tool calls and removing ambiguity around the JSON schema required for tool calls. The `pythonic` tool parser can support such models.

As a concrete example, these models may look up the weather in San Francisco and Seattle by generating:

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-7-1)[get_weather(city='San Francisco', metric='celsius'), get_weather(city='Seattle', metric='celsius')]`

Limitations:

*   The model must not generate both text and tool calls in the same generation. This may not be hard to change for a specific model, but the community currently lacks consensus on which tokens to emit when starting and ending tool calls. (In particular, the Llama 3.2 models emit no such tokens.)
*   Llama's smaller models struggle to use tools effectively.

Example supported models:

*   `meta-llama/Llama-3.2-1B-Instruct` ⚠️ (use with [examples/tool\_chat\_template\_llama3.2\_pythonic.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_llama3.2_pythonic.jinja))
*   `meta-llama/Llama-3.2-3B-Instruct` ⚠️ (use with [examples/tool\_chat\_template\_llama3.2\_pythonic.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_llama3.2_pythonic.jinja))
*   `Team-ACE/ToolACE-8B` (use with [examples/tool\_chat\_template\_toolace.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_toolace.jinja))
*   `fixie-ai/ultravox-v0_4-ToolACE-8B` (use with [examples/tool\_chat\_template\_toolace.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_toolace.jinja))
*   `meta-llama/Llama-4-Scout-17B-16E-Instruct` ⚠️ (use with [examples/tool\_chat\_template\_llama4\_pythonic.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_llama4_pythonic.jinja))
*   `meta-llama/Llama-4-Maverick-17B-128E-Instruct` ⚠️ (use with [examples/tool\_chat\_template\_llama4\_pythonic.jinja](https://github.com/vllm-project/vllm/blob/main/examples/tool_chat_template_llama4_pythonic.jinja))

Flags: `--tool-call-parser pythonic --chat-template {see_above}`

Warning

Llama's smaller models frequently fail to emit tool calls in the correct format. Results may vary depending on the model.

## Benchmarking Tool-Calling Performance[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#benchmarking-tool-calling-performance "Permanent link")

To measure serving latency and throughput on realistic tool-calling traffic, use the BFCL (Berkeley Function Calling Leaderboard) dataset with `vllm bench serve`. See the [BFCL benchmark example](https://docs.vllm.ai/en/latest/benchmarking/cli/#bfcl-tool-calling-benchmark) for the full server + client commands.

## How to Write a Tool Parser Plugin[¶](https://docs.vllm.ai/en/latest/features/tool_calling/#how-to-write-a-tool-parser-plugin "Permanent link")

A tool parser plugin is a Python file containing one or more ToolParser implementations. You can write a ToolParser similar to the `Hermes2ProToolParser` in [vllm/tool\_parsers/hermes\_tool\_parser.py](https://github.com/vllm-project/vllm/blob/main/vllm/tool_parsers/hermes_tool_parser.py).

Here is a summary of a plugin file:

Code

`[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-1)# import the required packages [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-2)[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-3)# define a tool parser and register it to vllm [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-4)# the name list in register_module can be used [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-5)# in --tool-call-parser. you can define as many [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-6)# tool parsers as you want here. [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-7)class ExampleToolParser(ToolParser):     [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-8)    def __init__(self, tokenizer: TokenizerLike):        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-9)        super().__init__(tokenizer) [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-10)    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-11)    # adjust request. e.g.: set skip special tokens    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-12)    # to False for tool call output.    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-13)    def adjust_request(self, request: ChatCompletionRequest | ResponsesRequest) -> ChatCompletionRequest | ResponsesRequest:        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-14)        return request [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-15)    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-16)    # implement the tool call parse for stream call    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-17)    def extract_tool_calls_streaming(        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-18)        self,        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-19)        previous_text: str,        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-20)        current_text: str,        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-21)        delta_text: str,        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-22)        previous_token_ids: Sequence[int],        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-23)        current_token_ids: Sequence[int],        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-24)        delta_token_ids: Sequence[int],        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-25)        request: ChatCompletionRequest,    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-26)    ) -> DeltaMessage | None:        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-27)        return delta [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-28)    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-29)    # implement the tool parse for non-stream call    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-30)    def extract_tool_calls(        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-31)        self,        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-32)        model_output: str,        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-33)        request: ChatCompletionRequest,    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-34)    ) -> ExtractedToolCallInformation:        [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-35)        return ExtractedToolCallInformation(tools_called=False,                                            [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-36)                                            tool_calls=[],                                            [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-37)                                            content=text) [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-38)# register the tool parser to ToolParserManager [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-39)ToolParserManager.register_lazy_module(     [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-40)    name="example",    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-41)    module_path="vllm.tool_parsers.example",    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-42)    class_name="ExampleToolParser", [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-8-43))`

Then you can use this plugin in the command line like this.

    `[](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-9-1)    --enable-auto-tool-choice \    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-9-2)    --tool-parser-plugin <absolute path of the plugin file>    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-9-3)    --tool-call-parser example \    [](https://docs.vllm.ai/en/latest/features/tool_calling/#__codelineno-9-4)    --chat-template <your chat template> \`

October 8, 2026

Back to top