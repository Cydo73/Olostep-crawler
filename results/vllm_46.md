INT4 W4A16 - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/llm_compressor/int4/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fllm_compressor%2Fint4%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Fllm_compressor%2Fint4%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/llm_compressor/int4.md "Edit this page")

# INT4 W4A16[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#int4-w4a16 "Permanent link")

vLLM supports quantizing weights to INT4 for memory savings and inference acceleration. This quantization method is particularly useful for reducing model size and maintaining low latency in workloads with low queries per second (QPS).

Please visit the HF collection of [quantized INT4 checkpoints of popular LLMs ready to use with vLLM](https://huggingface.co/collections/neuralmagic/int4-llms-for-vllm-668ec34bf3c9fa45f857df2c).

Note

INT4 computation is supported on NVIDIA GPUs with compute capability > 8.0 (Ampere, Ada Lovelace, Hopper, Blackwell).

## Prerequisites[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#prerequisites "Permanent link")

To use INT4 quantization with vLLM, you'll need to install the [llm-compressor](https://github.com/vllm-project/llm-compressor/) library:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-0-1)(venv-llm-compressor) pip install llmcompressor`

Additionally, install `vllm` and `lm-evaluation-harness` for evaluation:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-1-1)(venv-vllm) pip install vllm "lm-eval[api]>=0.4.12"`

Please use separate environments for vLLM and llm-compressor as they might not work together.

## Quantization Process[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#quantization-process "Permanent link")

The quantization process involves four main steps:

1.  Loading the model
2.  Preparing calibration data
3.  Applying quantization
4.  Evaluating accuracy in vLLM

### 1\. Loading the Model[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#1-loading-the-model "Permanent link")

Load your model and tokenizer using the standard `transformers` AutoModel classes:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-1)from transformers import AutoTokenizer, AutoModelForCausalLM [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-2)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-3)MODEL_ID = "meta-llama/Meta-Llama-3-8B-Instruct" [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-4)model = AutoModelForCausalLM.from_pretrained(     [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-5)    MODEL_ID,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-6)    device_map="auto",    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-7)    dtype="auto", [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-8)) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-2-9)tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)`

### 2\. Preparing Calibration Data[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#2-preparing-calibration-data "Permanent link")

When quantizing weights to INT4, you need sample data to estimate the weight updates and calibrated scales. It's best to use calibration data that closely matches your deployment data. For a general-purpose instruction-tuned model, you can use a dataset like `ultrachat`:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-1)from datasets import load_dataset [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-2)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-3)NUM_CALIBRATION_SAMPLES = 512 [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-4)MAX_SEQUENCE_LENGTH = 2048 [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-5)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-6)# Load and preprocess the dataset [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-7)ds = load_dataset("HuggingFaceH4/ultrachat_200k", split="train_sft") [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-8)ds = ds.shuffle(seed=42).select(range(NUM_CALIBRATION_SAMPLES)) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-9)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-10)def preprocess(example):     [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-11)    return {"text": tokenizer.apply_chat_template(example["messages"], tokenize=False)} [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-12)ds = ds.map(preprocess) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-13)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-14)def tokenize(sample):     [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-15)    return tokenizer(sample["text"], padding=False, max_length=MAX_SEQUENCE_LENGTH, truncation=True, add_special_tokens=False) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-3-16)ds = ds.map(tokenize, remove_columns=ds.column_names)`

### 3\. Applying Quantization[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#3-applying-quantization "Permanent link")

Now, apply the quantization algorithms:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-1)from llmcompressor import oneshot [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-2)from llmcompressor.modifiers.quantization import GPTQModifier [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-3)from llmcompressor.modifiers.smoothquant import SmoothQuantModifier [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-4)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-5)# Configure the quantization algorithms [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-6)recipe = GPTQModifier(targets="Linear", scheme="W4A16", ignore=["lm_head"]) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-7)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-8)# Apply quantization [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-9)oneshot(     [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-10)    model=model,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-11)    dataset=ds,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-12)    recipe=recipe,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-13)    max_seq_length=MAX_SEQUENCE_LENGTH,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-14)    num_calibration_samples=NUM_CALIBRATION_SAMPLES, [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-15)) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-16)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-17)# Save the compressed model: Meta-Llama-3-8B-Instruct-W4A16-G128 [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-18)SAVE_DIR = MODEL_ID.split("/")[1] + "-W4A16-G128" [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-19)model.save_pretrained(SAVE_DIR, save_compressed=True) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-4-20)tokenizer.save_pretrained(SAVE_DIR)`

This process creates a W4A16 model with weights quantized to 4-bit integers.

### 4\. Evaluating Accuracy[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#4-evaluating-accuracy "Permanent link")

After quantization, you can load and run the model in vLLM:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-5-1)from vllm import LLM [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-5-2)[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-5-3)llm = LLM("./Meta-Llama-3-8B-Instruct-W4A16-G128")`

To evaluate accuracy, you can use `lm_eval`:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-6-1)lm_eval --model vllm \   [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-6-2)  --model_args pretrained="./Meta-Llama-3-8B-Instruct-W4A16-G128",add_bos_token=true \  [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-6-3)  --tasks gsm8k \  [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-6-4)  --num_fewshot 5 \  [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-6-5)  --limit 250 \  [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-6-6)  --batch_size 'auto'`

Note

Quantized models can be sensitive to the presence of the `bos` token. Make sure to include the `add_bos_token=True` argument when running evaluations.

## Best Practices[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#best-practices "Permanent link")

*   Start with 512 samples for calibration data, and increase if accuracy drops
*   Ensure the calibration data contains a high variety of samples to prevent overfitting towards a specific use case
*   Use a sequence length of 2048 as a starting point
*   Employ the chat template or instruction template that the model was trained with
*   If you've fine-tuned a model, consider using a sample of your training data for calibration
*   Tune key hyperparameters to the quantization algorithm:
    *   `dampening_frac` sets how much influence the GPTQ algorithm has. Lower values can improve accuracy, but can lead to numerical instabilities that cause the algorithm to fail.
    *   `actorder` sets the activation ordering. When compressing the weights of a layer weight, the order in which channels are quantized matters. Setting `actorder="weight"` can improve accuracy without added latency.

The following is an example of an expanded quantization recipe you can tune to your own use case:

`[](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-1)from compressed_tensors.quantization import (     [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-2)    QuantizationArgs,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-3)    QuantizationScheme,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-4)    QuantizationStrategy,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-5)    QuantizationType, [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-6)) [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-7)recipe = GPTQModifier(     [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-8)    targets="Linear",    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-9)    config_groups={        [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-10)        "config_group": QuantizationScheme(            [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-11)            targets=["Linear"],            [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-12)            weights=QuantizationArgs(                [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-13)                num_bits=4,                [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-14)                type=QuantizationType.INT,                [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-15)                strategy=QuantizationStrategy.GROUP,                [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-16)                group_size=128,                [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-17)                symmetric=True,                [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-18)                dynamic=False,                [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-19)                actorder="weight",            [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-20)            ),        [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-21)        ),    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-22)    },    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-23)    ignore=["lm_head"],    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-24)    update_size=NUM_CALIBRATION_SAMPLES,    [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-25)    dampening_frac=0.01, [](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#__codelineno-7-26))`

## Troubleshooting and Support[¶](https://docs.vllm.ai/en/latest/features/quantization/llm_compressor/int4/#troubleshooting-and-support "Permanent link")

If you encounter any issues or have feature requests, please open an issue on the [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor/issues) GitHub repository. The full INT4 quantization example in `llm-compressor` is available [here](https://github.com/vllm-project/llm-compressor/blob/main/examples/quantization_w4a16/llama3_example.py).

May 15, 2026

Back to top