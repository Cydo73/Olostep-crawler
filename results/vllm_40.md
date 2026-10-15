TorchAO - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/torchao/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Ftorchao%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Ftorchao%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/torchao.md "Edit this page")

# TorchAO[¶](https://docs.vllm.ai/en/latest/features/quantization/torchao/#torchao "Permanent link")

TorchAO is an architecture optimization library for PyTorch, it provides high performance dtypes, optimization techniques and kernels for inference and training, featuring composability with native PyTorch features like torch.compile, FSDP etc.. Some benchmark numbers can be found [here](https://github.com/pytorch/ao/tree/main/torchao/quantization#benchmarks).

We recommend installing the latest torchao nightly with

`[](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-0-1)# Install the latest TorchAO nightly build [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-0-2)# Choose the CUDA version that matches your system (cu126, cu128, etc.) [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-0-3)pip install \     [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-0-4)    --pre torchao>=10.0.0 \    [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-0-5)    --index-url https://download.pytorch.org/whl/nightly/cu126`

## Quantizing HuggingFace Models[¶](https://docs.vllm.ai/en/latest/features/quantization/torchao/#quantizing-huggingface-models "Permanent link")

You can quantize your own huggingface model with torchao, e.g. [transformers](https://huggingface.co/docs/transformers/main/en/quantization/torchao) and [diffusers](https://huggingface.co/docs/diffusers/en/quantization/torchao), and save the checkpoint to huggingface hub like [this](https://huggingface.co/jerryzh168/llama3-8b-int8wo) with the following example code:

Code

`[](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-1)import torch [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-2)from transformers import TorchAoConfig, AutoModelForCausalLM, AutoTokenizer [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-3)from torchao.quantization import Int8WeightOnlyConfig [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-4)[](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-5)model_name = "meta-llama/Meta-Llama-3-8B" [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-6)quantization_config = TorchAoConfig(Int8WeightOnlyConfig()) [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-7)quantized_model = AutoModelForCausalLM.from_pretrained(     [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-8)    model_name,    [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-9)    dtype="auto",    [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-10)    device_map="auto",    [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-11)    quantization_config=quantization_config [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-12)) [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-13)tokenizer = AutoTokenizer.from_pretrained(model_name) [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-14)input_text = "What are we having for dinner?" [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-15)input_ids = tokenizer(input_text, return_tensors="pt").to("cuda") [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-16)[](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-17)hub_repo = # YOUR HUB REPO ID [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-18)tokenizer.push_to_hub(hub_repo) [](https://docs.vllm.ai/en/latest/features/quantization/torchao/#__codelineno-1-19)quantized_model.push_to_hub(hub_repo, safe_serialization=False)`

Alternatively, you can use the [TorchAO Quantization space](https://huggingface.co/spaces/medmekk/TorchAO_Quantization) for quantizing models with a simple UI.

October 15, 2025

Back to top