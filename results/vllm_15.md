MTP (Multi-Token Prediction) - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/speculative_decoding/mtp/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fspeculative_decoding%2Fmtp%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fspeculative_decoding%2Fmtp%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/speculative_decoding/mtp.md "Edit this page")

MTP (Multi-Token Prediction)[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#mtp-multi-token-prediction "Permanent link")
==============================================================================================================================================

MTP is a speculative decoding method where the target model includes native multi-token prediction capability. Unlike draft-model-based methods, you do not need to provide a separate draft model.

MTP is useful when:

*   Your model natively supports MTP.
*   You want model-based speculative decoding with minimal extra configuration.

Gemma 4 Assistant Models[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#gemma-4-assistant-models "Permanent link")
----------------------------------------------------------------------------------------------------------------------------------------

Gemma 4 assistant checkpoints use vLLM's Gemma 4 MTP path. They are not generic draft models, even though they are passed through the `model` field in `--speculative-config`.

Use `"method": "mtp"` when serving Gemma 4 with an assistant checkpoint:

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-0-1)vllm serve google/gemma-4-E2B-it \     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-0-2)    --tensor-parallel-size 1 \    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-0-3)    --max-model-len 8192 \    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-0-4)    --speculative-config '{"method":"mtp","model":"gg-hf-am/gemma-4-E2B-it-assistant","num_speculative_tokens":1}'`

The E2B, E4B, 12B, 26B-A4B, and 31B Gemma 4 IT assistant checkpoints are supported. Tower-based variants use `model_type: gemma4_assistant` and the encoder-free Gemma 4 Unified variant (12B) uses `model_type: gemma4_unified_assistant`. vLLM maps both to `Gemma4MTPModel` internally and wires the assistant layers to share KV cache with the target model.

If an older vLLM release logs `SpeculativeConfig(method='draft_model', ...)` for a Gemma 4 assistant checkpoint, that release is treating the assistant as a generic draft model and may fail during initialization for multimodal Gemma 4 targets. Upgrade to a version with Gemma 4 MTP support instead.

Offline Example[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#offline-example "Permanent link")
----------------------------------------------------------------------------------------------------------------------

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-1)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-2)[](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-3)prompts = ["The future of AI is"] [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-4)sampling_params = SamplingParams(temperature=0.8, top_p=0.95) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-5)[](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-6)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-7)    model="XiaomiMiMo/MiMo-7B-Base",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-8)    tensor_parallel_size=1,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-9)    speculative_config={        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-10)        "method": "mtp",        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-11)        "num_speculative_tokens": 1,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-12)    }, [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-13)) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-14)outputs = llm.generate(prompts, sampling_params) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-15)[](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-16)for output in outputs:     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-17)    prompt = output.prompt    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-18)    generated_text = output.outputs[0].text    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-1-19)    print(f"Prompt: {prompt!r}, Generated text: {generated_text!r}")`

Online Example[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#online-example "Permanent link")
--------------------------------------------------------------------------------------------------------------------

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-2-1)vllm serve XiaomiMiMo/MiMo-7B-Base \     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-2-2)    --tensor-parallel-size 1 \    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#__codelineno-2-3)    --speculative-config '{"method":"mtp","num_speculative_tokens":1}'`

Notes[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/#notes "Permanent link")
--------------------------------------------------------------------------------------------------

*   MTP only works for model families that support MTP in vLLM.
*   `num_speculative_tokens` controls speculative depth. A small value like `1` is a good default to start with.
*   If your model does not support MTP, use another method such as EAGLE or draft model speculation.

June 3, 2026

Back to top