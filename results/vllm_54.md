Reasoning Outputs - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/reasoning_outputs/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Freasoning_outputs%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Freasoning_outputs%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/reasoning_outputs.md "Edit this page")

# Reasoning Outputs[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#reasoning-outputs "Permanent link")

vLLM offers support for reasoning models like [DeepSeek R1](https://huggingface.co/deepseek-ai/DeepSeek-R1), which are designed to generate outputs containing both reasoning steps and final conclusions.

Reasoning models return an additional `reasoning` field in their outputs, which contains the reasoning steps that led to the final conclusion. This field is not present in the outputs of other models.

Warning

`reasoning` used to be called `reasoning_content`. To migrate, directly replace `reasoning_content` with `reasoning`. It is important that you also update your client code. Otherwise, your client code could silently read an empty `reasoning_content`, even when `reasoning` is populated.

## Supported Models[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#supported-models "Permanent link")

vLLM currently supports the following reasoning models:

Model Series

Parser Name

Structured Output Support

Tool Calling

[Cohere Command A Reasoning](https://huggingface.co/CohereLabs/command-a-reasoning-08-2025)

`cohere_command3`

`json`, `regex`

✅

[Cohere Command A Plus](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16)

`cohere_command4`

`json`, `regex`

✅

[DeepSeek R1 series](https://huggingface.co/collections/deepseek-ai/deepseek-r1-678e1e131c0169c0bc89728d)

`deepseek_r1`

`json`, `regex`

❌

[Gemma 4 series](https://huggingface.co/google/gemma-4-26B-A4B-it)

`gemma4`

`json`, `regex`

✅

[DeepSeek-V3.1](https://huggingface.co/collections/deepseek-ai/deepseek-v31-68a491bed32bd77e7fca048f)

`deepseek_v3`

`json`, `regex`

❌

[ERNIE-4.5-VL series](https://huggingface.co/baidu/ERNIE-4.5-VL-28B-A3B-PT)

`ernie45`

`json`, `regex`

❌

[ERNIE-4.5-21B-A3B-Thinking](https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-Thinking)

`ernie45`

`json`, `regex`

✅

[GLM-4.5 series](https://huggingface.co/collections/zai-org/glm-45-687c621d34bda8c9e4bf503b)

`glm45`

`json`, `regex`

✅

[Holo2 series](https://huggingface.co/collections/Hcompany/holo2)

`holo2`

`json`, `regex`

✅

[Hunyuan A13B series](https://huggingface.co/collections/tencent/hunyuan-a13b-685ec38e5b46321e3ea7c4be)

`hunyuan_a13b`

`json`, `regex`

✅

[IBM Granite 3.2 language models](https://huggingface.co/collections/ibm-granite/granite-32-language-models-67b3bc8c13508f6d064cff9a)

`granite`

❌

❌

[IBM Granite 4.2 language models](https://huggingface.co/ibm-granite/granite-4.2-30b)

`granite_thinking_parser`

`json`, `regex`

✅

[MiniMax-M2](https://huggingface.co/MiniMaxAI/MiniMax-M2)

`minimax_m2_append_think`

`json`, `regex`

✅

[Qwen3 series](https://huggingface.co/collections/Qwen/qwen3-67dd247413f0e2e4f653967f)

`qwen3`

`json`, `regex`

✅

[QwQ-32B](https://huggingface.co/Qwen/QwQ-32B)

`deepseek_r1`

`json`, `regex`

✅

[Step-3.5 / Step-3.7 Flash](https://huggingface.co/stepfun-ai/Step-3.5-Flash)

`step3p5`

`json`, `regex`

✅

Note

IBM Granite 3.2 and DeepSeek-V3.1 reasoning is disabled by default; to enable it, you must also pass `thinking=True` in your `chat_template_kwargs`. IBM Granite 4.2 reasoning is enabled by default. To disable it, you must pass `enable_thinking=False` in your `chat_template_kwargs`. The reasoning feature for the Qwen3 series is enabled by default. To disable it, you must pass `enable_thinking=False` in your `chat_template_kwargs`. Gemma 4 reasoning is disabled by default; to enable it, pass `enable_thinking=True` in your `chat_template_kwargs` or set `reasoning_effort` (which enables it automatically). DeepSeek-V3.1 tool calling is supported in non-thinking mode. Holo2 reasoning is enabled by default. To disable it, you must also pass `thinking=False` in your `chat_template_kwargs`.

## Quickstart[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#quickstart "Permanent link")

To use reasoning models, you need to specify the `--reasoning-parser` flags when making a request to the chat completion endpoint. The `--reasoning-parser` flag specifies the reasoning parser to use for extracting reasoning content from the model output.

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-0-1)vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B \     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-0-2)    --reasoning-parser deepseek_r1`

Next, make a request to the model that should return the reasoning content in the response.

Code

``[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-2)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-3)# Modify OpenAI's API key and API base to use vLLM's API server. [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-4)openai_api_key = "EMPTY" [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-5)openai_api_base = "http://localhost:8000/v1" [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-6)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-7)client = OpenAI(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-8)    api_key=openai_api_key,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-9)    base_url=openai_api_base, [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-10)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-11)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-12)models = client.models.list() [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-13)model = models.data[0].id [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-14)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-15)# Round 1 [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-16)messages = [{"role": "user", "content": "9.11 and 9.8, which is greater?"}] [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-17)# For granite, add: `extra_body={"chat_template_kwargs": {"thinking": True}}` [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-18)# For Qwen3 series, if you want to disable thinking in reasoning mode, add: [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-19)# extra_body={"chat_template_kwargs": {"enable_thinking": False}} [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-20)response = client.chat.completions.create(model=model, messages=messages) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-21)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-22)reasoning = response.choices[0].message.reasoning [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-23)content = response.choices[0].message.content [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-24)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-25)print("reasoning:", reasoning) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-1-26)print("content:", content)``

The `reasoning` field contains the reasoning steps that led to the final conclusion, while the `content` field contains the final conclusion.

## Streaming chat completions[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#streaming-chat-completions "Permanent link")

Streaming chat completions are also supported for reasoning models. The `reasoning` field is available in the `delta` field in [chat completion response chunks](https://platform.openai.com/docs/api-reference/chat/streaming).

Json

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-1){     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-2)    "id": "chatcmpl-123",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-3)    "object": "chat.completion.chunk",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-4)    "created": 1694268190,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-5)    "model": "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-6)    "system_fingerprint": "fp_44709d6fcb",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-7)    "choices": [        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-8)        {            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-9)            "index": 0,            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-10)            "delta": {                [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-11)                "role": "assistant",                [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-12)                "reasoning": "is",            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-13)            },            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-14)            "logprobs": null,            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-15)            "finish_reason": null        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-16)        }    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-17)    ] [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-2-18)}`

OpenAI Python client library does not officially support `reasoning` attribute for streaming output. But the client supports extra attributes in the response. You can use `getattr` to check if the `reasoning` attribute is present in the response. For example:

Code

``[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-2)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-3)# Modify OpenAI's API key and API base to use vLLM's API server. [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-4)openai_api_key = "EMPTY" [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-5)openai_api_base = "http://localhost:8000/v1" [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-6)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-7)client = OpenAI(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-8)    api_key=openai_api_key,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-9)    base_url=openai_api_base, [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-10)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-11)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-12)models = client.models.list() [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-13)model = models.data[0].id [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-14)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-15)messages = [{"role": "user", "content": "9.11 and 9.8, which is greater?"}] [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-16)# For granite, add: `extra_body={"chat_template_kwargs": {"thinking": True}}` [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-17)# For Qwen3 series, if you want to disable thinking in reasoning mode, add: [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-18)# extra_body={"chat_template_kwargs": {"enable_thinking": False}} [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-19)stream = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-20)    model=model,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-21)    messages=messages,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-22)    stream=True, [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-23)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-24)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-25)print("client: Start streaming chat completions...") [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-26)printed_reasoning = False [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-27)printed_content = False [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-28)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-29)for chunk in stream:     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-30)    # Safely extract reasoning and content from delta,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-31)    # defaulting to None if attributes don't exist or are empty strings    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-32)    reasoning = (        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-33)        getattr(chunk.choices[0].delta, "reasoning", None) or None    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-34)    )    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-35)    content = getattr(chunk.choices[0].delta, "content", None) or None [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-36)    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-37)    if reasoning is not None:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-38)        if not printed_reasoning:            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-39)            printed_reasoning = True            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-40)            print("reasoning:", end="", flush=True)        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-41)        print(reasoning, end="", flush=True)    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-42)    elif content is not None:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-43)        if not printed_content:            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-44)            printed_content = True            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-45)            print("\ncontent:", end="", flush=True)        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-46)        # Extract and print the content        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-3-47)        print(content, end="", flush=True)``

Remember to check whether the `reasoning` exists in the response before accessing it. You could check out the [example](https://github.com/vllm-project/vllm/blob/main/examples/reasoning/openai_chat_completion_with_reasoning_streaming.py).

## Tool Calling[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#tool-calling "Permanent link")

The reasoning content is also available when both tool calling and the reasoning parser are enabled. Additionally, tool calling only parses functions from the `content` field, not from the `reasoning`.

Code

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-2)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-3)client = OpenAI(base_url="http://localhost:8000/v1", api_key="dummy") [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-4)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-5)tools = [     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-6)    {        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-7)        "type": "function",        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-8)        "function": {            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-9)            "name": "get_weather",            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-10)            "description": "Get the current weather in a given location",            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-11)            "parameters": {                [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-12)                "type": "object",                [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-13)                "properties": {                    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-14)                    "location": {"type": "string", "description": "City and state, e.g., 'San Francisco, CA'"},                    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-15)                    "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},                [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-16)                },                [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-17)                "required": ["location", "unit"],            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-18)            }        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-19)        },    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-20)    } [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-21)] [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-22)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-23)response = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-24)    model=client.models.list().data[0].id,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-25)    messages=[{"role": "user", "content": "What's the weather like in San Francisco?"}],    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-26)    tools=tools,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-27)    tool_choice="auto", [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-28)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-29)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-30)print(response) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-31)tool_call = response.choices[0].message.tool_calls[0].function [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-32)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-33)print(f"reasoning: {response.choices[0].message.reasoning}") [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-34)print(f"Function called: {tool_call.name}") [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-4-35)print(f"Arguments: {tool_call.arguments}")`

For more examples, please refer to [examples/reasoning/openai\_chat\_completion\_tool\_calls\_with\_reasoning.py](https://github.com/vllm-project/vllm/blob/main/examples/reasoning/openai_chat_completion_tool_calls_with_reasoning.py).

## Server-Level Default Chat Template Kwargs[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#server-level-default-chat-template-kwargs "Permanent link")

You can set default `chat_template_kwargs` at the server level using the `--default-chat-template-kwargs` CLI argument. This is useful for configuring reasoning behavior across all requests without requiring clients to specify it in each request.

### Disabling Thinking Mode by Default[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#disabling-thinking-mode-by-default "Permanent link")

For models like Qwen3 where thinking is enabled by default, you can disable it server-wide:

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-5-1)vllm serve Qwen/Qwen3-8B \     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-5-2)    --reasoning-parser qwen3 \    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-5-3)    --default-chat-template-kwargs '{"enable_thinking": false}'`

### Enabling Thinking Mode by Default[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#enabling-thinking-mode-by-default "Permanent link")

For models like IBM Granite 3.2 or DeepSeek-V3.1 where thinking is disabled by default, you can enable it server-wide:

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-6-1)vllm serve ibm-granite/granite-3.2-2b-instruct \     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-6-2)    --reasoning-parser granite \    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-6-3)    --default-chat-template-kwargs '{"thinking": true}'`

### Request-Level Override[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#request-level-override "Permanent link")

Request-level `chat_template_kwargs` always take priority over server defaults. For example, if the server is started with `enable_thinking=false`, a client can still enable it for a specific request:

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-7-1)response = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-7-2)    model=model,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-7-3)    messages=messages,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-7-4)    extra_body={"chat_template_kwargs": {"enable_thinking": True}}  # Overrides server default [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-7-5))`

## Thinking Budget Control[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#thinking-budget-control "Permanent link")

Some models, such as [Qwen3](https://qwen.readthedocs.io/en/latest/getting_started/quickstart.html#thinking-budget), [DeepSeek](https://www.alibabacloud.com/help/en/model-studio/deep-thinking), and [Nemotron3](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16), support a thinking budget that limits the maximum number of tokens used for reasoning.

Token counting starts from `reasoning_start_str`. Once the reasoning token count reaches the configured `thinking_token_budget`, vLLM forces the model to produce `reasoning_end_str`, effectively terminating the reasoning block.

To use this feature:

*   `--reasoning-parser` enables reasoning extraction.
*   `--reasoning-config` defines the reasoning boundary tokens (e.g., `reasoning_start_str`, `reasoning_end_str`). If not set, vLLM will attempt to automatically initialize these tokens from the reasoning parser.
*   `thinking_token_budget` (a sampling parameter) sets the per-request reasoning token limit.

If `thinking_token_budget` is not specified, no explicit reasoning limit is applied beyond normal generation constraints such as `max_tokens`.

`--reasoning-config` accepts a JSON object corresponding to  
[ReasoningConfig](https://docs.vllm.ai/en/latest/api/vllm/config/#vllm.config.ReasoningConfig "            ReasoningConfig") with the following fields:

Field

Type

Description

`reasoning_start_str`

`str \| null`

String that marks the start of reasoning content

`reasoning_end_str`

`str \| null`

String that marks the end of reasoning content

Note

`reasoning_end_str` can include a transition phrase before the reasoning end token. For example, setting `reasoning_end_str` to `"I have to give the solution based on the reasoning directly now.</think>"` instructs the model to emit that phrase when the budget is exhausted, making the reasoning termination more natural.

### Online Serving[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#online-serving "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-8-1)vllm serve Qwen/Qwen3-0.6B \     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-8-2)    --reasoning-parser qwen3 \    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-8-3)    --reasoning-config '{"reasoning_start_str": "<think>", "reasoning_end_str": "I have to give the solution based on the reasoning directly now.</think>"}'`

Then make a request with `thinking_token_budget` to limit the reasoning tokens:

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-1)curl http://localhost:8000/v1/chat/completions \   [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-2)  -H "Content-Type: application/json" \  [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-3)  -d '{    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-4)    "model": "Qwen/Qwen3-0.6B",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-5)    "messages": [      [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-6)      { "role": "user", "content": "9.11 and 9.8, which is greater?" }    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-7)    ],    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-8)    "thinking_token_budget": 10  [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-9-9)  }'`

### Offline Inference[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#offline-inference "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-1)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-2)from vllm.config import ReasoningConfig [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-3)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-4)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-5)    model="Qwen/Qwen3-0.6B",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-6)    reasoning_config=ReasoningConfig(        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-7)        reasoning_start_str="<think>",        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-8)        reasoning_end_str="I have to give the solution based on the thinking directly now.</think>",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-9)    ), [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-10)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-11)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-12)sampling_params = SamplingParams(thinking_token_budget=10) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-13)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-14)messages = [     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-15)    {"role": "user", "content": "9.11 and 9.8, which is greater?"}, [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-16)] [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-17)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-18)outputs = llm.chat(messages, sampling_params=sampling_params) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-19)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-20)for output in outputs:     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-10-21)    print("text:", output.outputs[0].text)`

## Automatic `enable_thinking` Activation[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#automatic-enable_thinking-activation "Permanent link")

Some models (such as Gemma 4, DeepSeek-V4-Pro and IBM Granite 3.2) require `enable_thinking: true` in their chat template kwargs to activate thinking mode — without it, reasoning tokens are never generated regardless of other settings.

When you set `reasoning_effort` in a Chat Completions request (or `reasoning.effort` in a Responses API request), vLLM automatically injects `enable_thinking` into the chat template kwargs:

*   `reasoning_effort` = `"low"`, `"medium"`, or `"high"` → `enable_thinking = true`
*   `reasoning_effort` = `"none"` → `enable_thinking = false`
*   `reasoning_effort` not set → `enable_thinking` is not injected (preserves existing behavior)

This means you no longer need to manually pass `chat_template_kwargs: {"enable_thinking": true}` when using `reasoning_effort` — it is handled automatically.

Note

If you explicitly set `enable_thinking` in `chat_template_kwargs`, your value takes priority over the automatic injection. This allows you to override the behavior if needed.

For models whose templates don't declare `enable_thinking` (e.g., DeepSeek R1), the injected kwarg is harmlessly filtered out by `resolve_chat_template_kwargs`.

### Example[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#example "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-2)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-3)client = OpenAI(base_url="http://localhost:8000/v1", api_key="dummy") [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-4)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-5)# reasoning_effort automatically enables thinking for models that need it [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-6)response = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-7)    model="google/gemma-4-26B-A4B-it",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-8)    messages=[{"role": "user", "content": "What is 15 * 37?"}],    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-9)    reasoning_effort="high",  # Automatically sets enable_thinking=true [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-10)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-11)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-12)print(response.choices[0].message.reasoning) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-11-13)print(response.choices[0].message.content)`

## Suppressing Reasoning Output[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#suppressing-reasoning-output "Permanent link")

You can suppress reasoning content from API responses using the `include_reasoning` parameter. When set to `false`, reasoning tokens are still generated (so model quality is unaffected) but excluded from the response. This reduces network traffic without changing inference behavior.

The parameter is supported in both the Chat Completions API and the Responses API, for streaming and non-streaming requests.

When `include_reasoning=false`, vLLM also suppresses per-token metadata (logprobs and token IDs) to prevent leaking reasoning content through decoded token text in logprob entries or raw token IDs.

### Chat Completions API[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#chat-completions-api "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-2)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-3)client = OpenAI(base_url="http://localhost:8000/v1", api_key="EMPTY") [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-4)model = client.models.list().data[0].id [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-5)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-6)# Reasoning is included by default (include_reasoning=True) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-7)response = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-8)    model=model,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-9)    messages=[{"role": "user", "content": "What is 15 * 37?"}],    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-10)    extra_body={"include_reasoning": False}, [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-11)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-12)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-13)msg = response.choices[0].message [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-14)assert msg.content  # Content is still present [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-12-15)assert not getattr(msg, "reasoning", None)  # Reasoning is suppressed`

Streaming works the same way, reasoning deltas are omitted from chunks:

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-1)stream = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-2)    model=model,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-3)    messages=[{"role": "user", "content": "What is 15 * 37?"}],    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-4)    stream=True,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-5)    extra_body={"include_reasoning": False}, [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-6)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-7)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-8)for chunk in stream:     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-9)    delta = chunk.choices[0].delta    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-10)    # delta.reasoning will always be None    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-11)    if delta.content:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-13-12)        print(delta.content, end="", flush=True)`

### Responses API[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#responses-api "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-2)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-3)client = OpenAI(base_url="http://localhost:8000/v1", api_key="EMPTY") [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-4)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-5)response = client.responses.create(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-6)    model=client.models.list().data[0].id,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-7)    input="What is 15 * 37?",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-8)    include_reasoning=False, [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-9)) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-10)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-11)# No "reasoning" items in output [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-12)types = [item.type for item in response.output] [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-14-13)assert "reasoning" not in types`

## Limitations[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#limitations "Permanent link")

*   The reasoning content is only available for online serving's chat completion endpoint (`/v1/chat/completions`), Anthropic Messages API (`/v1/messages`) and the Responses API (`/v1/responses`).

## How to support a new reasoning model[¶](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#how-to-support-a-new-reasoning-model "Permanent link")

You can add a new [`ReasoningParser`](https://docs.vllm.ai/en/latest/api/vllm/reasoning/abs_reasoning_parsers/#vllm.reasoning.abs_reasoning_parsers.ReasoningParser "            ReasoningParser") similar to [vllm/reasoning/deepseek\_r1\_reasoning\_parser.py](https://github.com/vllm-project/vllm/blob/main/vllm/reasoning/deepseek_r1_reasoning_parser.py).

Code

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-1)# import the required packages [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-2)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-3)from vllm.reasoning import ReasoningParser, ReasoningParserManager [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-4)from vllm.entrypoints.openai.chat_completion.protocol import ChatCompletionRequest [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-5)from vllm.entrypoints.openai.engine.protocol import DeltaMessage [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-6)[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-7)# define a reasoning parser and register it to vllm [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-8)# the name list in register_module can be used [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-9)# in --reasoning-parser. [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-10)class ExampleParser(ReasoningParser):     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-11)    def __init__(self, tokenizer: TokenizerLike):        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-12)        super().__init__(tokenizer) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-13)    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-14)    def extract_reasoning_streaming(        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-15)        self,        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-16)        previous_text: str,        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-17)        current_text: str,        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-18)        delta_text: str,        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-19)        previous_token_ids: Sequence[int],        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-20)        current_token_ids: Sequence[int],        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-21)        delta_token_ids: Sequence[int],    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-22)    ) -> DeltaMessage | None:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-23)        """        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-24)        Instance method that should be implemented for extracting reasoning        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-25)        from an incomplete response; for use when handling reasoning calls and        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-26)        streaming. Has to be an instance method because  it requires state -        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-27)        the current tokens/diffs, but also the information about what has        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-28)        previously been parsed and extracted (see constructor)        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-29)        """ [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-30)    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-31)    def extract_reasoning(        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-32)        self,        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-33)        model_output: str,        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-34)        request: ChatCompletionRequest | ResponsesRequest,    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-35)    ) -> tuple[str | None, str | None]:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-36)        """        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-37)        Extract reasoning content from a complete model-generated string. [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-38)        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-39)        Used for non-streaming responses where we have the entire model response        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-40)        available before sending to the client. [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-41)        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-42)        Parameters:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-43)        model_output: str            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-44)            The model-generated string to extract reasoning content from. [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-45)        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-46)        request: ChatCompletionRequest            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-47)            The request object that was used to generate the model_output. [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-48)        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-49)        Returns:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-50)        tuple[Optional[str], Optional[str]]            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-51)            A tuple containing the reasoning content and the content.        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-52)        """ [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-53)# Register the reasoning parser [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-54)ReasoningParserManager.register_lazy_module(     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-55)    name="example",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-56)    module_path="vllm.reasoning.example_reasoning_parser",    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-57)    class_name="ExampleParser", [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-15-58))`

Additionally, to enable structured output, you'll need to create a new `Reasoner` similar to the one in [vllm/reasoning/deepseek\_r1\_reasoning\_parser.py](https://github.com/vllm-project/vllm/blob/main/vllm/reasoning/deepseek_r1_reasoning_parser.py).

Code

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-1)@dataclass [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-2)class DeepSeekReasoner(Reasoner):     [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-3)    """    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-4)    Reasoner for DeepSeek R series models.    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-5)    """    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-6)    start_token_id: int    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-7)    end_token_id: int [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-8)    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-9)    start_token: str = "<think>"    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-10)    end_token: str = "</think>" [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-11)    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-12)    @classmethod    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-13)    def from_tokenizer(cls, tokenizer: PythonBackend) -> Reasoner:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-14)        return cls(            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-15)            start_token_id=tokenizer.encode("<think>", add_special_tokens=False)[0],            [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-16)            end_token_id=tokenizer.encode("</think>", add_special_tokens=False)[0],        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-17)        ) [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-18)    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-19)    def is_reasoning_end(self, input_ids: list[int]) -> bool:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-20)        return self.end_token_id in input_ids [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-21)    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-22)    def is_reasoning_end_streaming(self, input_ids: list[int], delta_ids: list[int]) -> bool:        [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-23)        return self.end_token_id in delta_token_ids    [](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-16-24)    ...`

The structured output engine like [xgrammar](https://github.com/mlc-ai/xgrammar) will use `end_token_id` to check if the reasoning content is present in the model output and skip the structured output if it is the case.

Finally, you can enable reasoning for the model by using the `--reasoning-parser` flags.

`[](https://docs.vllm.ai/en/latest/features/reasoning_outputs/#__codelineno-17-1)vllm serve <model_tag> --reasoning-parser example`

October 1, 2026

Back to top