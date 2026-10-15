GGUF - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/gguf/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fgguf%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fgguf%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/gguf.md "Edit this page")

# GGUF[¶](https://docs.vllm.ai/en/latest/features/quantization/gguf/#gguf "Permanent link")

Warning

Please note that GGUF support in vLLM is highly experimental and under-optimized at the moment, it might be incompatible with other features. Currently, you can use GGUF as a way to reduce memory footprint. If you encounter any issues, please report them to the vLLM team.

Note

GGUF support has migrated to OOT [vllm-gguf-plugin](https://github.com/vllm-project/vllm-gguf-plugin). Make sure you have GGUF plugin installed before serving a GGUF model.

Before serving a GGUF model, make sure to install the [vllm-gguf-plugin](https://github.com/vllm-project/vllm-gguf-plugin):

`[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-0-1)uv pip install vllm-gguf-plugin`

To run a GGUF model with vLLM, you can use the `repo_id:quant_type` format to load directly from HuggingFace. For example, to load a Q4\_K\_M quantized model from [unsloth/Qwen3-0.6B-GGUF](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF):

`[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-1-1)# We recommend using the tokenizer from base model to avoid long-time and buggy tokenizer conversion. [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-1-2)vllm serve unsloth/Qwen3-0.6B-GGUF:Q4_K_M --tokenizer Qwen/Qwen3-0.6B`

You can also add `--tensor-parallel-size 2` to enable tensor parallelism inference with 2 GPUs:

`[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-2-1)vllm serve unsloth/Qwen3-0.6B-GGUF:Q4_K_M \    [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-2-2)   --tokenizer Qwen/Qwen3-0.6B \   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-2-3)   --tensor-parallel-size 2`

Alternatively, you can download and use a local GGUF file:

`[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-3-1)wget https://huggingface.co/unsloth/Qwen3-0.6B-GGUF/resolve/main/Qwen3-0.6B-Q4_K_M.gguf [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-3-2)vllm serve ./Qwen3-0.6B-Q4_K_M.gguf --tokenizer Qwen/Qwen3-0.6B`

Warning

We recommend using the tokenizer from base model instead of GGUF model. Because the tokenizer conversion from GGUF is time-consuming and unstable, especially for some models with large vocab size.

GGUF assumes that HuggingFace can convert the metadata to a config file. In case HuggingFace doesn't support your model you can manually create a config and pass it as hf-config-path

`[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-4-1)# If your model is not supported by HuggingFace you can manually provide a HuggingFace compatible config path [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-4-2)vllm serve unsloth/Qwen3-0.6B-GGUF:Q4_K_M \    [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-4-3)   --tokenizer Qwen/Qwen3-0.6B \   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-4-4)   --hf-config-path Qwen/Qwen3-0.6B`

You can also use the GGUF model directly through the LLM entrypoint:

Code

`[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-1)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-2)[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-3)# In this script, we demonstrate how to pass input to the chat method: [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-4)conversation = [    [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-5)   {      [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-6)      "role": "system",      [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-7)      "content": "You are a helpful assistant",   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-8)   },   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-9)   {      [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-10)      "role": "user",      [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-11)      "content": "Hello",   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-12)   },   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-13)   {      [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-14)      "role": "assistant",      [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-15)      "content": "Hello! How can I assist you today?",   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-16)   },   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-17)   {      [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-18)      "role": "user",      [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-19)      "content": "Write an essay about the importance of higher education.",   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-20)   }, [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-21)] [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-22)[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-23)# Create a sampling params object. [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-24)sampling_params = SamplingParams(temperature=0.8, top_p=0.95) [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-25)[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-26)# Create an LLM using repo_id:quant_type format. [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-27)llm = LLM(    [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-28)   model="unsloth/Qwen3-0.6B-GGUF:Q4_K_M",   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-29)   tokenizer="Qwen/Qwen3-0.6B", [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-30)) [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-31)# Generate texts from the prompts. The output is a list of RequestOutput objects [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-32)# that contain the prompt, generated text, and other information. [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-33)outputs = llm.chat(conversation, sampling_params) [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-34)[](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-35)# Print the outputs. [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-36)for output in outputs:    [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-37)   prompt = output.prompt   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-38)   generated_text = output.outputs[0].text   [](https://docs.vllm.ai/en/latest/features/quantization/gguf/#__codelineno-5-39)   print(f"Prompt: {prompt!r}, Generated text: {generated_text!r}")`

June 12, 2026

Back to top