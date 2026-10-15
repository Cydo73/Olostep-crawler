Intel Quantization Support - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/inc/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Finc%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Finc%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/inc.md "Edit this page")

# Intel Quantization Support[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#intel-quantization-support "Permanent link")

[AutoRound](https://github.com/intel/auto-round) is Intel’s advanced quantization algorithm designed for large language models(LLMs). It produces highly efficient **INT2, INT3, INT4, INT8, MXFP8, MXFP4, NVFP4**, and **GGUF** quantized models, balancing accuracy and inference performance. AutoRound is also part of the [Intel® Neural Compressor](https://github.com/intel/neural-compressor). For a deeper introduction, see the [AutoRound step-by-step guide](https://github.com/intel/auto-round/blob/main/docs/step_by_step.md).

## Key Features[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#key-features "Permanent link")

✅ Superior Accuracy Delivers strong performance even at 2–3 bits [example models](https://huggingface.co/collections/OPEA/2-3-bits)

✅ Fast Mixed `Bits`/`Dtypes` Scheme Generation Automatically configure in minutes

✅ Support for exporting **AutoRound, AutoAWQ, AutoGPTQ, and GGUF** formats

✅ **10+ vision-language models (VLMs)** are supported

✅ **Per-layer mixed-bit quantization** for fine-grained control

✅ **RTN (Round-To-Nearest) mode** for quick quantization with slight accuracy loss

✅ **Multiple quantization recipes**: best, base, and light

✅ Advanced utilities such as immediate packing and support for **10+ backends**

## Supported Recipes on Intel Platforms[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#supported-recipes-on-intel-platforms "Permanent link")

On Intel platforms, AutoRound recipes are being enabled progressively by format and hardware. Currently, vLLM supports:

*   **`W4A16`**: weight-only, 4-bit weights with 16-bit activations
*   **`W8A16`**: weight-only, 8-bit weights with 16-bit activations

Additional recipes and formats will be supported in future releases.

## Quantizing a Model[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#quantizing-a-model "Permanent link")

### Installation[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#installation "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-0-1)uv pip install auto-round`

### Quantize with CLI[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#quantize-with-cli "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-1-1)auto-round \     [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-1-2)    --model Qwen/Qwen3-0.6B \    [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-1-3)    --scheme W4A16 \    [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-1-4)    --format auto_round \    [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-1-5)    --output_dir ./tmp_autoround`

### Quantize with Python API[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#quantize-with-python-api "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-1)from transformers import AutoModelForCausalLM, AutoTokenizer [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-2)from auto_round import AutoRound [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-3)[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-4)model_name = "Qwen/Qwen3-0.6B" [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-5)autoround = AutoRound(model_name, scheme="W4A16") [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-6)[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-7)# the best accuracy, 4-5X slower, low_gpu_mem_usage could save ~20G but ~30% slower [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-8)# autoround = AutoRound(model, tokenizer, nsamples=512, iters=1000, low_gpu_mem_usage=True, bits=bits, group_size=group_size, sym=sym) [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-9)[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-10)# 2-3X speedup, slight accuracy drop at W4G128 [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-11)# autoround = AutoRound(model, tokenizer, nsamples=128, iters=50, lr=5e-3, bits=bits, group_size=group_size, sym=sym ) [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-12)[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-13)output_dir = "./tmp_autoround" [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-14)# format= 'auto_round'(default), 'auto_gptq', 'auto_awq' [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-2-15)autoround.quantize_and_save(output_dir, format="auto_round")`

## Deploying AutoRound Quantized Models in vLLM[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#deploying-autoround-quantized-models-in-vllm "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-3-1)vllm serve Intel/DeepSeek-R1-0528-Qwen3-8B-int4-AutoRound \     [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-3-2)    --gpu-memory-utilization 0.8 \    [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-3-3)    --max-model-len 4096`

## Evaluating the Quantized Model with vLLM[¶](https://docs.vllm.ai/en/latest/features/quantization/inc/#evaluating-the-quantized-model-with-vllm "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-4-1)lm_eval --model vllm \   [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-4-2)  --model_args pretrained="Intel/DeepSeek-R1-0528-Qwen3-8B-int4-AutoRound,max_model_len=8192,max_num_batched_tokens=32768,max_num_seqs=128,gpu_memory_utilization=0.8,dtype=bfloat16,max_gen_toks=2048" \  [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-4-3)  --tasks gsm8k \  [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-4-4)  --num_fewshot 5 \  [](https://docs.vllm.ai/en/latest/features/quantization/inc/#__codelineno-4-5)  --batch_size 128`

July 6, 2026

Back to top