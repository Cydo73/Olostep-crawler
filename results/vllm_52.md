LLM Compressor - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/llm_compressor/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fllm_compressor%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fllm_compressor%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/llm_compressor/README.md "Edit this page")

# LLM Compressor[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/#llm-compressor "Permanent link")

[LLM Compressor](https://docs.vllm.ai/projects/llm-compressor/en/latest/) is a library for optimizing models for deployment with vLLM. It provides a comprehensive set of quantization algorithms, including support for techniques such as FP4, FP8, INT8, and INT4 quantization.

## Why use LLM Compressor?[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/#why-use-llm-compressor "Permanent link")

Modern LLMs often contain billions of parameters stored in 16-bit or 32-bit floating point, requiring substantial GPU memory and limiting deployment options. Quantization lowers memory requirements while maintaining inference output quality by reducing the precision of model weights and activations to smaller data types.

LLM Compressor provides the following benefits:

*   **Reduced memory footprint**: Run larger models on smaller GPUs.
*   **Lower inference costs**: Serve more concurrent users per GPU, directly reducing the cost per query in production deployments.
*   **Faster inference**: Smaller data types mean less memory bandwidth consumed, which often translates to higher throughput, especially for memory-bound workloads.

LLM Compressor handles the complexity of quantization, calibration, and format conversion, producing models ready for immediate use with vLLM.

## Key features[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/#key-features "Permanent link")

*   **Multiple Quantization Algorithms**: Support for AWQ, GPTQ, AutoRound, and Round-to-Nearest. Also includes support for QuIP and SpinQuant-style transforms as well as KV cache and attention quantization.
*   **Multiple Quantization Methods**: Support for FP8, INT8, INT4, NVFP4, MXFP4, and mixed-precision quantization
*   **One-Shot Quantization**: Quantize models quickly with minimal calibration data
*   **vLLM Integration**: Seamlessly deploy quantized models with vLLM using the compressed-tensors format
*   **Hugging Face Compatibility**: Works with models from the Hugging Face Hub

## Resources[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/#resources "Permanent link")

*   [LLM Compressor examples](https://github.com/vllm-project/llm-compressor/tree/main/examples)
*   [GitHub Repository](https://github.com/vllm-project/llm-compressor)

January 29, 2026

Back to top