Quantization - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/README.md "Edit this page")

# Quantization[¶](https://docs.vllm.ai/en/latest/features/quantization/#quantization "Permanent link")

Quantization trades off model precision for smaller memory footprint, allowing large models to be run on a wider range of devices.

Tip

To get started with quantization, see [LLM Compressor](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/), a library for optimizing models for deployment with vLLM that supports FP8, INT8, INT4, and other quantization formats.

The following are the supported quantization formats for vLLM:

*   [AutoAWQ](https://docs.vllm.ai/en/latest/features/quantization/auto_awq/)
*   [BitsAndBytes](https://docs.vllm.ai/en/latest/features/quantization/bnb/)
*   [GPTQModel](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/)
*   [Intel Neural Compressor](https://docs.vllm.ai/en/latest/features/quantization/inc/)
*   [LLM Compressor](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/)
    *   [FP8 W8A8](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/)
    *   [INT4 W4A16](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/)
    *   [INT8 W4A8](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int8_w4a8/)
    *   [INT8 W8A8](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int8_w8a8/)
*   [NVIDIA Model Optimizer](https://docs.vllm.ai/en/latest/features/quantization/modelopt/)
*   [Online Quantization](https://docs.vllm.ai/en/latest/features/quantization/online/)
*   [AMD Quark](https://docs.vllm.ai/en/latest/features/quantization/quark/)
*   [Quantized KV Cache](https://docs.vllm.ai/en/latest/features/quantization/quantized_kvcache/)
*   [TorchAO](https://docs.vllm.ai/en/latest/features/quantization/torchao/)
*   [FP8 ViT Encoder Attention](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/)

## Selecting Linear Backends per Quantization[¶](https://docs.vllm.ai/en/latest/features/quantization/#selecting-linear-backends-per-quantization "Permanent link")

`--linear-backend` selects one backend for all quantized linear layers. For mixed-precision models that use more than one linear quantization scheme, use `linear_backend_per_quant` to override the backend for individual schemes:

`[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-0-1)vllm serve <model> \   [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-0-2)  --linear-backend cutlass \  [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-0-3)  --kernel-config '{"linear_backend_per_quant":{"nvfp4_w4a16":"humming"}}'`

Here, NVFP4 W4A16 linear layers use Humming, while all other quantized linear layers use CUTLASS. Per-quantization overrides take precedence over `--linear-backend`; schemes without an override continue to use the global setting, including automatic selection when it is `auto`.

## Supported Hardware[¶](https://docs.vllm.ai/en/latest/features/quantization/#supported-hardware "Permanent link")

The table below shows the compatibility of various quantization implementations with different hardware platforms in vLLM:

Implementation

Volta

Turing

Ampere

Ada

Hopper

AMD GPU

Intel GPU

x86 CPU

Arm CPU

AWQ

❌

✅︎

✅︎

✅︎

✅︎

❌

✅︎

✅︎

❌

GPTQ

✅︎

✅︎

✅︎

✅︎

✅︎

❌

✅︎

✅︎

❌

Marlin (GPTQ/AWQ/FP8/FP4)

❌

✅︎\*

✅︎

✅︎

✅︎

❌

❌

❌

❌

llm-compressor INT8 (W8A8)

❌

✅︎

✅︎

✅︎

✅︎

❌

❌

✅︎

✅︎

llm-compressor INT8 (W4A8)

❌

❌

❌

❌

❌

❌

❌

❌

✅︎

llm-compressor FP8 (W8A8)

❌

❌

❌

✅︎

✅︎

✅︎

❌

❌

❌

bitsandbytes

✅︎

✅︎

✅︎

✅︎

✅︎

❌

❌

❌

❌

DeepSpeedFP

✅︎

✅︎

✅︎

✅︎

✅︎

❌

❌

❌

❌

GGUF

✅︎

✅︎

✅︎

✅︎

✅︎

✅︎

❌

❌

❌

*   Volta refers to SM 7.0, Turing to SM 7.5, Ampere to SM 8.0/8.6, Ada to SM 8.9, and Hopper to SM 9.0.
*   ✅︎ indicates that the quantization method is supported on the specified hardware.
*   ❌ indicates that the quantization method is not supported on the specified hardware.
*   All Intel Gaudi quantization support has been migrated to [vLLM-Gaudi](https://github.com/vllm-project/vllm-gaudi).
*   \*Turing does not support Marlin MXFP4.

Note

For information on quantization support on Google TPU, please refer to the [TPU-Inference Recommended Models and Features](https://docs.vllm.ai/projects/tpu/en/latest/recommended_models_features/) documentation.

Note

This compatibility chart is subject to change as vLLM continues to evolve and expand its support for different hardware platforms and quantization methods.

For the most up-to-date information on hardware support and quantization methods, please refer to [vllm/model\_executor/layers/quantization](https://github.com/vllm-project/vllm/tree/main/vllm/model_executor/layers/quantization) or consult with the vLLM development team.

## Out-of-Tree Quantization Plugins[¶](https://docs.vllm.ai/en/latest/features/quantization/#out-of-tree-quantization-plugins "Permanent link")

vLLM supports registering custom, out-of-tree quantization methods using the `@register_quantization_config` decorator. This allows you to implement and use your own quantization schemes without modifying the vLLM codebase.

### Registering a Custom Quantization Method[¶](https://docs.vllm.ai/en/latest/features/quantization/#registering-a-custom-quantization-method "Permanent link")

To register a custom quantization method, create a class that inherits from [`QuantizationConfig`](https://docs.vllm.ai/en/latest/api/vllm/model_executor/layers/quantization/base_config/#vllm.model_executor.layers.quantization.base_config.QuantizationConfig "            QuantizationConfig") and decorate it with `@register_quantization_config`. The `get_quant_method` dispatches to the appropriate quantize method based on the layer type:

`[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-1)import torch [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-2)from vllm.model_executor.layers.quantization import (     [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-3)    register_quantization_config, [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-4)) [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-5)from vllm.model_executor.layers.quantization.base_config import (     [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-6)    QuantizationConfig,    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-7)    QuantizeMethodBase, [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-8)) [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-9)from vllm.model_executor.layers.linear import LinearBase [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-10)from vllm.model_executor.layers.fused_moe import FusedMoE [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-11)[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-12)@register_quantization_config("my_quant") [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-13)class MyQuantConfig(QuantizationConfig):     [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-14)    """Custom quantization config.""" [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-15)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-16)    def get_name(self) -> str:        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-17)        return "my_quant" [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-18)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-19)    def get_supported_act_dtypes(self) -> list:        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-20)        return [torch.float16, torch.bfloat16] [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-21)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-22)    @classmethod    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-23)    def get_min_capability(cls) -> int:        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-24)        # Minimum GPU compute capability, -1 for no restriction        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-25)        return -1 [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-26)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-27)    @staticmethod    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-28)    def get_config_filenames() -> list[str]:        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-29)        # Config files to search for in model directory        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-30)        return [] [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-31)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-32)    @classmethod    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-33)    def from_config(cls, config: dict) -> "MyQuantConfig":        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-34)        # Create config from model's quantization config        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-35)        return cls() [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-36)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-37)    def get_quant_method(        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-38)        self, layer: torch.nn.Module, prefix: str    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-39)    ) -> QuantizeMethodBase | None:        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-40)        # Dispatch based on layer type        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-41)        # NOTE: you only need to implement methods you care about        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-42)        if isinstance(layer, LinearBase):            [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-43)            return MyQuantLinearMethod()        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-44)        elif isinstance(layer, FusedMoE):            [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-45)            return MyQuantMoEMethod(layer.moe_config)        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-1-46)        return None`

### Required QuantizationConfig Methods[¶](https://docs.vllm.ai/en/latest/features/quantization/#required-quantizationconfig-methods "Permanent link")

Your custom [`QuantizationConfig`](https://docs.vllm.ai/en/latest/api/vllm/model_executor/layers/quantization/base_config/#vllm.model_executor.layers.quantization.base_config.QuantizationConfig "            QuantizationConfig") subclass must implement these abstract methods:

Method

Description

`get_name()`

Returns the name of the quantization method

`get_supported_act_dtypes()`

Returns list of supported activation dtypes (e.g., `torch.float16`)

`get_min_capability()`

Returns minimum GPU compute capability (e.g., 80 for Ampere, -1 for no restriction)

`get_config_filenames()`

Returns list of config filenames to search for in model directory

`from_config(config)`

Class method to create config from model's quantization config dict

`get_quant_method(layer, prefix)`

Returns the quantization method for a given layer, or `None` to skip

### Implementing a Quantized Linear Method[¶](https://docs.vllm.ai/en/latest/features/quantization/#implementing-a-quantized-linear-method "Permanent link")

For linear layers, return a [`QuantizeMethodBase`](https://docs.vllm.ai/en/latest/api/vllm/model_executor/layers/quantization/base_config/#vllm.model_executor.layers.quantization.base_config.QuantizeMethodBase "            QuantizeMethodBase") subclass from `get_quant_method`. You can extend [`UnquantizedLinearMethod`](https://docs.vllm.ai/en/latest/api/vllm/model_executor/layers/linear/#vllm.model_executor.layers.linear.UnquantizedLinearMethod "            UnquantizedLinearMethod") as a starting point:

`[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-1)from vllm.model_executor.layers.linear import UnquantizedLinearMethod [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-2)[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-3)class MyQuantLinearMethod(UnquantizedLinearMethod):     [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-4)    """Custom quantization method for linear layers.""" [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-5)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-6)    def create_weights(        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-7)        self, layer: torch.nn.Module, *weight_args, **extra_weight_attrs    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-8)    ):        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-9)        # Create quantized weights for the layer        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-10)        ... [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-11)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-12)    def apply(        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-13)        self,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-14)        layer: torch.nn.Module,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-15)        x: torch.Tensor,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-16)        bias: torch.Tensor | None = None,    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-17)    ) -> torch.Tensor:        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-18)        # Apply custom quantization logic here        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-2-19)        ...`

### Implementing a Quantized MoE Method[¶](https://docs.vllm.ai/en/latest/features/quantization/#implementing-a-quantized-moe-method "Permanent link")

For Mixture of Experts (MoE) models, return a `FusedMoEMethodBase` subclass from `get_quant_method`. You can use [`UnquantizedFusedMoEMethod`](https://docs.vllm.ai/en/latest/api/vllm/model_executor/layers/fused_moe/unquantized_fused_moe_method/#vllm.model_executor.layers.fused_moe.unquantized_fused_moe_method.UnquantizedFusedMoEMethod "            UnquantizedFusedMoEMethod") to skip MoE quantization:

`[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-1)from vllm.model_executor.layers.fused_moe.layer import UnquantizedFusedMoEMethod [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-2)from vllm.model_executor.layers.fused_moe.fused_moe_method_base import (     [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-3)    FusedMoEMethodBase, [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-4)) [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-5)from vllm.model_executor.layers.fused_moe.config import FusedMoEQuantConfig [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-6)[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-7)class MyQuantMoEMethod(FusedMoEMethodBase):     [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-8)    """Custom quantization method for MoE layers.""" [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-9)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-10)    def create_weights(        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-11)        self,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-12)        layer: torch.nn.Module,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-13)        num_experts: int,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-14)        hidden_size: int,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-15)        intermediate_size_per_partition: int,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-16)        params_dtype: torch.dtype,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-17)        **extra_weight_attrs,    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-18)    ):        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-19)        # Create quantized weights for the MoE layer        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-20)        ... [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-21)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-22)    def apply(        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-23)        self,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-24)        layer: torch.nn.Module,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-25)        router: "FusedMoERouter",        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-26)        x: torch.Tensor,        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-27)        router_logits: torch.Tensor,    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-28)    ) -> torch.Tensor:        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-29)        # Apply MoE computation with quantized weights        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-30)        ... [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-31)    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-32)    def get_fused_moe_quant_config(        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-33)        self, layer: torch.nn.Module    [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-34)    ) -> FusedMoEQuantConfig | None:        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-35)        # Return the MoE quantization configuration        [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-3-36)        ...`

See existing implementations like [`Fp8MoEMethod`](https://docs.vllm.ai/en/latest/api/vllm/model_executor/layers/quantization/fp8/#vllm.model_executor.layers.quantization.fp8.Fp8MoEMethod "            Fp8MoEMethod") in `vllm/model_executor/layers/quantization/fp8.py` for reference.

### Using the Plugin[¶](https://docs.vllm.ai/en/latest/features/quantization/#using-the-plugin "Permanent link")

Once registered, you can use your custom quantization method with vLLM:

`[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-4-1)# Register your quantization method (import the module containing your config) [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-4-2)import my_quant_plugin [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-4-3)[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-4-4)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-4-5)[](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-4-6)# Use the custom quantization method [](https://docs.vllm.ai/en/latest/features/quantization/#__codelineno-4-7)llm = LLM(model="your-model", quantization="my_quant")`

For more information on the plugin system, see the [Plugin System documentation](https://docs.vllm.ai/en/latest/design/plugin_system/).

September 14, 2026

Back to top