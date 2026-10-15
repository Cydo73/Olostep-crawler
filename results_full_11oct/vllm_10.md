Features - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2F%3Fq%3D%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/README.md "Edit this page")

# Features[¶](https://docs.vllm.ai/en/latest/features/?q=#features "Permanent link")

## Compatibility Matrix[¶](https://docs.vllm.ai/en/latest/features/?q=#compatibility-matrix "Permanent link")

The tables below show mutually exclusive features and the support on some hardware.

The symbols used have the following meanings:

*   ✅ = Full compatibility
*   🟠 = Partial compatibility
*   ❌ = No compatibility
*   ❔ = Unknown or TBD

Note

Check the ❌ or 🟠 with links to see tracking issue for unsupported feature/hardware combination.

### Feature x Feature[¶](https://docs.vllm.ai/en/latest/features/?q=#feature-x-feature "Permanent link")

Feature

[CP](https://docs.vllm.ai/en/latest/configuration/optimization/#chunked-prefill)

[APC](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/)

[LoRA](https://docs.vllm.ai/en/latest/features/lora/)

[SD](https://docs.vllm.ai/en/latest/features/speculative_decoding/)

CUDA graph

[pooling](https://docs.vllm.ai/en/latest/models/pooling_models/)

enc-dec

logP

prmpt logP

async output

multi-step

mm

best-of

beam-search

[prompt-embeds](https://docs.vllm.ai/en/latest/features/prompt_embeds/)

[CP](https://docs.vllm.ai/en/latest/configuration/optimization/#chunked-prefill)

✅

[APC](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/)

✅

✅

[LoRA](https://docs.vllm.ai/en/latest/features/lora/)

✅

✅

✅

[SD](https://docs.vllm.ai/en/latest/features/speculative_decoding/)

✅

✅

❌

✅

CUDA graph

✅

✅

✅

✅

✅

[pooling](https://docs.vllm.ai/en/latest/models/pooling_models/)

🟠\*

🟠\*

✅

❌

✅

✅

enc-dec

❌

[❌](https://github.com/vllm-project/vllm/issues/7366)

❌

[❌](https://github.com/vllm-project/vllm/issues/7366)

✅

✅

✅

logP

✅

✅

✅

✅

✅

❌

✅

✅

prmpt logP

✅

✅

✅

✅

✅

❌

✅

✅

✅

async output

✅

✅

✅

❌

✅

❌

❌

✅

✅

✅

multi-step

❌

✅

❌

❌

✅

❌

❌

✅

✅

✅

✅

[mm](https://docs.vllm.ai/en/latest/features/multimodal_inputs/)

✅

✅

[🟠](https://github.com/vllm-project/vllm/pull/4194)^

❔

✅

✅

✅

✅

✅

✅

❔

✅

best-of

✅

✅

✅

[❌](https://github.com/vllm-project/vllm/issues/6137)

✅

❌

✅

✅

✅

❔

[❌](https://github.com/vllm-project/vllm/issues/7968)

✅

✅

beam-search

✅

✅

✅

[❌](https://github.com/vllm-project/vllm/issues/6137)

✅

❌

✅

✅

✅

❔

[❌](https://github.com/vllm-project/vllm/issues/7968)

❔

✅

✅

[prompt-embeds](https://docs.vllm.ai/en/latest/features/prompt_embeds/)

✅

✅

✅

❌

✅

❌

❌

✅

❌

❔

❔

✅

❔

❔

✅

\* Chunked prefill and prefix caching are only applicable to last-token or all pooling with causal attention.  
^ LoRA is only applicable to the language backbone of multimodal models.

### Feature x Hardware[¶](https://docs.vllm.ai/en/latest/features/?q=#feature-x-hardware "Permanent link")

Feature

Volta

Turing

Ampere

Ada

Hopper

CPU

AMD

Intel GPU

[CP](https://docs.vllm.ai/en/latest/configuration/optimization/#chunked-prefill)

[❌](https://github.com/vllm-project/vllm/issues/2729)

✅

✅

✅

✅

✅

✅

✅

[APC](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/)

[❌](https://github.com/vllm-project/vllm/issues/3687)

✅

✅

✅

✅

✅

✅

✅

[LoRA](https://docs.vllm.ai/en/latest/features/lora/)

✅

✅

✅

✅

✅

✅

✅

✅

[SD](https://docs.vllm.ai/en/latest/features/speculative_decoding/)

✅

✅

✅

✅

✅

✅

✅

✅

CUDA graph

✅

✅

✅

✅

✅

❌

✅

[❌](https://github.com/vllm-project/vllm/issues/26970)

[pooling](https://docs.vllm.ai/en/latest/models/pooling_models/)

✅

✅

✅

✅

✅

✅

✅

✅

enc-dec

✅

✅

✅

✅

✅

✅

❌

✅

[mm](https://docs.vllm.ai/en/latest/features/multimodal_inputs/)

✅

✅

✅

✅

✅

✅

✅

✅

[prompt-embeds](https://docs.vllm.ai/en/latest/features/prompt_embeds/)

✅

✅

✅

✅

✅

✅

❔

✅

logP

✅

✅

✅

✅

✅

✅

✅

✅

prmpt logP

✅

✅

✅

✅

✅

✅

✅

✅

async output

✅

✅

✅

✅

✅

❌

❌

✅

multi-step

✅

✅

✅

✅

✅

[❌](https://github.com/vllm-project/vllm/issues/8477)

✅

✅

best-of

✅

✅

✅

✅

✅

✅

✅

✅

beam-search

✅

✅

✅

✅

✅

✅

✅

✅

Note

For information on feature support on Google TPU, please refer to the [TPU-Inference Recommended Models and Features](https://docs.vllm.ai/projects/tpu/en/latest/recommended_models_features/) documentation.

September 14, 2026

Back to top