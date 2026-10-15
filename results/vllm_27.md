NVIDIA Model Optimizer - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/modelopt/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fmodelopt%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fmodelopt%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/modelopt.md "Edit this page")

# NVIDIA Model Optimizer[¶](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#nvidia-model-optimizer "Permanent link")

The [NVIDIA Model Optimizer](https://github.com/NVIDIA/Model-Optimizer) is a library designed to optimize models for inference with NVIDIA GPUs. It includes tools for Post-Training Quantization (PTQ) and Quantization Aware Training (QAT) of Large Language Models (LLMs), Vision Language Models (VLMs), and diffusion models.

We recommend installing the library with:

`[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-0-1)pip install nvidia-modelopt`

## Supported ModelOpt checkpoint formats[¶](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#supported-modelopt-checkpoint-formats "Permanent link")

vLLM detects ModelOpt checkpoints via `hf_quant_config.json` and supports the following `quantization.quant_algo` values:

*   `FP8`: per-tensor weight scale (+ optional static activation scale).
*   `FP8_PER_CHANNEL_PER_TOKEN`: per-channel weight scale and dynamic per-token activation quantization.
*   `FP8_PB_WO` (ModelOpt may emit `fp8_pb_wo`): block-scaled FP8 weight-only (typically 128×128 blocks).
*   `NVFP4`: ModelOpt NVFP4 checkpoints (use `quantization="modelopt_fp4"`).
*   `W4A16_NVFP4`: weight-only ModelOpt NVFP4 checkpoints with 16-bit activations (use `quantization="modelopt_fp4"`).
*   `MXFP8`: ModelOpt MXFP8 checkpoints (use `quantization="modelopt_mxfp8"`).

Note

For NVFP4 checkpoints, vLLM selects a GEMM kernel automatically at load time from the backends available on the current platform (CUTLASS, FlashInfer, Marlin, and others). On GPUs without a supported native FP4 GEMM kernel, vLLM falls back to weight-only (W4A16) execution via Marlin and logs a warning; this may reduce throughput for compute-heavy workloads. Use `--linear-backend` to override the automatic selection (this replaces the deprecated `VLLM_NVFP4_GEMM_BACKEND` environment variable). Values relevant to NVFP4 include `cutlass`, `flashinfer_cutlass`, `flashinfer_cutedsl`, `flashinfer_trtllm`, `flashinfer_cudnn`, and `marlin`; see [`KernelConfig`](https://docs.vllm.ai/en/latest/api/vllm/config/kernel/#vllm.config.kernel.KernelConfig "            KernelConfig") on the [Engine Arguments](https://docs.vllm.ai/en/latest/configuration/engine_args/) page and shown by `vllm serve --help=KernelConfig`.

Note

For models quantized to MXFP8 with BF16 activations on SM100-family GPUs, use `--linear-backend flashinfer_trtllm` to select FlashInfer's TensorRT-LLM GEMM backend.

## Quantizing HuggingFace Models with PTQ[¶](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#quantizing-huggingface-models-with-ptq "Permanent link")

You can quantize HuggingFace models using the example scripts provided in the Model Optimizer repository. The primary script for LLM PTQ is typically found within the `examples/llm_ptq` directory.

Below is an example showing how to quantize a model using modelopt's PTQ API:

Code

`[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-1)import modelopt.torch.quantization as mtq [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-2)from transformers import AutoModelForCausalLM [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-3)[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-4)# Load the model from HuggingFace [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-5)model = AutoModelForCausalLM.from_pretrained("<path_or_model_id>") [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-6)[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-7)# Select the quantization config, for example, FP8 [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-8)config = mtq.FP8_DEFAULT_CFG [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-9)[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-10)# Define a forward loop function for calibration [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-11)def forward_loop(model):     [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-12)    for data in calib_set:        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-13)        model(data) [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-14)[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-15)# PTQ with in-place replacement of quantized modules [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-1-16)model = mtq.quantize(model, config, forward_loop)`

After the model is quantized, you can export it to a quantized checkpoint using the export API:

`[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-2-1)import torch [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-2-2)from modelopt.torch.export import export_hf_checkpoint [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-2-3)[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-2-4)with torch.inference_mode():     [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-2-5)    export_hf_checkpoint(        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-2-6)        model,  # The quantized model.        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-2-7)        export_dir,  # The directory where the exported files will be stored.    [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-2-8)    )`

The quantized checkpoint can then be deployed with vLLM. As an example, the following code shows how to deploy `nvidia/Llama-3.1-8B-Instruct-FP8`, which is the FP8 quantized checkpoint derived from `meta-llama/Llama-3.1-8B-Instruct`, using vLLM:

Code

`[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-1)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-2)[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-3)def main():     [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-4)    model_id = "nvidia/Llama-3.1-8B-Instruct-FP8" [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-5)    [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-6)    # Ensure you specify quantization="modelopt" when loading the modelopt checkpoint    [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-7)    llm = LLM(model=model_id, quantization="modelopt", trust_remote_code=True) [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-8)    [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-9)    sampling_params = SamplingParams(temperature=0.8, top_p=0.9) [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-10)    [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-11)    prompts = [        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-12)        "Hello, my name is",        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-13)        "The president of the United States is",        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-14)        "The capital of France is",        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-15)        "The future of AI is",    [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-16)    ] [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-17)    [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-18)    outputs = llm.generate(prompts, sampling_params) [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-19)    [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-20)    for output in outputs:        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-21)        prompt = output.prompt        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-22)        generated_text = output.outputs[0].text        [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-23)        print(f"Prompt: {prompt!r}, Generated text: {generated_text!r}") [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-24)[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-25)if __name__ == "__main__":     [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-3-26)    main()`

## Running the OpenAI-compatible server[¶](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#running-the-openai-compatible-server "Permanent link")

To serve a local ModelOpt checkpoint via the OpenAI-compatible API:

`[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-4-1)vllm serve <path_to_exported_checkpoint> \   [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-4-2)  --quantization modelopt \  [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-4-3)  --host 0.0.0.0 --port 8000`

## Testing (local checkpoints)[¶](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#testing-local-checkpoints "Permanent link")

vLLM's ModelOpt unit tests are gated by local checkpoint paths and are skipped by default in CI. To run the tests locally:

`[](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-5-1)export VLLM_TEST_MODELOPT_FP8_PC_PT_MODEL_PATH=<path_to_fp8_pc_pt_checkpoint> [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-5-2)export VLLM_TEST_MODELOPT_FP8_PB_WO_MODEL_PATH=<path_to_fp8_pb_wo_checkpoint> [](https://docs.vllm.ai/en/latest/features/quantization/modelopt/#__codelineno-5-3)pytest -q tests/quantization/test_modelopt.py`

October 2, 2026

Back to top