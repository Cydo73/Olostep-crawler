Context Extension - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/context_extension/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fcontext_extension%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fcontext_extension%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/context_extension.md "Edit this page")

# Context Extension[¶](https://docs.vllm.ai/en/latest/features/context_extension/#context-extension "Permanent link")

Note

The `--rope-scaling` parameter used in older versions of vLLM is no longer supported. Please use the `--hf-overrides` method with `rope_parameters` instead.

This directory contains examples for extending the context length of models using vLLM.

## Offline Inference Example[¶](https://docs.vllm.ai/en/latest/features/context_extension/#offline-inference-example "Permanent link")

The [`context_extension.py`](https://github.com/vllm-project/vllm/blob/main/examples/features/context_extension/context_extension_offline.py) script demonstrates how to extend the context length of a Qwen model using the YARN method (rope\_parameters) and run a simple chat example.

### Usage[¶](https://docs.vllm.ai/en/latest/features/context_extension/#usage "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-0-1)python examples/features/context_extension/context_extension_offline.py`

## OpenAI Online Method[¶](https://docs.vllm.ai/en/latest/features/context_extension/#openai-online-method "Permanent link")

You can also use vLLM's OpenAI-compatible API to serve models with extended context length.

### Usage[¶](https://docs.vllm.ai/en/latest/features/context_extension/#usage_1 "Permanent link")

Run the vLLM server with the following command to extend the context length using YARN:

`[](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-1-1)vllm serve Qwen/Qwen3-0.6B \   [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-1-2)  --hf-overrides '{"rope_parameters": {"factor": 4.0, "original_max_position_embeddings": 32768, "rope_theta": 1000000, "rope_type": "yarn"}}' \  [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-1-3)  --max-model-len 131072`

### Client Example[¶](https://docs.vllm.ai/en/latest/features/context_extension/#client-example "Permanent link")

After starting the server, you can use the OpenAI Python client to interact with it:

`[](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-2)[](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-3)client = OpenAI(     [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-4)    base_url="http://localhost:8000/v1",    [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-5)    api_key="token-abc123"  # Dummy API key, required by the client [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-6)) [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-7)[](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-8)response = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-9)    model="Qwen/Qwen3-0.6B",    [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-10)    messages=[        [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-11)        {"role": "system", "content": "You are a helpful assistant"},        [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-12)        {"role": "user", "content": "Hello"}    [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-13)    ],    [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-14)    max_tokens=128,    [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-15)    temperature=0.8,    [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-16)    top_p=0.95 [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-17)) [](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-18)[](https://docs.vllm.ai/en/latest/features/context_extension/#__codelineno-2-19)print(response.choices[0].message.content)`

### Key Parameters[¶](https://docs.vllm.ai/en/latest/features/context_extension/#key-parameters "Permanent link")

The available parameters depend on the `rope_type` you choose. For detailed information about all supported RoPE types and their specific parameters, please refer to the [Hugging Face Transformers RoPE documentation](https://huggingface.co/docs/transformers/main/en/internal/rope_utils#transformers.RopeParameters).

Common parameters include:

*   `rope_type`: The type of RoPE implementation (e.g., "yarn", "linear", "dynamic")
*   `factor`: The factor by which to extend the context length
*   `original_max_position_embeddings`: The original maximum position embeddings of the model

The following parameters are specific to vLLM:

*   `max_model_len`: The new maximum sequence length after extension (original \* factor). Used for KV cache pre‑allocation and request limit at serving time.

April 28, 2026

Back to top