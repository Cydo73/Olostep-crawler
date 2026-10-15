BitsAndBytes - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/bnb/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fbnb%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fbnb%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/bnb.md "Edit this page")

BitsAndBytes[¶](https://docs.vllm.ai/en/latest/features/quantization/bnb/#bitsandbytes "Permanent link")
========================================================================================================

vLLM now supports [BitsAndBytes](https://github.com/TimDettmers/bitsandbytes) for more efficient model inference. BitsAndBytes quantizes models to reduce memory usage and enhance performance without significantly sacrificing accuracy. Compared to other quantization methods, BitsAndBytes eliminates the need for calibrating the quantized model with input data.

BitsAndBytes support is provided by the out-of-tree [`vllm-bnb-plugin`](https://github.com/vllm-project/vllm-bnb-plugin). Install the plugin before using BitsAndBytes with vLLM:

`[](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-0-1)uv pip install vllm-bnb-plugin`

vLLM reads the model's config file and supports both in-flight quantization and pre-quantized checkpoint.

You can find bitsandbytes quantized models on [Hugging Face](https://huggingface.co/models?search=bitsandbytes). And usually, these repositories have a config.json file that includes a quantization\_config section.

Read quantized checkpoint[¶](https://docs.vllm.ai/en/latest/features/quantization/bnb/#read-quantized-checkpoint "Permanent link")
----------------------------------------------------------------------------------------------------------------------------------

For pre-quantized checkpoints, vLLM will try to infer the quantization method from the config file, so you don't need to explicitly specify the quantization argument.

`[](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-2)import torch [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-3)# unsloth/tinyllama-bnb-4bit is a pre-quantized checkpoint. [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-4)model_id = "unsloth/tinyllama-bnb-4bit" [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-5)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-6)    model=model_id,    [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-7)    dtype=torch.bfloat16,    [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-8)    trust_remote_code=True, [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-1-9))`

Inflight quantization: load as 4bit quantization[¶](https://docs.vllm.ai/en/latest/features/quantization/bnb/#inflight-quantization-load-as-4bit-quantization "Permanent link")
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

For inflight 4bit quantization with BitsAndBytes, you need to explicitly specify the quantization argument.

`[](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-2)import torch [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-3)model_id = "huggyllama/llama-7b" [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-4)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-5)    model=model_id,    [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-6)    dtype=torch.bfloat16,    [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-7)    trust_remote_code=True,    [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-8)    quantization="bitsandbytes", [](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-2-9))`

OpenAI Compatible Server[¶](https://docs.vllm.ai/en/latest/features/quantization/bnb/#openai-compatible-server "Permanent link")
--------------------------------------------------------------------------------------------------------------------------------

Append the following to your model arguments for 4bit inflight quantization:

`[](https://docs.vllm.ai/en/latest/features/quantization/bnb/#__codelineno-3-1)--quantization bitsandbytes`

August 9, 2026

Back to top