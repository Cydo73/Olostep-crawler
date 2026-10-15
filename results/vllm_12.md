MooncakeConnector Usage Guide - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/mooncake_connector_usage/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fmooncake_connector_usage%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fmooncake_connector_usage%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/mooncake_connector_usage.md "Edit this page")

# MooncakeConnector Usage Guide[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#mooncakeconnector-usage-guide "Permanent link")

## About Mooncake[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#about-mooncake "Permanent link")

Mooncake aims to enhance the inference efficiency of large language models (LLMs), especially in slow object storage environments, by constructing a multi-level caching pool on high-speed interconnected DRAM/SSD resources. Compared to traditional caching systems, Mooncake utilizes (GPUDirect) RDMA technology to transfer data directly in a zero-copy manner, while maximizing the use of multi-NIC resources on a single machine.

For more details about Mooncake, please refer to [Mooncake project](https://github.com/kvcache-ai/Mooncake) and [Mooncake documents](https://kvcache-ai.github.io/Mooncake/).

## Prerequisites[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#prerequisites "Permanent link")

### Installation[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#installation "Permanent link")

Install mooncake through pip: `uv pip install mooncake-transfer-engine-cuda13`.

vLLM defaults to CUDA 13. On a CUDA 12 environment install `mooncake-transfer-engine` instead — the two are the same release built against different CUDA majors, and the wrong one fails to import with `libcudart.so.<major>: cannot open shared object file`.

Refer to [Mooncake official repository](https://github.com/kvcache-ai/Mooncake) for more installation instructions

## Usage[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#usage "Permanent link")

### Prefiller Node (192.168.0.2)[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#prefiller-node-19216802 "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#__codelineno-0-1)vllm serve Qwen/Qwen2.5-7B-Instruct --port 8010 --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer"}'`

### Decoder Node (192.168.0.3)[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#decoder-node-19216803 "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#__codelineno-1-1)vllm serve Qwen/Qwen2.5-7B-Instruct --port 8020 --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer"}'`

### Proxy[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#proxy "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#__codelineno-2-1)python examples/disaggregated/mooncake_connector/mooncake_connector_proxy.py --prefill http://192.168.0.2:8010 --decode http://192.168.0.3:8020`

Now you can send requests to the proxy server through port 8000.

For multimodal Encode-Prefill-Decode (encoder embeddings rather than KV cache), see [ECMooncakeConnector Usage Guide](https://docs.vllm.ai/en/latest/features/mooncake_ec_connector_usage/).

## Environment Variables[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#environment-variables "Permanent link")

*   `VLLM_MOONCAKE_BOOTSTRAP_PORT`: Port for Mooncake bootstrap server
    
    *   Default: 8998
    *   Required only for prefiller instances
    *   For headless instances, must be the same as the master instance
    *   Each instance needs a unique port on its host; using the same port number across different hosts is fine
*   `VLLM_MOONCAKE_CONNECTOR_TIMEOUT`: Per-request timeout (in seconds) for MooncakeConnector HTTP calls to the bootstrap server, including prefiller worker registration at startup and metadata queries. (Optional)
    
    *   Default: 30.0
    *   Global rank 0 hosts the bootstrap server in the same process that mounts the Mooncake transfer engine's host segment, so a large `MOONCAKE_GLOBAL_SEGMENT_SIZE` can delay responses for several seconds during startup
    *   Raise this if bootstrap server timeout warnings appear on hosts with very large host-memory segments
    *   Bootstrap registration uses up to 3 attempts internally, with exponential backoff capped at 10 seconds; connection errors and timeouts are both retried
    *   Once registration attempts are exhausted the caller raises instead of blocking, so failures surface rather than hanging
    *   Metadata queries reuse the same timeout and 3-attempt limit, with a fixed 100ms delay between attempts. If all attempts fail, the error is logged and waiting queries are notified
*   `WITH_NVIDIA_PEERMEM`: Selects how mooncake registers GPU memory for RDMA. Read by mooncake, not vLLM.
    
    *   Default: 1, which uses `ibv_reg_mr()` and requires the `nvidia-peermem` kernel module to be loaded
    *   Set to 0 to use the DMA-BUF path, which does not need that module. Required on hosts where `nvidia-peermem` is not loaded, such as GB200
    *   With the container image, pass it at run time: `docker run -e WITH_NVIDIA_PEERMEM=0 ...`
    *   Symptom when left unset on such a host: `Failed to register memory <addr>: Bad address [14]` from `rdma_context.cpp`, and KV transfers fail
*   `VLLM_MOONCAKE_ABORT_REQUEST_TIMEOUT`: Timeout (in seconds) for automatically releasing the prefiller’s KV cache for a particular request. (Optional)
    
    *   Default: 480
    *   If a request is aborted and the decoder has not yet notified the prefiller, the prefill instance will release its KV-cache blocks after this timeout to avoid holding them indefinitely.

## KV Transfer Config[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#kv-transfer-config "Permanent link")

### KV Role Options[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#kv-role-options "Permanent link")

*   **kv\_producer**: For prefiller instances that generate KV caches
*   **kv\_consumer**: For decoder instances that consume KV caches from prefiller
*   **kv\_both**: Enables symmetric functionality where the connector can act as both producer and consumer. This provides flexibility for experimental setups and scenarios where the role distinction is not predetermined.

### kv\_connector\_extra\_config[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#kv_connector_extra_config "Permanent link")

*   **num\_workers**: Size of thread pool for one prefiller worker to transfer KV caches by mooncake. (default 10)
*   **mooncake\_protocol**: Mooncake connector protocol. (default "rdma")
*   **device\_name**: Comma-separated whitelist of RDMA devices (e.g. `"mlx5_0,mlx5_1"`) to restrict topology discovery to. Empty discovers every device. Useful on hosts exposing a mix of InfiniBand and RoCE ports, where both peers must settle on the same link layer.
*   **bootstrap\_server\_address**: Optional `"host:port"` of an already running Mooncake bootstrap server. All prefiller ranks register with this endpoint instead of launching an embedded server. The caller owns the server lifetime and must configure the proxy to use the same endpoint. The example proxy assumes the bootstrap server is on the prefiller API host; a different host requires a proxy that supplies that address in `remote_bootstrap_addr`. Omit this option to use the embedded server and `VLLM_MOONCAKE_BOOTSTRAP_PORT`.

## Example Scripts/Code[¶](https://docs.vllm.ai/en/latest/features/mooncake_connector_usage/#example-scriptscode "Permanent link")

Refer to these example scripts in the vLLM repository:

*   [run\_mooncake\_connector.sh](https://github.com/vllm-project/vllm/blob/main/examples/disaggregated/mooncake_connector/run_mooncake_connector.sh)
*   [mooncake\_connector\_proxy.py](https://github.com/vllm-project/vllm/blob/main/examples/disaggregated/mooncake_connector/mooncake_connector_proxy.py)

October 9, 2026

Back to top