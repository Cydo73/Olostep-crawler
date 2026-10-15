Disaggregated Prefilling (experimental) - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/disagg_prefill/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fdisagg_prefill%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fdisagg_prefill%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/disagg_prefill.md "Edit this page")

Disaggregated Prefilling (experimental)[¶](https://docs.vllm.ai/en/latest/features/disagg_prefill/#disaggregated-prefilling-experimental "Permanent link")
==========================================================================================================================================================

This page introduces you to the disaggregated prefilling feature in vLLM.

Note

This feature is experimental and subject to change.

Why disaggregated prefilling?[¶](https://docs.vllm.ai/en/latest/features/disagg_prefill/#why-disaggregated-prefilling "Permanent link")
---------------------------------------------------------------------------------------------------------------------------------------

Two main reasons:

*   **Tuning time-to-first-token (TTFT) and inter-token-latency (ITL) separately**. Disaggregated prefilling put prefill and decode phase of LLM inference inside different vLLM instances. This gives you the flexibility to assign different parallel strategies (e.g. `tp` and `pp`) to tune TTFT without affecting ITL, or to tune ITL without affecting TTFT.
*   **Controlling tail ITL**. Without disaggregated prefilling, vLLM may insert some prefill jobs during the decoding of one request. This results in higher tail latency. Disaggregated prefilling helps you solve this issue and control tail ITL. Chunked prefill with a proper chunk size also can achieve the same goal, but in practice it's hard to figure out the correct chunk size value. So disaggregated prefilling is a much more reliable way to control tail ITL.

Note

Disaggregated prefill DOES NOT improve throughput.

Usage example[¶](https://docs.vllm.ai/en/latest/features/disagg_prefill/#usage-example "Permanent link")
--------------------------------------------------------------------------------------------------------

Now supports 9 types of connectors:

*   **ExampleConnector**: refer to [examples/disaggregated/example\_connector/run.sh](https://github.com/vllm-project/vllm/blob/main/examples/disaggregated/example_connector/run.sh) for the example usage of ExampleConnector disaggregated prefilling.
*   **LMCacheConnectorV1**: refer to [examples/disaggregated/lmcache/disagg\_prefill\_lmcache\_v1/disagg\_example\_nixl.sh](https://github.com/vllm-project/vllm/blob/main/examples/disaggregated/lmcache/disagg_prefill_lmcache_v1/disagg_example_nixl.sh) for the example usage of LMCacheConnectorV1 disaggregated prefilling which uses NIXL as the underlying KV transmission. LMCache also offers a multi-process (MP) mode via `LMCacheMPConnector`, where a standalone `lmcache server` holds the KV cache shared by one or more vLLM instances; see the [LMCache examples](https://github.com/vllm-project/vllm/blob/main/examples/disaggregated/lmcache/README.md) and the [LMCache docs](https://docs.lmcache.ai) for setup.
*   **NixlConnector**: refer to [tests/v1/kv\_connector/nixl\_integration/run\_accuracy\_test.sh](https://github.com/vllm-project/vllm/blob/main/tests/v1/kv_connector/nixl_integration/run_accuracy_test.sh) for the example usage of NixlConnector disaggregated prefilling which support fully async send/recv. For detailed usage guide, see [NixlConnector Usage Guide](https://docs.vllm.ai/en/latest/features/nixl_connector_usage/). For feature compatibility details, see [NixlConnector Compatibility Matrix](https://docs.vllm.ai/en/latest/features/nixl_connector_compatibility/). You may specify one or multiple NIXL transfer backends, such as:

`[](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-0-1)--kv-transfer-config '{"kv_connector":"NixlConnector","kv_role":"kv_both", "kv_buffer_device":"cuda", "kv_connector_extra_config":{"backends":["UCX", "GDS"]}}'`

*   **MooncakeConnector**: refer to [examples/disaggregated/mooncake\_connector/run\_mooncake\_connector.sh](https://github.com/vllm-project/vllm/blob/main/examples/disaggregated/mooncake_connector/run_mooncake_connector.sh) for the example usage of MooncakeConnector disaggregated prefilling. For detailed usage guide, see [MooncakeConnector Usage Guide](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/). For multimodal encoder-cache transfer, see [ECMooncakeConnector Usage Guide](https://docs.vllm.ai/en/latest/features/mooncake_ec_connector_usage/).
*   **MoRIIOConnector** (ROCm only): see [MoRI-IO Usage Guide](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/) for example usage and detailed documentation.
*   **MultiConnector**: take advantage of the kv\_connector\_extra\_config: dict\[str, Any\] already present in KVTransferConfig to stash all the connectors we want in an ordered list of kwargs.such as:

`[](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-1-1)--kv-transfer-config '{"kv_connector":"MultiConnector","kv_role":"kv_both","kv_connector_extra_config":{"connectors":[{"kv_connector":"NixlConnector","kv_role":"kv_both"},{"kv_connector":"ExampleConnector","kv_role":"kv_both","kv_connector_extra_config":{"shared_storage_path":"local_storage"}}]}}'`

*   **OffloadingConnector**: enable offloading of KV data to CPU memory, customizing the CPU block size (in tokens) and total CPU memory bytes to allocate:

`[](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-2-1)--kv-transfer-config '{"kv_connector":"OffloadingConnector","kv_role":"kv_both","kv_connector_extra_config":{"block_size": 64, "cpu_bytes_to_use": 1000000000}}'`

For multi-tier offloading (e.g., CPU + filesystem tier) and the full configuration reference, see the [KV Offloading Usage Guide](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/).

*   **FlexKVConnectorV1**: refer to [examples/disaggregated/flexkv\_connector/prefix\_caching\_flexkv.py](https://github.com/vllm-project/vllm/blob/main/examples/disaggregated/flexkv_connector/prefix_caching_flexkv.py) for the example usage of FlexKVConnectorV1. FlexKV is a distributed KV Store and multi-level cache management system for ultra-large-scale LLM inference.

`[](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-3-1)--kv-transfer-config '{"kv_connector":"FlexKVConnectorV1","kv_role":"kv_both"}'`

Reusing prefill token ids on decode[¶](https://docs.vllm.ai/en/latest/features/disagg_prefill/#reusing-prefill-token-ids-on-decode "Permanent link")
----------------------------------------------------------------------------------------------------------------------------------------------------

Note

This applies to disaggregated prefill and decode serving on the `/v1/chat/completions` endpoint, using a KV connector configured as in the Usage example above. It is experimental and subject to change.

In disaggregated serving, the prefill and decode stages both render the chat prompt from `messages` and tokenize it. Because the prefill stage has already produced the token ids, the decode stage can reuse them and skip its own templating and tokenization. The output is otherwise identical to a normal chat completion: it is detokenized to text, and tool and reasoning parsing, streaming, and structured output constraints all still apply.

The token ids are passed to the decode stage through `kv_transfer_params`, the dict already attached to the decode request to coordinate the transfer:

1.  Send the prefill request with `return_token_ids` enabled, and read `prompt_token_ids` from the response.
2.  Set `kv_transfer_params["prompt_token_ids"]` to those ids on the decode request. `messages` is still required, but its content is not tokenized when the ids are present.

`[](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-1)prefill = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-2)    model=model,    [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-3)    messages=messages,    [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-4)    extra_body={"return_token_ids": True, "kv_transfer_params": {"do_remote_decode": True}}, [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-5)) [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-6)ids = prefill.prompt_token_ids [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-7)[](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-8)decode = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-9)    model=model,    [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-10)    messages=messages,    [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-11)    stream=True,    [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-12)    extra_body={"kv_transfer_params": {"do_remote_prefill": True, "prompt_token_ids": ids}}, [](https://docs.vllm.ai/en/latest/features/disagg_prefill/#__codelineno-4-13))`

If `messages` has non-text content or `echo` is set, the ids are ignored and `messages` is rendered instead, so it must match the prefill request. Otherwise `kv_transfer_params["prompt_token_ids"]` must be a non-empty list of non-negative integers, or the request fails with HTTP 400, as it always does on `/v1/chat/completions/batch`.

Generate API output modes[¶](https://docs.vllm.ai/en/latest/features/disagg_prefill/#generate-api-output-modes "Permanent link")
--------------------------------------------------------------------------------------------------------------------------------

When the prefill and decode stages use the [Generate API](https://docs.vllm.ai/en/latest/serving/online_serving/token_in_token_out/) (`/inference/v1/generate`), only the decode response reaches the client, so set `output_mode` on the decode request only. A proxy that reuses the client's request body for the prefill request must reset `output_mode` to `tokens` there. A prefill instance started with `--tokens-only` has no tokenizer and rejects `output_mode: "text"` with a 400.

A decode instance that returns text needs a tokenizer, so start it with `--enable-scale-out` and without `--tokens-only`. Prefill instances can keep `--tokens-only`.

Development[¶](https://docs.vllm.ai/en/latest/features/disagg_prefill/#development "Permanent link")
----------------------------------------------------------------------------------------------------

We implement disaggregated prefilling by running 2 vLLM instances. One for prefill (we call it prefill instance) and one for decode (we call it decode instance), and then use a connector to transfer the prefill KV caches and results from prefill instance to decode instance.

All disaggregated prefilling implementation is under `vllm/distributed/kv_transfer`.

Key abstractions for disaggregated prefilling:

*   **Connector**: Connector allows **kv consumer** to retrieve the KV caches of a batch of request from **kv producer**.
*   **LookupBuffer**: LookupBuffer provides two API: `insert` KV cache and `drop_select` KV cache. The semantics of `insert` and `drop_select` are similar to SQL, where `insert` inserts a KV cache into the buffer, and `drop_select` returns the KV cache that matches the given condition and drop it from the buffer.
*   **Pipe**: A single-direction FIFO pipe for tensor transmission. It supports `send_tensor` and `recv_tensor`.

Note

`insert` is non-blocking operation but `drop_select` is blocking operation.

Here is a figure illustrating how the above 3 abstractions are organized:

[![Disaggregated prefilling abstractions](https://docs.vllm.ai/en/latest/assets/features/disagg_prefill/abstraction.jpg)](https://docs.vllm.ai/en/latest/assets/features/disagg_prefill/abstraction.jpg)

The workflow of disaggregated prefilling is as follows:

[![Disaggregated prefilling workflow](https://docs.vllm.ai/en/latest/assets/features/disagg_prefill/overview.jpg)](https://docs.vllm.ai/en/latest/assets/features/disagg_prefill/overview.jpg)

The `buffer` corresponds to `insert` API in LookupBuffer, and the `drop_select` corresponds to `drop_select` API in LookupBuffer.

Now every process in vLLM will have a corresponding connector. Specifically, we have:

*   Scheduler connector: the connector that locates in the same process as the scheduler process. It schedules the KV cache transfer ops.
*   Worker connectors: the connectors that locate in the worker processes. They execute KV cache transfer ops.

Here is a figure illustrating how the above 2 connectors are organized:

[![Disaggregated prefilling high level design](https://docs.vllm.ai/en/latest/assets/features/disagg_prefill/high_level_design.png)](https://docs.vllm.ai/en/latest/assets/features/disagg_prefill/high_level_design.png)

The figure below shows how the worker connector works with the attention module to achieve layer-by-layer KV cache store and load:

[![Disaggregated prefilling workflow](https://docs.vllm.ai/en/latest/assets/features/disagg_prefill/workflow.png)](https://docs.vllm.ai/en/latest/assets/features/disagg_prefill/workflow.png)

Third-party contributions[¶](https://docs.vllm.ai/en/latest/features/disagg_prefill/#third-party-contributions "Permanent link")
--------------------------------------------------------------------------------------------------------------------------------

Disaggregated prefilling is highly related to infrastructure, so vLLM relies on third-party connectors for production-level disaggregated prefilling (and vLLM team will actively review and merge new PRs for third-party connectors).

We recommend three ways of implementations:

*   **Fully-customized connector**: Implement your own `Connector`, and call third-party libraries to send and receive KV caches, and many many more (like editing vLLM's model input to perform customized prefilling, etc.). This approach gives you the most control, but at the risk of being incompatible with future vLLM versions.
*   **Database-like connector**: Implement your own `LookupBuffer` and support the `insert` and `drop_select` APIs just like SQL.
*   **Distributed P2P connector**: Implement your own `Pipe` and support the `send_tensor` and `recv_tensor` APIs, just like `torch.distributed`.

October 3, 2026

Back to top