Prompt Embedding Inputs - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/prompt_embeds/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fprompt_embeds%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fprompt_embeds%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/prompt_embeds.md "Edit this page")

# Prompt Embedding Inputs[¶](https://docs.vllm.ai/en/latest/features/prompt_embeds/#prompt-embedding-inputs "Permanent link")

This page teaches you how to pass prompt embedding inputs to vLLM.

## What are prompt embeddings?[¶](https://docs.vllm.ai/en/latest/features/prompt_embeds/#what-are-prompt-embeddings "Permanent link")

The traditional flow of text data for a Large Language Model goes from text to token ids (via a tokenizer) then from token ids to prompt embeddings. For a traditional decoder-only model (such as meta-llama/Llama-3.1-8B-Instruct), this step of converting token ids to prompt embeddings happens via a look-up from a learned embedding matrix, but the model is not limited to processing only the embeddings corresponding to its token vocabulary.

## Offline Inference[¶](https://docs.vllm.ai/en/latest/features/prompt_embeds/#offline-inference "Permanent link")

To input multi-modal data, follow this schema in [vllm.inputs.EmbedsPrompt](https://docs.vllm.ai/en/latest/api/vllm/inputs/#vllm.inputs.EmbedsPrompt "            EmbedsPrompt"):

*   `prompt_embeds`: A torch tensor representing a sequence of prompt/token embeddings. This has the shape (sequence\_length, hidden\_size), where sequence length is the number of tokens embeddings and hidden\_size is the hidden size (embedding size) of the model.

### Hugging Face Transformers Inputs[¶](https://docs.vllm.ai/en/latest/features/prompt_embeds/#hugging-face-transformers-inputs "Permanent link")

You can pass prompt embeddings from Hugging Face Transformers models to the `'prompt_embeds'` field of the prompt embedding dictionary, as shown in the following examples:

[examples/features/prompt\_embed/prompt\_embed\_offline.py](https://github.com/vllm-project/vllm/blob/main/examples/features/prompt_embed/prompt_embed_offline.py)

## Online Serving[¶](https://docs.vllm.ai/en/latest/features/prompt_embeds/#online-serving "Permanent link")

Our OpenAI-compatible server accepts prompt embeddings inputs via both the [Completions API](https://platform.openai.com/docs/api-reference/completions) and the [Chat Completions API](https://platform.openai.com/docs/api-reference/chat). Both are enabled by the `--enable-prompt-embeds` flag in `vllm serve`.

### Completions API[¶](https://docs.vllm.ai/en/latest/features/prompt_embeds/#completions-api "Permanent link")

Prompt embeddings inputs are added via a `'prompt_embeds'` key in the JSON request body.

When a mixture of `'prompt_embeds'` and `'prompt'` inputs are provided in a single request, the prompt embeds are always returned first.

Prompt embeddings are passed in as base64 encoded torch tensors.

The Completions endpoint does **not** apply a chat template to `prompt_embeds`. If the model assumes some chat template, the caller is responsible for producing embeddings for the full, already-templated prompt: apply the chat template, then embed the resulting token IDs. Anything the model would normally need (system prompt, role markers, generation prompt, etc.) must already be baked into the embedded tokens.

### Chat Completions API[¶](https://docs.vllm.ai/en/latest/features/prompt_embeds/#chat-completions-api "Permanent link")

Prompt embeddings can be included as content parts in chat messages, interleaved with text:

`[](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-1){   [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-2)  "messages": [    [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-3)    {      [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-4)      "role": "system",      [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-5)      "content": [        [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-6)        {"type": "text", "text": "You are a helpful assistant."},        [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-7)        {"type": "prompt_embeds", "data": "<base64_encoded_tensor>"}      [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-8)      ]    [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-9)    },    [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-10)    {      [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-11)      "role": "user",      [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-12)      "content": [        [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-13)        {"type": "prompt_embeds", "data": "<base64_encoded_tensor>"},        [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-14)        {"type": "text", "text": "Summarize the above."}      [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-15)      ]    [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-16)    }  [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-17)  ] [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-0-18)}`

Each `prompt_embeds` content part contains a `data` field with a base64-encoded `torch.Tensor` of shape `(num_tokens, hidden_size)`. Multiple `prompt_embeds` parts can appear in any message, in any position relative to text parts. The server expands each part into the correct number of placeholder tokens during chat template rendering, then splices the pre-computed embeddings into the model's input at the corresponding positions.

Unlike the Completions API, a `prompt_embeds` content part should encode **only** the content, not a templated conversation. The server wraps the chat template around the embedded content at request time, the same way it would for a plain text `content` string. Embedding a full templated conversation here would double-apply the template and produce incorrect inputs to the model.

Warning

The vLLM engine may crash if incorrect shape of embeddings is passed. Only enable this flag for trusted users!

### Transformers Inputs via OpenAI Client[¶](https://docs.vllm.ai/en/latest/features/prompt_embeds/#transformers-inputs-via-openai-client "Permanent link")

First, launch the OpenAI-compatible server:

`[](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-1-1)vllm serve meta-llama/Llama-3.2-1B-Instruct --runner generate \   [](https://docs.vllm.ai/en/latest/features/prompt_embeds/#__codelineno-1-2)  --max-model-len 4096 --enable-prompt-embeds`

Then, you can use the OpenAI client as follows:

[examples/features/prompt\_embed/prompt\_embed\_inference\_with\_openai\_client.py](https://github.com/vllm-project/vllm/blob/main/examples/features/prompt_embed/prompt_embed_inference_with_openai_client.py)

May 1, 2026

Back to top