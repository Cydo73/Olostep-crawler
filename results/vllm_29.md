Automatic Prefix Caching - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/automatic_prefix_caching/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fautomatic_prefix_caching%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fautomatic_prefix_caching%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/automatic_prefix_caching.md "Edit this page")

# Automatic Prefix Caching[¶](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#automatic-prefix-caching "Permanent link")

## Introduction[¶](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#introduction "Permanent link")

Automatic Prefix Caching (APC in short) caches the KV cache of existing queries, so that a new query can directly reuse the KV cache if it shares the same prefix with one of the existing queries, allowing the new query to skip the computation of the shared part.

Note

Technical details on how vLLM implements APC can be found [here](https://docs.vllm.ai/en/latest/design/prefix_caching/).

## Enabling APC in vLLM[¶](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#enabling-apc-in-vllm "Permanent link")

Set `enable_prefix_caching=True` in vLLM engine to enable APC. Here is an example:

[examples/features/automatic\_prefix\_caching/automatic\_prefix\_caching\_offline.py](https://github.com/vllm-project/vllm/blob/main/examples/features/automatic_prefix_caching/automatic_prefix_caching_offline.py)

## Hybrid Mamba models[¶](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#hybrid-mamba-models "Permanent link")

With prefix caching enabled, Mamba state is stored only on the Mamba block grid, so a prefix-cache hit can resume only at a block boundary. `--enable-mamba-shared-prefix-checkpoint` also stores a checkpoint at the shared-prefix junction, the point where an earlier request with the same prefix stopped. Requests whose shared prefix ends inside a block can then reuse it.

This helps when many requests share a long system prompt and then diverge. It is off by default, and takes effect only when all of the following hold:

*   prefix caching enabled
*   EAGLE/MTP speculative decoding on the Mamba group
*   `--prefix-match-unit` smaller than the Mamba block size
*   the model does not use multi-module MTP

`[](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#__codelineno-0-1)vllm serve <hybrid-model> \     [](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#__codelineno-0-2)    --prefix-match-unit 64 \    [](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#__codelineno-0-3)    --enable-mamba-shared-prefix-checkpoint`

`--prefix-match-unit` is required. It sets the granularity at which prefix-cache keys are computed. When unset it defaults to the greatest common divisor of the prefix-cacheable KV cache group block sizes. For hybrid Mamba models that is the block size itself, so no sub-block boundary exists and the flag has no effect.

Choose a value that divides the block size of every prefix-cacheable KV cache group, and that is a multiple of the per-state compression ratio for models that use one, such as sparse MLA. vLLM validates both at startup and names the offending sizes in the error. Read the served block size from the startup log. 64 is a reasonable starting point.

## Example workloads[¶](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#example-workloads "Permanent link")

We describe two example workloads, where APC can provide huge performance benefit:

*   Long document query, where the user repeatedly queries the same long document (e.g. software manual or annual report) with different queries. In this case, instead of processing the long document again and again, APC allows vLLM to process this long document _only once_, and all future requests can avoid recomputing this long document by reusing its KV cache. This allows vLLM to serve future requests with much higher throughput and much lower latency.
*   Multi-round conversation, where the user may chat with the application multiple times in the same chatting session. In this case, instead of processing the whole chatting history again and again, APC allows vLLM to reuse the processing results of the chat history across all future rounds of conversation, allowing vLLM to serve future requests with much higher throughput and much lower latency.

## Limits[¶](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/#limits "Permanent link")

APC in general does not reduce the performance of vLLM. With that being said, APC only reduces the time of processing the queries (the prefilling phase) and does not reduce the time of generating new tokens (the decoding phase). So APC does not bring performance gain when vLLM spends most of the time generating answers to the queries (e.g. when the length of the answer is long), or new queries do not share the same prefix with any of existing queries (so that the computation cannot be reused).

October 13, 2026

Back to top