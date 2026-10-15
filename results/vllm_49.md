AMD Quark - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/quark/) to view docs for the latest stable release.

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
    
*   [Quark Quantization Script](#quark-quantization-script)
*   [Using OCP MX (MXFP4, MXFP6) models](#using-ocp-mx-mxfp4-mxfp6-models)
*   [Using Quark Quantized layerwise Auto Mixed Precision (AMP) Models](#using-quark-quantized-layerwise-auto-mixed-precision-amp-models)
*   [Online Quantization](#online-quantization)
*   [TorchAO](https://docs.vllm.ai/en/latest/features/torchao/)
*   [LLM Compressor](https://docs.vllm.ai/en/latest/features/llm_compressor/)
    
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

*   [Quark Quantization Script](#quark-quantization-script)
*   [Using OCP MX (MXFP4, MXFP6) models](#using-ocp-mx-mxfp4-mxfp6-models)
*   [Using Quark Quantized layerwise Auto Mixed Precision (AMP) Models](#using-quark-quantized-layerwise-auto-mixed-precision-amp-models)
*   [Online Quantization](#online-quantization)

[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/quark.md "Edit this page")

# AMD Quark[¶](#amd-quark "Permanent link")

Quantization can effectively reduce memory and bandwidth usage, accelerate computation and improve throughput while with minimal accuracy loss. vLLM can leverage [Quark](https://quark.docs.amd.com/latest/), the flexible and powerful quantization toolkit, to produce performant quantized models to run on AMD GPUs. Quark has specialized support for quantizing large language models with weight, activation and kv-cache quantization and cutting-edge quantization algorithms like AWQ, GPTQ, Rotation and SmoothQuant.

## Quark Installation[¶](#quark-installation "Permanent link")

Before quantizing models, you need to install Quark. The latest release of Quark can be installed with pip:

`[](#__codelineno-0-1)pip install amd-quark`

You can refer to [Quark installation guide](https://quark.docs.amd.com/latest/install.html) for more installation details.

Additionally, install `vllm` and `lm-evaluation-harness` for evaluation:

`[](#__codelineno-1-1)pip install vllm "lm-eval[api]>=0.4.12"`

## Quantization Process[¶](#quantization-process "Permanent link")

After installing Quark, we will use an example to illustrate how to use Quark. The Quark quantization process can be listed for 5 steps as below:

1.  Load the model
2.  Prepare the calibration dataloader
3.  Set the quantization configuration
4.  Quantize the model and export
5.  Evaluation in vLLM

### 1\. Load the Model[¶](#1-load-the-model "Permanent link")

Quark uses [Transformers](https://huggingface.co/docs/transformers/en/index) to fetch model and tokenizer.

Code

`[](#__codelineno-2-1)from transformers import AutoTokenizer, AutoModelForCausalLM [](#__codelineno-2-2)[](#__codelineno-2-3)MODEL_ID = "meta-llama/Llama-2-70b-chat-hf" [](#__codelineno-2-4)MAX_SEQ_LEN = 512 [](#__codelineno-2-5)[](#__codelineno-2-6)model = AutoModelForCausalLM.from_pretrained(     [](#__codelineno-2-7)    MODEL_ID,    [](#__codelineno-2-8)    device_map="auto",    [](#__codelineno-2-9)    dtype="auto", [](#__codelineno-2-10)) [](#__codelineno-2-11)model.eval() [](#__codelineno-2-12)[](#__codelineno-2-13)tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, model_max_length=MAX_SEQ_LEN) [](#__codelineno-2-14)tokenizer.pad_token = tokenizer.eos_token`

### 2\. Prepare the Calibration Dataloader[¶](#2-prepare-the-calibration-dataloader "Permanent link")

Quark uses the [PyTorch Dataloader](https://pytorch.org/tutorials/beginner/basics/data_tutorial.html) to load calibration data. For more details about how to use calibration datasets efficiently, please refer to [Adding Calibration Datasets](https://quark.docs.amd.com/latest/pytorch/calibration_datasets.html).

Code

`[](#__codelineno-3-1)from datasets import load_dataset [](#__codelineno-3-2)from torch.utils.data import DataLoader [](#__codelineno-3-3)[](#__codelineno-3-4)BATCH_SIZE = 1 [](#__codelineno-3-5)NUM_CALIBRATION_DATA = 512 [](#__codelineno-3-6)[](#__codelineno-3-7)# Load the dataset and get calibration data. [](#__codelineno-3-8)dataset = load_dataset("mit-han-lab/pile-val-backup", split="validation") [](#__codelineno-3-9)text_data = dataset["text"][:NUM_CALIBRATION_DATA] [](#__codelineno-3-10)[](#__codelineno-3-11)tokenized_outputs = tokenizer(     [](#__codelineno-3-12)    text_data,    [](#__codelineno-3-13)    return_tensors="pt",    [](#__codelineno-3-14)    padding=True,    [](#__codelineno-3-15)    truncation=True,    [](#__codelineno-3-16)    max_length=MAX_SEQ_LEN, [](#__codelineno-3-17)) [](#__codelineno-3-18)calib_dataloader = DataLoader(     [](#__codelineno-3-19)    tokenized_outputs['input_ids'],    [](#__codelineno-3-20)    batch_size=BATCH_SIZE,    [](#__codelineno-3-21)    drop_last=True, [](#__codelineno-3-22))`

### 3\. Set the Quantization Configuration[¶](#3-set-the-quantization-configuration "Permanent link")

We need to set the quantization configuration, you can check [quark config guide](https://quark.docs.amd.com/latest/pytorch/user_guide_config_description.html) for further details. Here we use FP8 per-tensor quantization on weight, activation, kv-cache and the quantization algorithm is AutoSmoothQuant.

Note

Note the quantization algorithm needs a JSON config file and the config file is located in [Quark PyTorch examples](https://quark.docs.amd.com/latest/pytorch/pytorch_examples.html), under the directory `examples/torch/language_modeling/llm_ptq/models`. For example, AutoSmoothQuant config file for Llama is `examples/torch/language_modeling/llm_ptq/models/llama/autosmoothquant_config.json`.

Code

`[](#__codelineno-4-1)from quark.torch.quantization import (Config, QuantizationConfig,                                     [](#__codelineno-4-2)                                    FP8E4M3PerTensorSpec,                                    [](#__codelineno-4-3)                                    load_quant_algo_config_from_file) [](#__codelineno-4-4)[](#__codelineno-4-5)# Define fp8/per-tensor/static spec. [](#__codelineno-4-6)FP8_PER_TENSOR_SPEC = FP8E4M3PerTensorSpec(     [](#__codelineno-4-7)    observer_method="min_max",    [](#__codelineno-4-8)    is_dynamic=False, [](#__codelineno-4-9)).to_quantization_spec() [](#__codelineno-4-10)[](#__codelineno-4-11)# Define global quantization config, input tensors and weight apply FP8_PER_TENSOR_SPEC. [](#__codelineno-4-12)global_quant_config = QuantizationConfig(     [](#__codelineno-4-13)    input_tensors=FP8_PER_TENSOR_SPEC,    [](#__codelineno-4-14)    weight=FP8_PER_TENSOR_SPEC, [](#__codelineno-4-15)) [](#__codelineno-4-16)[](#__codelineno-4-17)# Define quantization config for kv-cache layers, output tensors apply FP8_PER_TENSOR_SPEC. [](#__codelineno-4-18)KV_CACHE_SPEC = FP8_PER_TENSOR_SPEC [](#__codelineno-4-19)kv_cache_layer_names_for_llama = ["*k_proj", "*v_proj"] [](#__codelineno-4-20)kv_cache_quant_config = {     [](#__codelineno-4-21)    name: QuantizationConfig(        [](#__codelineno-4-22)        input_tensors=global_quant_config.input_tensors,        [](#__codelineno-4-23)        weight=global_quant_config.weight,        [](#__codelineno-4-24)        output_tensors=KV_CACHE_SPEC,    [](#__codelineno-4-25)    )    [](#__codelineno-4-26)    for name in kv_cache_layer_names_for_llama [](#__codelineno-4-27)} [](#__codelineno-4-28)layer_quant_config = kv_cache_quant_config.copy() [](#__codelineno-4-29)[](#__codelineno-4-30)# Define algorithm config by config file. [](#__codelineno-4-31)LLAMA_AUTOSMOOTHQUANT_CONFIG_FILE = "examples/torch/language_modeling/llm_ptq/models/llama/autosmoothquant_config.json" [](#__codelineno-4-32)algo_config = load_quant_algo_config_from_file(LLAMA_AUTOSMOOTHQUANT_CONFIG_FILE) [](#__codelineno-4-33)[](#__codelineno-4-34)EXCLUDE_LAYERS = ["lm_head"] [](#__codelineno-4-35)quant_config = Config(     [](#__codelineno-4-36)    global_quant_config=global_quant_config,    [](#__codelineno-4-37)    layer_quant_config=layer_quant_config,    [](#__codelineno-4-38)    kv_cache_quant_config=kv_cache_quant_config,    [](#__codelineno-4-39)    exclude=EXCLUDE_LAYERS,    [](#__codelineno-4-40)    algo_config=algo_config, [](#__codelineno-4-41))`

### 4\. Quantize the Model and Export[¶](#4-quantize-the-model-and-export "Permanent link")

Then we can apply the quantization. After quantizing, we need to freeze the quantized model first before exporting. Note that we need to export model with format of HuggingFace `safetensors`, you can refer to [HuggingFace format exporting](https://quark.docs.amd.com/latest/pytorch/export/quark_export_hf.html) for more exporting format details.

Code

`[](#__codelineno-5-1)import torch [](#__codelineno-5-2)from quark.torch import ModelQuantizer, ModelExporter [](#__codelineno-5-3)from quark.torch.export import ExporterConfig, JsonExporterConfig [](#__codelineno-5-4)[](#__codelineno-5-5)# Apply quantization. [](#__codelineno-5-6)quantizer = ModelQuantizer(quant_config) [](#__codelineno-5-7)quant_model = quantizer.quantize_model(model, calib_dataloader) [](#__codelineno-5-8)[](#__codelineno-5-9)# Freeze quantized model to export. [](#__codelineno-5-10)freezed_model = quantizer.freeze(model) [](#__codelineno-5-11)[](#__codelineno-5-12)# Define export config. [](#__codelineno-5-13)LLAMA_KV_CACHE_GROUP = ["*k_proj", "*v_proj"] [](#__codelineno-5-14)export_config = ExporterConfig(json_export_config=JsonExporterConfig()) [](#__codelineno-5-15)export_config.json_export_config.kv_cache_group = LLAMA_KV_CACHE_GROUP [](#__codelineno-5-16)[](#__codelineno-5-17)# Model: Llama-2-70b-chat-hf-w-fp8-a-fp8-kvcache-fp8-pertensor-autosmoothquant [](#__codelineno-5-18)EXPORT_DIR = MODEL_ID.split("/")[1] + "-w-fp8-a-fp8-kvcache-fp8-pertensor-autosmoothquant" [](#__codelineno-5-19)exporter = ModelExporter(config=export_config, export_dir=EXPORT_DIR) [](#__codelineno-5-20)with torch.no_grad():     [](#__codelineno-5-21)    exporter.export_safetensors_model(        [](#__codelineno-5-22)        freezed_model,        [](#__codelineno-5-23)        quant_config=quant_config,        [](#__codelineno-5-24)        tokenizer=tokenizer,    [](#__codelineno-5-25)    )`

### 5\. Evaluation in vLLM[¶](#5-evaluation-in-vllm "Permanent link")

Now, you can load and run the Quark quantized model directly through the LLM entrypoint:

Code

`[](#__codelineno-6-1)from vllm import LLM, SamplingParams [](#__codelineno-6-2)[](#__codelineno-6-3)# Sample prompts. [](#__codelineno-6-4)prompts = [     [](#__codelineno-6-5)    "Hello, my name is",    [](#__codelineno-6-6)    "The president of the United States is",    [](#__codelineno-6-7)    "The capital of France is",    [](#__codelineno-6-8)    "The future of AI is", [](#__codelineno-6-9)] [](#__codelineno-6-10)# Create a sampling params object. [](#__codelineno-6-11)sampling_params = SamplingParams(temperature=0.8, top_p=0.95) [](#__codelineno-6-12)[](#__codelineno-6-13)# Create an LLM. [](#__codelineno-6-14)llm = LLM(     [](#__codelineno-6-15)    model="Llama-2-70b-chat-hf-w-fp8-a-fp8-kvcache-fp8-pertensor-autosmoothquant",    [](#__codelineno-6-16)    kv_cache_dtype="fp8",    [](#__codelineno-6-17)    quantization="quark", [](#__codelineno-6-18)) [](#__codelineno-6-19)# Generate texts from the prompts. The output is a list of RequestOutput objects [](#__codelineno-6-20)# that contain the prompt, generated text, and other information. [](#__codelineno-6-21)outputs = llm.generate(prompts, sampling_params) [](#__codelineno-6-22)# Print the outputs. [](#__codelineno-6-23)print("\nGenerated Outputs:\n" + "-" * 60) [](#__codelineno-6-24)for output in outputs:     [](#__codelineno-6-25)    prompt = output.prompt    [](#__codelineno-6-26)    generated_text = output.outputs[0].text    [](#__codelineno-6-27)    print(f"Prompt:    {prompt!r}")    [](#__codelineno-6-28)    print(f"Output:    {generated_text!r}")    [](#__codelineno-6-29)    print("-" * 60)`

Or, you can use `lm_eval` to evaluate accuracy:

`[](#__codelineno-7-1)lm_eval --model vllm \   [](#__codelineno-7-2)  --model_args pretrained=Llama-2-70b-chat-hf-w-fp8-a-fp8-kvcache-fp8-pertensor-autosmoothquant,kv_cache_dtype='fp8',quantization='quark' \  [](#__codelineno-7-3)  --tasks gsm8k`

## Quark Quantization Script[¶](#quark-quantization-script "Permanent link")

In addition to the example of Python API above, Quark also offers a [quantization script](https://quark.docs.amd.com/latest/pytorch/example_quark_torch_llm_ptq.html) to quantize large language models more conveniently. It supports quantizing models with variety of different quantization schemes and optimization algorithms. It can export the quantized model and run evaluation tasks on the fly. With the script, the example above can be:

`[](#__codelineno-8-1)python3 quantize_quark.py --model_dir meta-llama/Llama-2-70b-chat-hf \                           [](#__codelineno-8-2)                          --output_dir /path/to/output \                          [](#__codelineno-8-3)                          --quant_scheme w_fp8_a_fp8 \                          [](#__codelineno-8-4)                          --kv_cache_dtype fp8 \                          [](#__codelineno-8-5)                          --quant_algo autosmoothquant \                          [](#__codelineno-8-6)                          --num_calib_data 512 \                          [](#__codelineno-8-7)                          --model_export hf_format \                          [](#__codelineno-8-8)                          --tasks gsm8k`

## Using OCP MX (MXFP4, MXFP6) models[¶](#using-ocp-mx-mxfp4-mxfp6-models "Permanent link")

vLLM supports loading MXFP4 and MXFP6 models quantized offline through AMD Quark, compliant with [Open Compute Project (OCP) specification](https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf).

The scheme currently only supports dynamic quantization for activations.

Example usage, after installing the latest AMD Quark release:

`[](#__codelineno-9-1)vllm serve fxmarty/qwen_1.5-moe-a2.7b-mxfp4 --tensor-parallel-size 1 [](#__codelineno-9-2)# or, for a model using fp6 activations and fp4 weights: [](#__codelineno-9-3)vllm serve fxmarty/qwen1.5_moe_a2.7b_chat_w_fp4_a_fp6_e2m3 --tensor-parallel-size 1`

A simulation of the matrix multiplication execution in MXFP4/MXFP6 can be run on devices that do not support OCP MX operations natively (e.g. AMD Instinct MI325, MI300 and MI250), dequantizing weights from FP4/FP6 to half precision on the fly, using a fused kernel. This is useful e.g. to evaluate FP4/FP6 models using vLLM, or alternatively to benefit from the ~2.5-4x memory savings (compared to float16 and bfloat16).

To generate offline models quantized using MXFP4 data type, the easiest approach is to use AMD Quark's [quantization script](https://quark.docs.amd.com/latest/pytorch/example_quark_torch_llm_ptq.html), as an example:

`[](#__codelineno-10-1)python quantize_quark.py --model_dir Qwen/Qwen1.5-MoE-A2.7B-Chat \     [](#__codelineno-10-2)    --quant_scheme w_mxfp4_a_mxfp4 \    [](#__codelineno-10-3)    --output_dir qwen_1.5-moe-a2.7b-mxfp4 \    [](#__codelineno-10-4)    --skip_evaluation \    [](#__codelineno-10-5)    --model_export hf_format \    [](#__codelineno-10-6)    --group_size 32`

The current integration supports [all combination of FP4, FP6\_E3M2, FP6\_E2M3](https://github.com/vllm-project/vllm/blob/main/vllm/model_executor/layers/quantization/utils/ocp_mx_utils.py) used for either weights or activations.

## Using Quark Quantized layerwise Auto Mixed Precision (AMP) Models[¶](#using-quark-quantized-layerwise-auto-mixed-precision-amp-models "Permanent link")

vLLM also supports loading layerwise mixed precision model quantized using AMD Quark. Currently, mixed scheme of {MXFP4, FP8} is supported, where FP8 here denotes for FP8 per-tensor scheme. More mixed precision schemes are planned to be supported in a near future, including

*   Unquantized Linear and/or MoE layer(s) as an option for each layer, i.e., mixed of {MXFP4, FP8, BF16/FP16}
*   MXFP6 quantization extension, i.e., {MXFP4, MXFP6, FP8, BF16/FP16}

Although one can maximize serving throughput using the lowest precision supported on a given device (e.g. MXFP4 for AMD Instinct MI355, FP8 for AMD Instinct MI300), these aggressive schemes can be detrimental to accuracy recovering from quantization on target tasks. Mixed precision allows to strike a balance between maximizing accuracy and throughput.

There are two steps to generate and deploy a mixed precision model quantized with AMD Quark, as shown below.

### 1\. Quantize a model using mixed precision in AMD Quark[¶](#1-quantize-a-model-using-mixed-precision-in-amd-quark "Permanent link")

Firstly, the layerwise mixed-precision configuration for a given LLM model is searched and then quantized using AMD Quark. We will provide a detailed tutorial with Quark APIs later.

As examples, we provide some ready-to-use quantized mixed precision model to show the usage in vLLM and the accuracy benefits. They are:

*   amd/Llama-2-70b-chat-hf-WMXFP4FP8-AMXFP4FP8-AMP-KVFP8
*   amd/Mixtral-8x7B-Instruct-v0.1-WMXFP4FP8-AMXFP4FP8-AMP-KVFP8
*   amd/Qwen3-8B-WMXFP4FP8-AMXFP4FP8-AMP-KVFP8

### 2\. inference the quantized mixed precision model in vLLM[¶](#2-inference-the-quantized-mixed-precision-model-in-vllm "Permanent link")

Models quantized with AMD Quark using mixed precision can natively be reload in vLLM, and e.g. evaluated using lm-evaluation-harness as follows:

`[](#__codelineno-11-1)lm_eval --model vllm \     [](#__codelineno-11-2)    --model_args pretrained=amd/Llama-2-70b-chat-hf-WMXFP4FP8-AMXFP4FP8-AMP-KVFP8,tensor_parallel_size=4,dtype=auto,gpu_memory_utilization=0.8,trust_remote_code=False \    [](#__codelineno-11-3)    --tasks mmlu \    [](#__codelineno-11-4)    --batch_size auto`

## Online Quantization[¶](#online-quantization "Permanent link")

All the workflows above are _offline_ quantization: you run a script, write a new quantized checkpoint to disk, and later load it for serving. This produces the most accurate and smallest checkpoints because it can run accuracy-recovery algorithms (rotation, SmoothQuant, GPTQ, AWQ) during export, but it requires a separate quantization step and a second copy of the model on disk.

_Online_ quantization instead quantizes the weights at load time, directly from a high-precision checkpoint, and offers several advantages over the offline flow:

*   **No export step** — serve directly from the original `bf16`/`fp16` checkpoint; no separate quantization run before deployment.
*   **No extra disk footprint** — nothing new is written to disk, so there is no second copy of the model to store or manage.
*   **No calibration data** — activations are scaled dynamically at runtime, so no calibration dataset is needed.
*   **Fast iteration** — switch schemes or per-layer selections instantly by changing a config, without re-exporting.

### vLLM online quantization[¶](#vllm-online-quantization "Permanent link")

vLLM has [built-in online quantization](https://docs.vllm.ai/en/latest/features/online/) that skips the export step: it loads an ordinary high-precision (`bf16`) checkpoint and quantizes each layer's weights to schemes such as FP8 or MXFP4 at load time, without a pre-quantized checkpoint or calibration data. No new checkpoint is written to disk. See [Online Quantization](https://docs.vllm.ai/en/latest/features/online/) for the supported schemes and configuration.

### Quark online quantization[¶](#quark-online-quantization "Permanent link")

AMD Quark provides its own online path, exposed as the `quark_online` quantization backend, for users who want parity with Quark's offline export and Quark's per-layer mixed-precision configs. Like vLLM's built-in online quantization, it quantizes weights inside the weight-loading hook just before serving and writes no new checkpoint.

Its quant math is aligned byte-for-byte with Quark's offline export, so what you validate online is what you get offline. Use it to _find_ the scheme and per-layer selection you want.

Compared to vLLM's built-in online quantization, the `quark_online` plugin adds:

*   **Flexible config parsing** — a terse config expands into Quark's verbose per-layer config, delegating all per-layer matching to a real `QuarkConfig`.
*   **Per-layer / mixed schemes** — dispatch a different method per layer (e.g. MXFP4 experts with FP8 attention on an MoE model). Each online method subclasses the matching offline scheme, so a load-time quantized layer runs the identical inference kernel as an offline one.
*   **Re-quantizing an already-quantized checkpoint** — an FP8 block-scale checkpoint (e.g. DeepSeek-R1) is dequantized and re-quantized to a target scheme layer-locally at load time, with no new checkpoint.

The plugin ships in AMD Quark — no fork of vLLM, no patched checkpoint format; see the [Quark documentation](https://quark.docs.amd.com/latest/) for details. Three presets ship ready to use:

Preset key

Scheme

`ptpc_fp8`

FP8 E4M3, per-channel weight + dynamic per-token activation

`mxfp4`

MXFP4, per-group (group size 32) with E8M0 block scale

`linear_ptpc_fp8_moe_mxfp4`

Mixed: attention in FP8, MoE experts in MXFP4

### Python API[¶](#python-api "Permanent link")

`[](#__codelineno-12-1)from vllm import LLM, SamplingParams [](#__codelineno-12-2)from quark.online_quantization.vllm import HF_QUANTIZATION_CONFIGS [](#__codelineno-12-3)[](#__codelineno-12-4)llm = LLM(     [](#__codelineno-12-5)    model="Qwen/Qwen3-30B-A3B-Thinking-2507",    [](#__codelineno-12-6)    quantization="quark_online",    [](#__codelineno-12-7)    hf_overrides=HF_QUANTIZATION_CONFIGS["ptpc_fp8"],    [](#__codelineno-12-8)    enforce_eager=True,    [](#__codelineno-12-9)    tensor_parallel_size=1, [](#__codelineno-12-10)) [](#__codelineno-12-11)out = llm.generate(["The capital of France is"], SamplingParams(temperature=0.0, max_tokens=100)) [](#__codelineno-12-12)print(out)`

### Native vLLM CLI[¶](#native-vllm-cli "Permanent link")

`[](#__codelineno-13-1)export VLLM_PLUGINS="${VLLM_PLUGINS:-quark_online_quant}" [](#__codelineno-13-2)ONLINE_QUANT_CONFIG='{"online_quant_config": {"global_quant_config": "ptpc_fp8", "exclude_layer": ["lm_head"]}}' [](#__codelineno-13-3)[](#__codelineno-13-4)vllm serve Qwen/Qwen3-8B \   [](#__codelineno-13-5)  --trust-remote-code \  [](#__codelineno-13-6)  --tensor-parallel-size 1 \  [](#__codelineno-13-7)  --additional-config "$ONLINE_QUANT_CONFIG"`

### Re-quantizing an offline checkpoint[¶](#re-quantizing-an-offline-checkpoint "Permanent link")

No extra arguments — the same `hf_overrides` detects the checkpoint's existing config and merges it automatically:

`[](#__codelineno-14-1)llm = LLM(     [](#__codelineno-14-2)    model="deepseek-ai/DeepSeek-R1",           # ships quant_method: "fp8"    [](#__codelineno-14-3)    quantization="quark_online",    [](#__codelineno-14-4)    hf_overrides=HF_QUANTIZATION_CONFIGS["ptpc_fp8"],    [](#__codelineno-14-5)    tensor_parallel_size=8, [](#__codelineno-14-6))`

The plugin can be disabled with `QUARK_DISABLE_VLLM_PLUGIN=1`, and it steps aside automatically if another platform plugin (e.g. ATOM) has already taken over the backend.

September 17, 2026

Back to top