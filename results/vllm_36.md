FP8 W8A8 - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/llm_compressor/fp8/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fllm_compressor%2Ffp8%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fllm_compressor%2Ffp8%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/llm_compressor/fp8.md "Edit this page")

# FP8 W8A8[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#fp8-w8a8 "Permanent link")

vLLM supports FP8 (8-bit floating point) weight and activation quantization using hardware acceleration on GPUs such as Nvidia H100 and AMD MI300x. Ada Lovelace, Hopper, and Blackwell GPUs are supported for W8A8. Turing/Ampere GPUs are supported for W8A16 (weight-only FP8) utilizing Marlin kernels. Quantization of models with FP8 allows for a 2x reduction in model memory requirements and up to a 1.6x improvement in throughput with minimal impact on accuracy.

Please visit the HF collection of [quantized FP8 checkpoints of popular LLMs ready to use with vLLM](https://huggingface.co/collections/neuralmagic/fp8-llms-for-vllm-666742ed2b78b7ac8df13127).

The FP8 types typically supported in hardware have two distinct representations, each useful in different scenarios:

*   **E4M3**: Consists of 1 sign bit, 4 exponent bits, and 3 bits of mantissa. It can store values up to +/-448 and `nan`.
*   **E5M2**: Consists of 1 sign bit, 5 exponent bits, and 2 bits of mantissa. It can store values up to +/-57344, +/- `inf`, and `nan`. The tradeoff for the increased dynamic range is lower precision of the stored values.

Note

FP8 computation is supported on NVIDIA GPUs with compute capability >= 8.9 (Ada Lovelace, Hopper, Blackwell). FP8 models will run on compute capability >= 7.5 (Turing) as weight-only W8A16, utilizing FP8 Marlin.

GEMM kernel selection

vLLM picks an FP8 GEMM kernel automatically at load time and logs a `Selected <kernel> for <module>` line at startup. For block-quantized checkpoints on CUDA it tries, in order: a FlashInfer/DeepGEMM hybrid (Hopper only), DeepGEMM, CUTLASS, Marlin, Triton, Humming, then a PyTorch fallback. GPUs without native FP8 support (e.g. Turing/Ampere) land on weight-only (W8A16) Marlin.

If inference hangs with no error, try `VLLM_USE_DEEP_GEMM=0` or `--linear-backend cutlass`.

`--linear-backend` only affects quantized linear layers; MoE experts use the separate `--moe-backend`. An explicit backend that is not supported on your hardware raises an error rather than falling back. The full list is documented under [`KernelConfig`](https://docs.vllm.ai/en/latest/cli/serve/#kernelconfig) in the CLI reference and shown by `vllm serve --help=KernelConfig`.

## Installation[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#installation "Permanent link")

To produce performant FP8 quantized models with vLLM, you'll need to install the [llm-compressor](https://github.com/vllm-project/llm-compressor/) library:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-0-1)(venv-llm-compressor) pip install llmcompressor`

Additionally, install `vllm` and `lm-evaluation-harness` for evaluation:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-1-1)(venv-vllm) pip install vllm "lm-eval[api]>=0.4.12"`

Please use separate environments for vLLM and llm-compressor as they might not work together.

## Quantization Process[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#quantization-process "Permanent link")

The quantization process involves three main steps:

1.  Loading the model
2.  Applying quantization
3.  Evaluating accuracy in vLLM

### 1\. Loading the Model[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#1-loading-the-model "Permanent link")

Load your model and tokenizer using the standard `transformers` AutoModel classes:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-1)from transformers import AutoTokenizer, AutoModelForCausalLM [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-2)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-3)MODEL_ID = "meta-llama/Meta-Llama-3-8B-Instruct" [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-4)model = AutoModelForCausalLM.from_pretrained(     [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-5)    MODEL_ID,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-6)    device_map="auto",    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-7)    dtype="auto", [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-8)) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-2-9)tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)`

### 2\. Applying Quantization[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#2-applying-quantization "Permanent link")

For FP8 quantization, we can recover accuracy with simple RTN quantization. We recommend targeting all `Linear` layers using the `FP8_DYNAMIC` scheme, which uses:

*   Static, per-channel quantization on the weights
*   Dynamic, per-token quantization on the activations

Since simple RTN does not require data for weight quantization and the activations are quantized dynamically, we do not need any calibration data for this quantization flow.

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-1)from llmcompressor import oneshot [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-2)from llmcompressor.modifiers.quantization import QuantizationModifier [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-3)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-4)# Configure the simple PTQ quantization [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-5)recipe = QuantizationModifier(     [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-6)    targets="Linear",    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-7)    scheme="FP8_DYNAMIC",    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-8)    ignore=["lm_head"], [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-9)) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-10)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-11)# Apply the quantization algorithm. [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-12)oneshot(model=model, recipe=recipe) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-13)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-14)# Save the model: Meta-Llama-3-8B-Instruct-FP8-Dynamic [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-15)SAVE_DIR = MODEL_ID.split("/")[1] + "-FP8-Dynamic" [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-16)model.save_pretrained(SAVE_DIR) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-3-17)tokenizer.save_pretrained(SAVE_DIR)`

### 3\. Evaluating Accuracy[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#3-evaluating-accuracy "Permanent link")

Load and run the model in `vllm`:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-4-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-4-2)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-4-3)llm = LLM("./Meta-Llama-3-8B-Instruct-FP8-Dynamic") [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-4-4)result = llm.generate("Hello my name is") [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-4-5)print(result[0].outputs[0].text)`

Evaluate accuracy with `lm_eval` (for example on 250 samples of `gsm8k`):

Note

Quantized models can be sensitive to the presence of the `bos` token. `lm_eval` does not add a `bos` token by default, so make sure to include the `add_bos_token=True` argument when running your evaluations.

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-5-1)MODEL=$PWD/Meta-Llama-3-8B-Instruct-FP8-Dynamic [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-5-2)lm_eval \   [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-5-3)  --model vllm \  [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-5-4)  --model_args pretrained=$MODEL,add_bos_token=True \  [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-5-5)  --tasks gsm8k  --num_fewshot 5 --batch_size auto --limit 250`

Here's an example of the resulting scores:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-6-1)|Tasks|Version|     Filter     |n-shot|  Metric   |   |Value|   |Stderr| [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-6-2)| --- |------:| -------------- |-----:| --------- | - |----:| - |-----:| [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-6-3)|gsm8k|      3|flexible-extract|     5|exact_match|↑  |0.768|±  |0.0268| [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-6-4)|     |       |strict-match    |     5|exact_match|↑  |0.768|±  |0.0268|`

## Troubleshooting and Support[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#troubleshooting-and-support "Permanent link")

If you encounter any issues or have feature requests, please open an issue on the [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor/issues) GitHub repository.

## Online Dynamic Quantization[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#online-dynamic-quantization "Permanent link")

Dynamic quantization of an original precision BF16/FP16 model to FP8 can be achieved with vLLM without any calibration data required. You can enable the feature by specifying `--quantization="fp8_per_tensor"` in the command line or setting `quantization="fp8_per_tensor"` in the LLM constructor.

In this mode, all Linear modules (except for the final `lm_head`) have their weights quantized down to FP8\_E4M3 precision with a per-tensor scale. Activations have their minimum and maximum values calculated during each forward pass to provide a dynamic per-tensor scale for high accuracy. As a result, latency improvements are limited in this mode.

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-7-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-7-2)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-7-3)llm = LLM("facebook/opt-125m", quantization="fp8_per_tensor") [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-7-4)# INFO 06-10 17:55:42 model_runner.py:157] Loading model weights took 0.1550 GB [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-7-5)result = llm.generate("Hello, my name is") [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/fp8/#__codelineno-7-6)print(result[0].outputs[0].text)`

September 24, 2026

Back to top