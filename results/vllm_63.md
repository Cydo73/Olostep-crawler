INT8 W4A8 - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/llm_compressor/int8_w4a8/) to view docs for the latest stable release.

*   [Examples](https://docs.vllm.ai/en/examples/)
    
*    Basic
*    Deployment
*    Disaggregated
*    Features
*    Generate
*    Observability
*    Pooling
*    Ray Serving
*    Reasoning
*    RL
*    Scale Out
*    Speech To Text
*    Tool Calling
*    General
*    Inference and Serving
*   [Context Parallel Deployment](https://docs.vllm.ai/en/serving/context_parallel_deployment/)
*   [Data Parallel Deployment](https://docs.vllm.ai/en/serving/data_parallel_deployment/)
*   [Troubleshooting distributed deployments](https://docs.vllm.ai/en/serving/distributed_troubleshooting/)
*   [Expert Parallel Deployment](https://docs.vllm.ai/en/serving/expert_parallel_deployment/)
*   [Parallelism and Scaling](https://docs.vllm.ai/en/serving/parallelism_scaling/)
*    Integrations
*    Deployment
*    Integrations
*    Training
*   [Configuration](https://docs.vllm.ai/en/configuration/)
    
*    Models
*   [Structured Decisions Models](https://docs.vllm.ai/en/models/structured_decisions_models/)
*    Extensions
*    Hardware Supported Models
*   [Features](https://docs.vllm.ai/en/latest/)
    
*   [Best Practices](#best-practices)
*   [Troubleshooting and Support](#troubleshooting-and-support)
*   [INT8 W8A8](https://docs.vllm.ai/en/latest/features/quantization/int8_w8a8/)
*   [Speculative Decoding](https://docs.vllm.ai/en/latest/speculative_decoding/)
    
*   [Developer Guide](https://docs.vllm.ai/en/contributing/)
    
*   [Model Implementation](https://docs.vllm.ai/en/contributing/model/)
    
*    CI
*    Design Documents
*   [Architecture Overview](https://docs.vllm.ai/en/design/arch_overview/)
*   [Attention Backend Feature Support](https://docs.vllm.ai/en/design/attention_backends/)
*   [CUDA Graphs](https://docs.vllm.ai/en/design/cuda_graphs/)
*   [Vision Encoder (ViT) CUDA Graphs](https://docs.vllm.ai/en/design/cuda_graphs_multimodal/)
*   [CustomOp](https://docs.vllm.ai/en/design/custom_op/)
*   [Dual Batch Overlap](https://docs.vllm.ai/en/design/dbo/)
*   [How to debug the vLLM-torch.compile integration](https://docs.vllm.ai/en/design/debug_vllm_compile/)
*   [Expert substitution (MoNE)](https://docs.vllm.ai/en/design/expert_substitution/)
*   [Fused MoE Modular Kernel](https://docs.vllm.ai/en/design/fused_moe_modular_kernel/)
*   [Fusion torch.compile passes](https://docs.vllm.ai/en/design/fusions/)
*   [HiSparse local KV offload architecture](https://docs.vllm.ai/en/design/hisparse/)
*   [Integration with Hugging Face](https://docs.vllm.ai/en/design/huggingface_integration/)
*   [Hybrid KV Cache Manager](https://docs.vllm.ai/en/design/hybrid_kv_cache_manager/)
*   [Logits Processors](https://docs.vllm.ai/en/design/logits_processors/)
*   [Metrics](https://docs.vllm.ai/en/design/metrics/)
*   [Multi-Modal Data Processing](https://docs.vllm.ai/en/design/mm_processing/)
*   [Model Runner V2 Design Document](https://docs.vllm.ai/en/design/model_runner_v2/)
*   [Fused MoE Kernel Features](https://docs.vllm.ai/en/design/moe_kernel_features/)
*   [Python Multiprocessing](https://docs.vllm.ai/en/design/multiprocessing/)
*   [NIXL KV Cache Lease Renewal](https://docs.vllm.ai/en/design/nixl_kv_cache_lease/)
*   [NIXL push-mode KV transfer](https://docs.vllm.ai/en/design/nixl_kv_push_connector/)
*   [Optimization Levels](https://docs.vllm.ai/en/design/optimization_levels/)
*   [Paged Attention](https://docs.vllm.ai/en/design/paged_attention/)
*   [Automatic Prefix Caching](https://docs.vllm.ai/en/design/prefix_caching/)
*   [Zero-Copy Shared-Memory Tensor Arena for MessageQueue](https://docs.vllm.ai/en/design/shm_tensor_arena/)
*   [torch.compile integration](https://docs.vllm.ai/en/design/torch_compile/)
*   [torch.compile with Multimodal Encoders](https://docs.vllm.ai/en/design/torch_compile_multimodal/)
*   [vLLM IR: Functional Intermediate Representation](https://docs.vllm.ai/en/design/vllm_ir/)
*   [Benchmarking](https://docs.vllm.ai/en/benchmarking/)
    
*   [API Reference](https://docs.vllm.ai/en/api/)
*   [CLI Reference](https://docs.vllm.ai/en/cli/)
    
*   [launch](https://docs.vllm.ai/en/cli/launch/)
    
*    Community
*   [Blog](https://blog.vllm.ai)
*   [Forum](https://discuss.vllm.ai)
*   [Slack](https://slack.vllm.ai)

*   [Best Practices](#best-practices)
*   [Troubleshooting and Support](#troubleshooting-and-support)

[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/llm_compressor/int8_w4a8.md "Edit this page")

# INT8 W4A8[¶](#int8-w4a8 "Permanent link")

vLLM supports quantizing weights to INT4 and activations to INT8 for memory savings and inference acceleration. This quantization method is particularly useful for reducing model size while maintaining good performance.

## Prerequisites[¶](#prerequisites "Permanent link")

To use INT8 W4A8 quantization with vLLM, you'll need to install the [llm-compressor](https://github.com/vllm-project/llm-compressor/) library.

`[](#__codelineno-0-1)(venv-llm-compressor) pip install llmcompressor`

Additionally, install `vllm` and `lm-evaluation-harness` for evaluation:

`[](#__codelineno-1-1)(venv-vllm) pip install vllm "lm-eval[api]>=0.4.12"`

Please use separate environments for vLLM and llm-compressor as they might not work together.

## Quantization Process[¶](#quantization-process "Permanent link")

The quantization process involves four main steps:

1.  Loading the model
2.  Preparing calibration data
3.  Applying quantization
4.  Evaluating accuracy in vLLM

### 1\. Loading the Model[¶](#1-loading-the-model "Permanent link")

Load your model and tokenizer using the standard `transformers` AutoModel classes:

`[](#__codelineno-2-1)from transformers import AutoTokenizer, AutoModelForCausalLM [](#__codelineno-2-2)[](#__codelineno-2-3)MODEL_ID = "meta-llama/Meta-Llama-3-8B-Instruct" [](#__codelineno-2-4)model = AutoModelForCausalLM.from_pretrained(     [](#__codelineno-2-5)    MODEL_ID,    [](#__codelineno-2-6)    dtype="auto", [](#__codelineno-2-7)) [](#__codelineno-2-8)tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)`

### 2\. Preparing Calibration Data[¶](#2-preparing-calibration-data "Permanent link")

When quantizing activations to INT8 and weights to INT4, you need sample data to estimate the activation scales. It's best to use calibration data that closely matches your deployment data. For a general-purpose instruction-tuned model, you can use a dataset like `ultrachat`:

`[](#__codelineno-3-1)from datasets import load_dataset [](#__codelineno-3-2)[](#__codelineno-3-3)NUM_CALIBRATION_SAMPLES = 512 [](#__codelineno-3-4)MAX_SEQUENCE_LENGTH = 2048 [](#__codelineno-3-5)[](#__codelineno-3-6)# Load and preprocess the dataset [](#__codelineno-3-7)ds = load_dataset("HuggingFaceH4/ultrachat_200k", split="train_sft") [](#__codelineno-3-8)ds = ds.shuffle(seed=42).select(range(NUM_CALIBRATION_SAMPLES)) [](#__codelineno-3-9)[](#__codelineno-3-10)def preprocess(example):     [](#__codelineno-3-11)    return {"text": tokenizer.apply_chat_template(example["messages"], tokenize=False)} [](#__codelineno-3-12)ds = ds.map(preprocess) [](#__codelineno-3-13)[](#__codelineno-3-14)def tokenize(sample):     [](#__codelineno-3-15)    return tokenizer(sample["text"], padding=False, max_length=MAX_SEQUENCE_LENGTH, truncation=True, add_special_tokens=False) [](#__codelineno-3-16)ds = ds.map(tokenize, remove_columns=ds.column_names)`

### 3\. Applying Quantization[¶](#3-applying-quantization "Permanent link")

Now, apply the quantization algorithms.

The following recipes create W4A8 models (int4 weights, int8 activations). On Arm® CPUs, this is accelerated through [KleidiAI](https://github.com/ARM-software/kleidiai).

Use groupwise for best accuracy, and channelwise for best inference performance.

GroupwiseChannelwise

`[](#__codelineno-4-1)from llmcompressor import oneshot [](#__codelineno-4-2)from llmcompressor.modifiers.quantization import GPTQModifier [](#__codelineno-4-3)[](#__codelineno-4-4)# Configure the quantization algorithms [](#__codelineno-4-5)recipe = [     [](#__codelineno-4-6)    GPTQModifier(        [](#__codelineno-4-7)        targets="Linear",        [](#__codelineno-4-8)        scheme="W4A8",        [](#__codelineno-4-9)        ignore=["lm_head"],        [](#__codelineno-4-10)        dampening_frac=0.01    [](#__codelineno-4-11)    ), [](#__codelineno-4-12)] [](#__codelineno-4-13)[](#__codelineno-4-14)# Apply quantization [](#__codelineno-4-15)oneshot(     [](#__codelineno-4-16)    model=model,    [](#__codelineno-4-17)    dataset=ds,    [](#__codelineno-4-18)    recipe=recipe,    [](#__codelineno-4-19)    max_seq_length=MAX_SEQUENCE_LENGTH,    [](#__codelineno-4-20)    num_calibration_samples=NUM_CALIBRATION_SAMPLES, [](#__codelineno-4-21)) [](#__codelineno-4-22)[](#__codelineno-4-23)# Save the compressed model: Meta-Llama-3-8B-Instruct-W4A8-G128-Dynamic-Per-Token [](#__codelineno-4-24)SAVE_DIR = MODEL_ID.split("/")[1] + "-W4A8-G128-Dynamic-Per-Token" [](#__codelineno-4-25)model.save_pretrained(SAVE_DIR, save_compressed=True) [](#__codelineno-4-26)tokenizer.save_pretrained(SAVE_DIR)`

`[](#__codelineno-5-1)from llmcompressor import oneshot [](#__codelineno-5-2)from llmcompressor.modifiers.quantization import GPTQModifier [](#__codelineno-5-3)from compressed_tensors.quantization import QuantizationStrategy, QuantizationType [](#__codelineno-5-4)[](#__codelineno-5-5)scheme = {     [](#__codelineno-5-6)    "targets": ["Linear"],    [](#__codelineno-5-7)    "weights": {        [](#__codelineno-5-8)        "num_bits": 4,        [](#__codelineno-5-9)        "type": QuantizationType.INT,        [](#__codelineno-5-10)        "strategy": QuantizationStrategy.CHANNEL,        [](#__codelineno-5-11)        "symmetric": True,        [](#__codelineno-5-12)        "dynamic": False,        [](#__codelineno-5-13)        "group_size": None,    [](#__codelineno-5-14)    },    [](#__codelineno-5-15)    "input_activations": {        [](#__codelineno-5-16)        "num_bits": 8,        [](#__codelineno-5-17)        "type": QuantizationType.INT,        [](#__codelineno-5-18)        "strategy": QuantizationStrategy.TOKEN,        [](#__codelineno-5-19)        "dynamic": True,        [](#__codelineno-5-20)        "symmetric": False,        [](#__codelineno-5-21)        "observer": None,    [](#__codelineno-5-22)    },    [](#__codelineno-5-23)    "output_activations": None, [](#__codelineno-5-24)} [](#__codelineno-5-25)[](#__codelineno-5-26)recipe = [     [](#__codelineno-5-27)    GPTQModifier(        [](#__codelineno-5-28)        targets="Linear",        [](#__codelineno-5-29)        config_groups={"group_0": scheme},        [](#__codelineno-5-30)        ignore=["lm_head"],        [](#__codelineno-5-31)        dampening_frac=0.01,    [](#__codelineno-5-32)    ), [](#__codelineno-5-33)] [](#__codelineno-5-34)[](#__codelineno-5-35)oneshot(     [](#__codelineno-5-36)    model=model,    [](#__codelineno-5-37)    dataset=ds,    [](#__codelineno-5-38)    recipe=recipe,    [](#__codelineno-5-39)    max_seq_length=MAX_SEQUENCE_LENGTH,    [](#__codelineno-5-40)    num_calibration_samples=NUM_CALIBRATION_SAMPLES, [](#__codelineno-5-41)) [](#__codelineno-5-42)[](#__codelineno-5-43)# Save the compressed model: Meta-Llama-3-8B-Instruct-W4A8-Channelwise-Dynamic-Per-Token [](#__codelineno-5-44)SAVE_DIR = MODEL_ID.split("/")[1] + "-W4A8-Channelwise-Dynamic-Per-Token" [](#__codelineno-5-45)model.save_pretrained(SAVE_DIR, save_compressed=True) [](#__codelineno-5-46)tokenizer.save_pretrained(SAVE_DIR)`

### 4\. Evaluating Accuracy[¶](#4-evaluating-accuracy "Permanent link")

GroupwiseChannelwise

After quantization, you can load and run the model in vLLM:

`[](#__codelineno-6-1)from vllm import LLM [](#__codelineno-6-2)[](#__codelineno-6-3)llm = LLM("./Meta-Llama-3-8B-Instruct-W4A8-G128-Dynamic-Per-Token")`

To evaluate accuracy, you can use `lm_eval`:

`[](#__codelineno-7-1)lm_eval --model vllm \     [](#__codelineno-7-2)    --model_args pretrained="./Meta-Llama-3-8B-Instruct-W4A8-G128-Dynamic-Per-Token",add_bos_token=true \    [](#__codelineno-7-3)    --tasks gsm8k \    [](#__codelineno-7-4)    --num_fewshot 5 \    [](#__codelineno-7-5)    --limit 250 \    [](#__codelineno-7-6)    --batch_size 'auto'`

After quantization, you can load and run the model in vLLM:

`[](#__codelineno-8-1)from vllm import LLM [](#__codelineno-8-2)[](#__codelineno-8-3)llm = LLM("./Meta-Llama-3-8B-Instruct-W4A8-Channelwise-Dynamic-Per-Token")`

To evaluate accuracy, you can use `lm_eval`:

`[](#__codelineno-9-1)lm_eval --model vllm \     [](#__codelineno-9-2)    --model_args pretrained="./Meta-Llama-3-8B-Instruct-W4A8-Channelwise-Dynamic-Per-Token",add_bos_token=true \    [](#__codelineno-9-3)    --tasks gsm8k \    [](#__codelineno-9-4)    --num_fewshot 5 \    [](#__codelineno-9-5)    --limit 250 \    [](#__codelineno-9-6)    --batch_size 'auto'`

Note

Quantized models can be sensitive to the presence of the `bos` token. Make sure to include the `add_bos_token=True` argument when running evaluations.

## Best Practices[¶](#best-practices "Permanent link")

*   Start with 512 samples for calibration data (increase if accuracy drops)
*   Use a sequence length of 2048 as a starting point
*   Employ the chat template or instruction template that the model was trained with
*   If you've fine-tuned a model, consider using a sample of your training data for calibration

## Troubleshooting and Support[¶](#troubleshooting-and-support "Permanent link")

If you encounter any issues or have feature requests, please open an issue on the [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor/issues) GitHub repository.

June 4, 2026

Back to top