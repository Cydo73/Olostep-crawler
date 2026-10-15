FP8 ViT Encoder Attention - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/quantization/fp8_vit_attn/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fquantization%2Ffp8_vit_attn%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fquantization%2Ffp8_vit_attn%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/quantization/fp8_vit_attn.md "Edit this page")

# FP8 ViT Encoder Attention[¶](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#fp8-vit-encoder-attention "Permanent link")

For visual understanding workloads with large images (e.g. QHD, 4K) and relatively short text prompts/generation, the ViT encoder attention can become a significant bottleneck, especially when the text model is quantized (e.g. NVFP4). vLLM supports optional FP8 quantization for ViT encoder attention via FlashInfer cuDNN on NVIDIA GPUs and AITER on AMD GPUs. Q/K/V are quantized on-the-fly to FP8 before the attention call.

Note

*   Currently supports Qwen3-VL family models only (`qwen3_vl`, `qwen3_vl_moe`, `qwen3_5`, `qwen3_5_moe`, and other models using Qwen3 ViT).
*   Dynamic scaling is not compatible with ViT full CUDA graphs.
*   Performance gains are mostly visible at QHD/4K resolutions or multi-image requests. Smaller images may see no speedup due to quantization overhead (3 quantization kernel launches + un-padding).
*   FP8 tensor-core speedup is more pronounced on GB300 than GB200.
*   On ROCm, packed variable-length image and video batches are supported by AITER's native varlen FP8 attention.

## Requirements[¶](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#requirements "Permanent link")

*   NVIDIA: FlashInfer cuDNN backend with cuDNN >= 9.17.1.
*   AMD: AITER with `flash_attn_varlen_fp8_pertensor_func` support on gfx942 (MI300 series) or gfx950 (MI350 series).

## Usage[¶](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#usage "Permanent link")

Enable FP8 ViT attention by passing `--mm-encoder-attn-dtype fp8` and selecting the backend for the current platform:

`[](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-0-1)vllm serve $MODEL \     [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-0-2)    --mm-encoder-attn-backend FLASHINFER \    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-0-3)    --mm-encoder-attn-dtype fp8 [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-0-4)[](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-0-5)# AMD ROCm [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-0-6)vllm serve $MODEL \     [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-0-7)    --mm-encoder-attn-backend ROCM_AITER_FA \    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-0-8)    --mm-encoder-attn-dtype fp8`

By default (no scale file), **dynamic scaling** is used: a 16-entry circular buffer of observed Q/K/V amax values drives per-forward scale updates. This matches BF16 accuracy without any calibration but adds a small per-forward overhead.

## Calibrate-Once, Reuse Workflow (Recommended)[¶](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#calibrate-once-reuse-workflow-recommended "Permanent link")

For production, calibrate static scales on a representative dataset once and reuse them to avoid the dynamic overhead:

`[](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-1)# Step 1: calibrate and save scales (runs dynamic scaling for 16 passes, [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-2)# then dumps the learned scales to JSON). [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-3)vllm bench mm-processor \     [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-4)    --model $MODEL --mm-encoder-attn-backend $MM_ATTN_BACKEND \    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-5)    --mm-encoder-attn-dtype fp8 \    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-6)    --mm-encoder-fp8-scale-save-path /path/to/scales.json \    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-7)    --dataset-name hf --dataset-path lmarena-ai/VisionArena-Chat \    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-8)    --num-prompts 100 [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-9)[](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-10)# Step 2: serve with static scales (no dynamic overhead). [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-11)vllm serve $MODEL \     [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-12)    --mm-encoder-attn-backend $MM_ATTN_BACKEND \    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-13)    --mm-encoder-attn-dtype fp8 \    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-1-14)    --mm-encoder-fp8-scale-path /path/to/scales.json`

Saved scales are multiplied by `--mm-encoder-fp8-scale-save-margin` (default `1.5`) to leave headroom against activation outliers not present in the calibration set. The default has been validated to generalize across datasets (e.g. VisionArena-Chat calibration maintains BF16 accuracy on ChartQA).

## Scale File Format[¶](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#scale-file-format "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-2-1){     [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-2-2)    "visual.blocks.0.attn.attn": {"q": 224.0, "k": 198.0, "v": 210.0},    [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-2-3)    "visual.blocks.1.attn.attn": {"q": 218.0, "k": 195.0, "v": 207.0} [](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#__codelineno-2-4)}`

Keys `q_scale` / `k_scale` / `v_scale` are accepted as aliases.

## Performance[¶](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#performance "Permanent link")

**Core cuDNN attention kernel** (PyTorch profiler, `cudnn_generated_fort_native_sdpa_sm100_flash_fprop`, head\_dim=128, seq\_len=8192):

Hardware

BF16

FP8

Speedup

GB200

350 us

312 us

**1.12x**

GB300

300 us

211 us

**1.42x**

**End-to-end encoder forward time** (Qwen3-VL-30B-A3B-Instruct on GB200, 3 images/request):

Resolution

BF16 median

FP8 median

Speedup

HD (720x1280)

31.77 ms

36.39 ms

0.87x

FullHD (1080x1920)

57.99 ms

58.73 ms

~same

QHD (1440x2560)

131.83 ms

122.30 ms

**1.08x**

4K (2160x3840)

543.44 ms

460.31 ms

**1.18x**

Crossover is around FullHD with 3 images/request. At QHD and above, FP8 wins.

**Complete AITER attention call on MI300X** (BF16 input, 16 heads, head\_dim=72; FP8 includes Q/K/V quantization):

Sequence length

AITER BF16

AITER FP8

Speedup

2304

0.467 ms

0.337 ms

**1.38x**

4096

0.812 ms

0.764 ms

**1.06x**

8192

2.555 ms

2.364 ms

**1.08x**

16384

9.769 ms

8.655 ms

**1.13x**

## Accuracy[¶](https://docs.vllm.ai/en/latest/features/quantization/fp8_vit_attn/#accuracy "Permanent link")

ChartQA, Qwen3-VL-8B-Instruct, 500 samples. FP8 static uses scales calibrated on VisionArena-Chat (with default 1.5x margin):

Metric

BF16

FP8 dynamic

FP8 static

relaxed\_accuracy

0.780

0.776

0.780

anywhere\_accuracy

0.806

0.816

0.814

exact\_match

0.584

0.582

0.578

All three configurations match within statistical noise, confirming that static scales calibrated on one dataset generalize to another.

July 30, 2026

Back to top