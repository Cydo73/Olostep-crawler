IndexCache - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/index_cache/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Findex_cache%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Findex_cache%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/index_cache.md "Edit this page")

# IndexCache[¶](https://docs.vllm.ai/en/latest/features/index_cache/#indexcache "Permanent link")

IndexCache reduces redundant top-k computation in DeepSeek-V3.2 (DSA) models by caching and reusing top-k indices across layers.

## Background[¶](https://docs.vllm.ai/en/latest/features/index_cache/#background "Permanent link")

DeepSeek-V3.2 uses a DeepSeek Sparse Attention (DSA) mechanism where top-k token selection is computed per layer. For deep models with many layers, this computation can be expensive. IndexCache allows skipping redundant top-k computations by reusing indices from previous layers.

See: [IndexCache Paper](https://arxiv.org/abs/2603.12201)

## Usage[¶](https://docs.vllm.ai/en/latest/features/index_cache/#usage "Permanent link")

### CLI[¶](https://docs.vllm.ai/en/latest/features/index_cache/#cli "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/index_cache/#__codelineno-0-1)vllm serve deepseek-ai/DeepSeek-V3.2 \     [](https://docs.vllm.ai/en/latest/features/index_cache/#__codelineno-0-2)    --hf-overrides '{"use_index_cache": true, "index_topk_freq": 4}' ...`

### Configuration Reference[¶](https://docs.vllm.ai/en/latest/features/index_cache/#configuration-reference "Permanent link")

Parameter

Type

Default

Description

`use_index_cache`

bool

false

Enable IndexCache. Must be set to true to use this feature

`index_topk_freq`

int

1

Frequency (in layers) at which top-k is computed. 1 = compute on every layer (disabled), 4 = compute on 1/4 of layers

`index_topk_pattern`

str

null

Per-layer F/S pattern. Overrides index\_topk\_freq if set. Each character maps to one DSA layer: F = Full, S = Shared

### Configuration Examples[¶](https://docs.vllm.ai/en/latest/features/index_cache/#configuration-examples "Permanent link")

**Using `index_topk_freq`** (compute every N layers):

`[](https://docs.vllm.ai/en/latest/features/index_cache/#__codelineno-1-1)vllm serve deepseek-ai/DeepSeek-V3.2 \     [](https://docs.vllm.ai/en/latest/features/index_cache/#__codelineno-1-2)    --hf-overrides '{"use_index_cache": true, "index_topk_freq": 4}' ...`

**Using `index_topk_pattern`** (explicit per-layer control):

`[](https://docs.vllm.ai/en/latest/features/index_cache/#__codelineno-2-1)# custom pattern for 61 layers: F = compute, S = reuse [](https://docs.vllm.ai/en/latest/features/index_cache/#__codelineno-2-2)vllm serve deepseek-ai/DeepSeek-V3.2 \     [](https://docs.vllm.ai/en/latest/features/index_cache/#__codelineno-2-3)    --hf-overrides '{"use_index_cache": true, "index_topk_pattern": "FFSFSSSFSSFFFSSSFFFSFSSSSSSFFSFFSFFSSFFFFFFSFFFFFSFFSSSSSSFSF"}'`

## How It Works[¶](https://docs.vllm.ai/en/latest/features/index_cache/#how-it-works "Permanent link")

1.  When IndexCache is enabled, layers marked with `"F"` (Full) calculate and store top-k indices
2.  Subsequent layers marked with `"S"` (Shared) receive the cached indices from the previous layer instead of recomputing
3.  The cached indices are passed through the layer stack, reducing total computation

## Requirements[¶](https://docs.vllm.ai/en/latest/features/index_cache/#requirements "Permanent link")

*   DeepSeek-V3.2 or compatible DSA model
*   `use_index_cache: true` via `--hf-overrides`

April 29, 2026

Back to top