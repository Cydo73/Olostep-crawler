Online Quantization - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/online/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fonline%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fonline%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/online.md "Edit this page")

# Online Quantization[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#online-quantization "Permanent link")

Online quantization lets you take a BF16/FP16 model and quantize its Linear and MoE weights to lower precision (such as FP8) at load time, without needing a pre-quantized checkpoint or calibration data. Weights are converted during model loading and activations are dynamically scaled during each forward pass.

## Quick Start[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#quick-start "Permanent link")

Pass a scheme name to the `quantization` parameter:

``[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-2)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-3)# Per-tensor FP8 quantization (one scale per weight tensor) [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-4)llm = LLM("meta-llama/Llama-3.1-8B", quantization="fp8_per_tensor") [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-5)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-6)# Per-block FP8 quantization (128x128 block scaling for weights and 1x128 block scaling for activations) [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-7)llm = LLM("meta-llama/Llama-3.1-8B", quantization="fp8_per_block") [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-8)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-9)# MXFP8 quantization for weights and activations [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-10)llm = LLM("meta-llama/Llama-3.1-8B", quantization="mxfp8") [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-11)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-12)# MXFP4 weight; activation quantization depends on the `linear_backend` picked [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-13)llm = LLM("meta-llama/Llama-3.1-8B", quantization="mxfp4") [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-14)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-15)# MXFP4 MOE-only weight and activation quantization [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-16)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-17)    "Qwen/Qwen3.5-35B-A3B",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-18)    quantization="mxfp4",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-19)    quantization_config={"linear": {"activation": None, "weight": None}} [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-0-20))``

Or with the CLI:

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-1-1)vllm serve meta-llama/Llama-3.1-8B --quantization fp8_per_tensor [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-1-2)vllm serve meta-llama/Llama-3.1-8B --quantization fp8_per_block [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-1-3)vllm serve meta-llama/Llama-3.1-8B --quantization mxfp8 [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-1-4)vllm serve meta-llama/Llama-3.1-8B --quantization mxfp4 [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-1-5)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-1-6)vllm serve Qwen/Qwen3.5-35B-A3B --quantization mxfp4 \     [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-1-7)    --quantization-config '{"linear":{"activation":null,"weight":null}}'`

## Supported Schemes[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#supported-schemes "Permanent link")

Scheme

Weight recipe

Activation recipe

Notes

`fp8_per_tensor`

fp8\_e4m3 data, fp32 per-tensor scale

fp8\_e4m3 data, fp32 per-tensor scale

On some GPUs (Ada, Hopper) linear activations use per-token scaling for better performance

`fp8_per_block`

fp8\_e4m3 data, fp32 per-128x128-block scale

fp8\_e4m3 data, fp32 per-1x128-block scale

`mxfp8`

fp8\_e4m3 data, e8m0 per-1x32-block scale

fp8\_e4m3 data, e8m0 per-1x32-block scale

Requires SM 100+ (Blackwell or newer) for w8a8, other GPUs use a w8a16 fallback

`mxfp4`

fp4\_e2m1 data, e8m0 per-1x32-block scale ([OCP MX specs](https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf))

\- linear: fp4\_e2m1 data, e8m0 per-1x32-block scale in some backends, or BF16.  
\- MOE: fp4\_e2m1 data, e8m0 per-1x32-block scale.

Linear MXFP4 backend is auto-selected per platform, not enforcing activation dtype. Some use BF16 activation. Use `--linear-backend` to pin one (e.g. `--linear-backend flashinfer`).

## Advanced Configuration[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#advanced-configuration "Permanent link")

For fine-grained control, use a `quantization_config` dictionary.

### Schema[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#schema "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-2-1)quantization_config:   [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-2-2)  linear:    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-2-3)    weight: <name>      # see QUANT_KEY_NAMES in vllm/config/quantization.py    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-2-4)    activation: <name>  [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-2-5)  moe:    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-2-6)    weight: <name>    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-2-7)    activation: <name>  [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-2-8)  ignore: [<layer-name-or-regex-or-fnmatch-pattern>, ...]`

`linear` and `moe` accept a full `{weight, activation}` dict, or a bare string. A string resolves first against the `--quantization` shorthands (taking the matching layer-kind slot), then against `QUANT_KEY_NAMES` as a weight name. Unset fields fall back to the `--quantization` shorthand's defaults, or for already-quantized checkpoints to whatever the checkpoint declares.

On XPU, non-block FP8 scaled-mm linear layers default to W8A16; setting `--linear-backend xpu` forces W8A8. Use `--linear-backend xpu_woq` to explicitly select weight-only quantization (W8A16). Setting `--linear-backend torch` also forces W8A8 but runs the GEMM through `torch._scaled_mm` instead of the custom XPU kernel.

The CLI accepts the same shape as JSON or as dotted keys:

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-3-1)vllm serve <model> --quantization-config '{"moe":{"activation":"mxfp8"}}' [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-3-2)vllm serve <model> --quantization-config.moe.activation mxfp8`

### Activation overrides on already-quantized checkpoints[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#activation-overrides-on-already-quantized-checkpoints "Permanent link")

For checkpoint-quantized models, `quantization_config` lets you pick an activation format independently of the baked-in weights. The supported overrides are checkpoint-specific; today this is wired up for MXFP4 MoE checkpoints (gpt-oss) where you can opt into FP8 activations:

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-4-1)vllm serve openai/gpt-oss-20b --quantization-config.moe.activation mxfp8`

Combine with `--moe-backend` to pin a specific kernel family.

### Re-quantizing layers to a different precision[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#re-quantizing-layers-to-a-different-precision "Permanent link")

An online target can re-quantize a checkpoint-quantized (prequantized) layer at load time.

vLLM uses the checkpoint method to load and dequantize the checkpoint weight, and then applies the online quantization method. This requires the checkpoint method to implement weight dequantization, unsupported source and target combinations raise an error.

Currently supported combinations are:

Checkpoint layer

Online target

Requirements

Serialized ModelOpt MXFP8 linear

any online linear method

Target-specific hardware requirements

Serialized compressed-tensors NVFP4 MoE

any online MoE method

Target-specific hardware requirements

Serialized ModelOpt NVFP4 MoE

any online MoE method

Target-specific hardware requirements

Serialized Quark NVFP4 MoE

any online MoE method

Target-specific hardware requirements

For example, serialized ModelOpt MXFP8 linears can be converted to per-channel-weight/per-token-activation FP8 at load time:

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-5-1)vllm serve MiniMaxAI/MiniMax-M3-MXFP8 \   [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-5-2)  --linear-backend auto \  [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-5-3)  --quantization-config.linear fp8_per_channel`

Similarly, for example, NVFP4 MoE checkpoints can be re-quantized to any online MoE method, for example compressed-tensors NVFP4 experts to online MXFP4:

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-6-1)vllm serve RedHatAI/Qwen3-30B-A3B-NVFP4 \   [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-6-2)  --quantization-config '{"targets":{"*mlp.experts*":"mxfp4"}}'`

Info

Re-quantization is available for both linear and MoE layers.

Checkpoint-exclusion policy is not enforced by online quantization/re-quantization. Only exclusion through `--quantization-config.targets`/`--quantization-config.ignore` is enforced.

### Online quantization on unquantized layers from partially-quantized checkpoints[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#online-quantization-on-unquantized-layers-from-partially-quantized-checkpoints "Permanent link")

Online quantization can be used on already quantized checkpoints independently of their original `quant_method` (`modelopt`, `compressed-tensors`, `quark`, etc.), for layers that are left unquantized in the original checkpoint.

The checkpoint `quant_method` remains responsible for its quantized layers, while the selected unquantized layers use the requested online method.

For example:

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-7-1)vllm serve amd/Qwen3.5-35B-A3B-MXFP4 \   [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-7-2)  --quantization-config.linear mxfp8`

adds MXFP8 quantization to the dense linear layers of a Quark checkpoint where only MOE experts are quantized.

Info

`quantization_config.ignore` is an online-only exclusion: the original `quant_method` relies solely on its own ignore implementation and on the ignored layers specified in `config.json`.

### Separate Schemes for Dense and MoE Layers[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#separate-schemes-for-dense-and-moe-layers "Permanent link")

You can apply different quantization schemes to dense linear layers and MoE expert layers via the `linear` and `moe` fields. Each accepts either a full spec dict, or a bare string naming an online shorthand (e.g. `"fp8_per_block"`) or weight format (e.g. `"fp8_per_block_static"`); fields not set fall back to the shorthand defaults.

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-2)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-3)# Linear: per-block FP8; MoE: per-tensor FP8 (inherited from the shorthand) [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-4)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-5)    "ibm-granite/granite-3.0-1b-a400m-base",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-6)    quantization="fp8_per_tensor",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-7)    quantization_config={        [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-8)        "linear": "fp8_per_block",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-9)    }, [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-8-10))`

Or,

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-2)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-3)# Linear: per-tensor FP8 (inherited); MoE: per-block FP8 [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-4)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-5)    "ibm-granite/granite-3.0-1b-a400m-base",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-6)    quantization="fp8_per_tensor",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-7)    quantization_config={        [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-8)        "moe": "fp8_per_block",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-9)    }, [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-9-10))`

### Excluding Layers from Quantization[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#excluding-layers-from-quantization "Permanent link")

Use the `ignore` parameter to skip specific layers. It accepts exact layer names, regex patterns (prefixed with `re:`), and patterns understood by [`fnmatch.fnmatch`](https://docs.python.org/3/library/fnmatch.html#fnmatch.fnmatch):

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-2)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-3)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-4)    "ibm-granite/granite-3.0-1b-a400m-base",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-5)    quantization="fp8_per_tensor",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-6)    quantization_config={        [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-7)        "ignore": [            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-8)            # exact layer name            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-9)            "model.layers.1.self_attn.o_proj",            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-10)            # regex: skip all QKV projections            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-11)            "re:.*[qkv]_proj",            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-12)            # fnmatch: skip all MoE experts            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-13)            "*mlp.experts*",        [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-14)        ],    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-15)    }, [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-10-16))`

Note

For fused layers (e.g., `qkv_proj` which fuses `q_proj`, `k_proj`, `v_proj`), patterns may match the fused name directly or all of its unfused shard names.

### Fine-Grained Per-Layer Quantization Schemes[¶](https://docs.vllm.ai/en/latest/features/quantization/online/#fine-grained-per-layer-quantization-schemes "Permanent link")

Use the `targets` parameter to apply different online shorthands to different layers, instead of one scheme applied everywhere via `linear`/`moe`. Keys are exact layer names, regex patterns (prefixed with `re:`), or patterns understood by [`fnmatch.fnmatch`](https://docs.python.org/3/library/fnmatch.html#fnmatch.fnmatch); values are shorthand names (`fp8_per_tensor`, `fp8_per_block`, `fp8_per_channel`, `mxfp8`, `int8_per_channel_weight_only`, `nvfp4_per_token`).

Example:

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-2)[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-3)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-4)    "Qwen/Qwen3.5-35B-A3B",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-5)    quantization="online",    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-6)    quantization_config={        [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-7)        "targets": {            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-8)            # exact layer name            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-9)            "model.layers.0.self_attn.o_proj": "fp8_per_tensor",            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-10)            # regex: quantize all QKV projections            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-11)            r"re:.*self_attn\.qkv_proj.*": "mxfp8",            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-12)            # fnmatch: quantize all MoE experts            [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-13)            "*mlp.experts*": "mxfp4",        [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-14)        },    [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-15)    }, [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-11-16))`

Or with the CLI:

`[](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-12-1)vllm serve Qwen/Qwen3.5-35B-A3B \   [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-12-2)  --quantization online \  [](https://docs.vllm.ai/en/latest/features/quantization/online/#__codelineno-12-3)  --quantization-config '{"targets":{"model.layers.0.self_attn.o_proj":"fp8_per_tensor","re:.*self_attn\\.qkv_proj.*":"mxfp8","*mlp.experts*":"mxfp4"}}'`

Info

*   `targets` is mutually exclusive with online `linear` and `moe`: set one or the other, not both.
*   A layer that matches no `targets` pattern is left unchanged from its checkpoint dtype.
*   A layer name may not match both `targets` and `ignore`, raising an error.
*   A layer may not match more than one `targets` pattern, raising an error.
*   fnmatch-style patterns are supported only by online quantization; they are not applied to Quark or compressed-tensors configurations.

October 14, 2026

Back to top