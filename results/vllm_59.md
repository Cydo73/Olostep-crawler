GPTQModel - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/gptqmodel/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fgptqmodel%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fgptqmodel%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/gptqmodel.md "Edit this page")

# GPTQModel[¶](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#gptqmodel "Permanent link")

To create a new 4-bit or 8-bit GPTQ quantized model, you can leverage [GPTQModel](https://github.com/ModelCloud/GPTQModel) from ModelCloud.AI.

Quantization reduces the model's precision from BF16/FP16 (16-bits) to INT4 (4-bits) or INT8 (8-bits) which significantly reduces the total model memory footprint while at-the-same-time increasing inference performance.

Compatible GPTQModel quantized models can leverage the `Marlin` and `Machete` vLLM custom kernels to maximize batching transactions-per-second `tps` and token-latency performance for both Ampere (A100+) and Hopper (H100+) Nvidia GPUs. These two kernels are highly optimized by vLLM and NeuralMagic (now part of Redhat) to allow world-class inference performance of quantized GPTQ models.

GPTQModel is one of the few quantization toolkits in the world that allows `Dynamic` per-module quantization where different layers and/or modules within a llm model can be further optimized with custom quantization parameters. `Dynamic` quantization is fully integrated into vLLM and backed up by support from the ModelCloud.AI team. Please refer to [GPTQModel readme](https://github.com/ModelCloud/GPTQModel?tab=readme-ov-file#dynamic-quantization-per-module-quantizeconfig-override) for more details on this and other advanced features.

## Installation[¶](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#installation "Permanent link")

You can quantize your own models by installing [GPTQModel](https://github.com/ModelCloud/GPTQModel) or picking one of the [5000+ models on Huggingface](https://huggingface.co/models?search=gptq).

`[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-0-1)pip install -U gptqmodel --no-build-isolation -v`

## Quantizing a model[¶](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#quantizing-a-model "Permanent link")

After installing GPTQModel, you are ready to quantize a model. Please refer to the [GPTQModel readme](https://github.com/ModelCloud/GPTQModel/?tab=readme-ov-file#quantization) for further details.

Here is an example of how to quantize `meta-llama/Llama-3.2-1B-Instruct`:

Code

``[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-1)from datasets import load_dataset [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-2)from gptqmodel import GPTQModel, QuantizeConfig [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-3)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-4)model_id = "meta-llama/Llama-3.2-1B-Instruct" [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-5)quant_path = "Llama-3.2-1B-Instruct-gptqmodel-4bit" [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-6)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-7)calibration_dataset = load_dataset(     [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-8)    "allenai/c4",    [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-9)    data_files="en/c4-train.00001-of-01024.json.gz",    [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-10)    split="train", [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-11)).select(range(1024))["text"] [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-12)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-13)quant_config = QuantizeConfig(bits=4, group_size=128) [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-14)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-15)model = GPTQModel.load(model_id, quant_config) [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-16)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-17)# increase `batch_size` to match gpu/vram specs to speed up quantization [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-18)model.quantize(calibration_dataset, batch_size=2) [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-19)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-1-20)model.save(quant_path)``

## Running a quantized model with vLLM[¶](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#running-a-quantized-model-with-vllm "Permanent link")

To run a GPTQModel quantized model with vLLM, you can use [DeepSeek-R1-Distill-Qwen-7B-gptqmodel-4bit-vortex-v2](https://huggingface.co/ModelCloud/DeepSeek-R1-Distill-Qwen-7B-gptqmodel-4bit-vortex-v2) with the following command:

`[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-2-1)python examples/deployment/llm_engine_example.py \     [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-2-2)    --model ModelCloud/DeepSeek-R1-Distill-Qwen-7B-gptqmodel-4bit-vortex-v2`

## Using GPTQModel with vLLM's Python API[¶](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#using-gptqmodel-with-vllms-python-api "Permanent link")

GPTQModel quantized models are also supported directly through the LLM entrypoint:

Code

`[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-1)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-2)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-3)# Sample prompts. [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-4)prompts = [     [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-5)    "Hello, my name is",    [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-6)    "The president of the United States is",    [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-7)    "The capital of France is",    [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-8)    "The future of AI is", [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-9)] [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-10)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-11)# Create a sampling params object. [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-12)sampling_params = SamplingParams(temperature=0.6, top_p=0.9) [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-13)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-14)# Create an LLM. [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-15)llm = LLM(model="ModelCloud/DeepSeek-R1-Distill-Qwen-7B-gptqmodel-4bit-vortex-v2") [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-16)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-17)# Generate texts from the prompts. The output is a list of RequestOutput objects [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-18)# that contain the prompt, generated text, and other information. [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-19)outputs = llm.generate(prompts, sampling_params) [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-20)[](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-21)# Print the outputs. [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-22)print("-"*50) [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-23)for output in outputs:     [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-24)    prompt = output.prompt    [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-25)    generated_text = output.outputs[0].text    [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-26)    print(f"Prompt: {prompt!r}\nGenerated text: {generated_text!r}")    [](https://docs.vllm.ai/en/latest/features/quantization/gptqmodel/#__codelineno-3-27)    print("-"*50)`

June 23, 2026

Back to top