MooncakeStoreConnector Usage Guide - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/mooncake_store_connector_usage/) to view docs for the latest stable release.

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
    
*   [Usage](#usage)
*   [Disk Offloading](#disk-offloading)
*   [Tenant Isolation](#tenant-isolation)
*   [Environment Variables](#environment-variables)
*   [KV Transfer Config](#kv-transfer-config)
*   [Notes](#notes)
*   [MoRIIOConnector Usage Guide](https://docs.vllm.ai/en/latest/moriio_connector_usage/)
*   [Multimodal Inputs](https://docs.vllm.ai/en/latest/multimodal_inputs/)
*   [NixlConnector Compatibility Matrix](https://docs.vllm.ai/en/latest/nixl_connector_compatibility/)
*   [NixlConnector Usage Guide](https://docs.vllm.ai/en/latest/nixl_connector_usage/)
*   [Per-Request Metrics](https://docs.vllm.ai/en/latest/per_request_metrics/)
*   [Preload](https://docs.vllm.ai/en/latest/preload/)
*   [Prompt Embedding Inputs](https://docs.vllm.ai/en/latest/prompt_embeds/)
*   [Reasoning Outputs](https://docs.vllm.ai/en/latest/reasoning_outputs/)
*   [Sleep Mode](https://docs.vllm.ai/en/latest/sleep_mode/)
*   [Structured Outputs](https://docs.vllm.ai/en/latest/structured_outputs/)
*   [Tool Calling](https://docs.vllm.ai/en/latest/tool_calling/)
*   [Text watermarking](https://docs.vllm.ai/en/latest/watermarking/)
*   [Quantization](https://docs.vllm.ai/en/latest/quantization/)
    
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

*   [Usage](#usage)
*   [Disk Offloading](#disk-offloading)
*   [Tenant Isolation](#tenant-isolation)
*   [Environment Variables](#environment-variables)
*   [KV Transfer Config](#kv-transfer-config)
*   [Notes](#notes)

[](https://github.com/vllm-project/vllm/edit/main/docs/features/mooncake_store_connector_usage.md "Edit this page")

# MooncakeStoreConnector Usage Guide[¶](#mooncakestoreconnector-usage-guide "Permanent link")

MooncakeStoreConnector is a KV cache connector that uses [MooncakeDistributedStore](https://github.com/kvcache-ai/Mooncake) as a shared KV cache pool. Unlike `MooncakeConnector` which does direct point-to-point KV transfer between prefiller and decoder, MooncakeStoreConnector enables KV cache offloading to an external distributed store, supporting:

*   **CPU/disk offloading**: Extend effective KV cache capacity by offloading to CPU memory or disk via Mooncake's transfer engine.
*   **Prefix caching across instances**: Hash-based deduplication allows multiple vLLM instances to share cached KV blocks through the store.
*   **Single-node and multi-node deployment**: Works both as a standalone KV cache extension and in disaggregated prefill-decode setups.

## Prerequisites[¶](#prerequisites "Permanent link")

### Install Mooncake[¶](#install-mooncake "Permanent link")

Install mooncake through pip:

`[](#__codelineno-0-1)uv pip install mooncake-transfer-engine`

Refer to the [Mooncake official repository](https://github.com/kvcache-ai/Mooncake) for more installation instructions and building from source.

### Start the Mooncake Master Server[¶](#start-the-mooncake-master-server "Permanent link")

The Mooncake master manages metadata and coordinates the distributed store. Start it before launching vLLM:

`[](#__codelineno-1-1)mooncake_master --port 50051`

Default ports:

*   RPC: 50051

Multiple vLLM instances can share the same master server.

### Configure Mooncake[¶](#configure-mooncake "Permanent link")

Create a JSON configuration file (e.g., `mooncake_config.json`):

`[](#__codelineno-2-1){   [](#__codelineno-2-2)  "mode": "embedded",  [](#__codelineno-2-3)  "metadata_server": "P2PHANDSHAKE",  [](#__codelineno-2-4)  "master_server_address": "127.0.0.1:50051",  [](#__codelineno-2-5)  "global_segment_size": "80GB",  [](#__codelineno-2-6)  "local_buffer_size": "4GB",  [](#__codelineno-2-7)  "protocol": "rdma",  [](#__codelineno-2-8)  "device_name": "",  [](#__codelineno-2-9)  "enable_offload": false [](#__codelineno-2-10)}`

*   `mode`: Topology selection. `"embedded"` (default, PR-40900 baseline) has each vLLM rank contribute `global_segment_size` to the pool in-process. `"standalone-store"` makes ranks pure requesters — an external `mooncake_client` process owns the CPU pool and (optionally) the SSD tier.
*   `protocol`: Use `"rdma"` for best performance. `"tcp"` works as a fallback.
*   `global_segment_size`: CPU memory contributed to the distributed pool (per GPU). Must be `> 0` in `embedded` mode and `0` in `standalone-store` mode.
*   `local_buffer_size`: Private buffer for this node's own operations (per GPU).
*   `enable_offload`: When `true`, vLLM allocates a DirectIO staging buffer so large prefills do not exceed the owner's SSD-write budget. Set this together with the matching `--enable_offload=true` flag on `mooncake_master` and on the external `mooncake_client` (if any).
*   `tenant_id`: Optional Mooncake tenant namespace. Producers and consumers that should share store data must use the same tenant id. Default: `"default"`.

Set the config path via environment variable:

`[](#__codelineno-3-1)export MOONCAKE_CONFIG_PATH=/path/to/mooncake_config.json`

## Usage[¶](#usage "Permanent link")

### Single-Node KV Cache Offloading[¶](#single-node-kv-cache-offloading "Permanent link")

Use MooncakeStoreConnector to offload KV cache to CPU memory, extending the effective cache size:

`[](#__codelineno-4-1)MOONCAKE_CONFIG_PATH=mooncake_config.json \ [](#__codelineno-4-2)vllm serve meta-llama/Llama-3.1-8B-Instruct \     [](#__codelineno-4-3)    --kv-transfer-config '{"kv_connector":"MooncakeStoreConnector","kv_role":"kv_both"}'`

### Disaggregated Prefill-Decode (XpYd)[¶](#disaggregated-prefill-decode-xpyd "Permanent link")

In disaggregated prefill-decode mode, use [`MultiConnector`](https://docs.vllm.ai/en/api/vllm/distributed/kv_transfer/kv_connector/v1/multi_connector/#vllm.distributed.kv_transfer.kv_connector.v1.multi_connector.MultiConnector "            MultiConnector") to combine `MooncakeConnector` (point-to-point KV transfer) with [`MooncakeStoreConnector`](https://docs.vllm.ai/en/api/vllm/distributed/kv_transfer/kv_connector/v1/mooncake/store/connector/#vllm.distributed.kv_transfer.kv_connector.v1.mooncake.store.connector.MooncakeStoreConnector "            MooncakeStoreConnector") (shared KV cache pool). This enables both direct P2P transfer between prefiller and decoder, and cross-instance prefix cache sharing via the distributed store. **Prefiller Node:**

`[](#__codelineno-5-1)MOONCAKE_CONFIG_PATH=mooncake_config.json \ [](#__codelineno-5-2)VLLM_MOONCAKE_BOOTSTRAP_PORT=50052 \ [](#__codelineno-5-3)vllm serve meta-llama/Llama-3.1-8B-Instruct \     [](#__codelineno-5-4)    --port 8100 \    [](#__codelineno-5-5)    --kv-transfer-config '{        [](#__codelineno-5-6)        "kv_connector": "MultiConnector",        [](#__codelineno-5-7)        "kv_role": "kv_producer",        [](#__codelineno-5-8)        "kv_connector_extra_config": {            [](#__codelineno-5-9)            "connectors": [                [](#__codelineno-5-10)                {                    [](#__codelineno-5-11)                    "kv_connector": "MooncakeConnector",                    [](#__codelineno-5-12)                    "kv_role": "kv_producer"                [](#__codelineno-5-13)                },                [](#__codelineno-5-14)                {                    [](#__codelineno-5-15)                    "kv_connector": "MooncakeStoreConnector",                    [](#__codelineno-5-16)                    "kv_role": "kv_both"                [](#__codelineno-5-17)                }            [](#__codelineno-5-18)            ]        [](#__codelineno-5-19)        }    [](#__codelineno-5-20)    }'`

**Decoder Node:**

`[](#__codelineno-6-1)MOONCAKE_CONFIG_PATH=mooncake_config.json \ [](#__codelineno-6-2)VLLM_MOONCAKE_BOOTSTRAP_PORT=50053 \ [](#__codelineno-6-3)vllm serve meta-llama/Llama-3.1-8B-Instruct \     [](#__codelineno-6-4)    --port 8200 \    [](#__codelineno-6-5)    --kv-transfer-config '{        [](#__codelineno-6-6)        "kv_connector": "MultiConnector",        [](#__codelineno-6-7)        "kv_role": "kv_consumer",        [](#__codelineno-6-8)        "kv_connector_extra_config": {            [](#__codelineno-6-9)            "connectors": [                [](#__codelineno-6-10)                {                    [](#__codelineno-6-11)                    "kv_connector": "MooncakeConnector",                    [](#__codelineno-6-12)                    "kv_role": "kv_consumer"                [](#__codelineno-6-13)                },                [](#__codelineno-6-14)                {                    [](#__codelineno-6-15)                    "kv_connector": "MooncakeStoreConnector",                    [](#__codelineno-6-16)                    "kv_role": "kv_consumer"                [](#__codelineno-6-17)                }            [](#__codelineno-6-18)            ]        [](#__codelineno-6-19)        }    [](#__codelineno-6-20)    }'`

To also offload newly completed decode KV blocks, add the following extra configuration to the decoder's [`MooncakeStoreConnector`](https://docs.vllm.ai/en/api/vllm/distributed/kv_transfer/kv_connector/v1/mooncake/store/connector/#vllm.distributed.kv_transfer.kv_connector.v1.mooncake.store.connector.MooncakeStoreConnector "            MooncakeStoreConnector") entry.

When decode processing starts, the consumer checks the block-aligned prompt prefix and fills any blocks missing from the Store. Subsequent saves append newly completed decode blocks. This keeps a complete, reusable prefix in the Store. It also covers prompt KV delivered directly by `MooncakeConnector`.

`[](#__codelineno-7-1){     [](#__codelineno-7-2)    "kv_connector_extra_config": {        [](#__codelineno-7-3)        "save_decode_cache": true    [](#__codelineno-7-4)    } [](#__codelineno-7-5)}`

#### Sharing one Store across multiple Prefill TP sizes[¶](#sharing-one-store-across-multiple-prefill-tp-sizes "Permanent link")

Heterogeneous-TP sharing normally uses a fixed `store_tp_size`. When several prefillers use different TP sizes, opt in to a common Store TP derived from their least common multiple:

`[](#__codelineno-8-1){     [](#__codelineno-8-2)    "kv_connector_extra_config": {        [](#__codelineno-8-3)        "enable_store_tp_lcm": true,        [](#__codelineno-8-4)        "prefill_tp_sizes": [4, 2]    [](#__codelineno-8-5)    } [](#__codelineno-8-6)}`

Every prefiller and decoder that shares these entries must use the same list. The example selects Store TP 4: a TP4 endpoint maps each rank to one Store shard, while TP2 endpoints map each rank to two Store shards. Runtime TP sizes remain unchanged. A decoder configured with `"save_decode_cache": true` uses the same Store TP for decode KV from every prefiller.

The list may contain positive integer TP sizes. Sharing requires a Store TP that is at least the local TP and divisible by it, an LBHNC or LBNHC local KV cache, and the existing topology and KV-head constraints. The Store namespace includes the attention backend's selected layout. Different layouts use separate Store entries. Malformed lists and unsupported endpoints use an isolated rank-local key layout. When `enable_store_tp_lcm` is absent or false, `prefill_tp_sizes` has no effect and the existing `store_tp_size` behavior is unchanged.

**Proxy:**

A disaggregation proxy routes requests between prefiller and decoder nodes. When `MooncakeConnector` is also used for direct P2P transfer, refer to its [usage guide](https://docs.vllm.ai/en/latest/mooncake_connector_usage/) for proxy setup details.

### Disk Offloading[¶](#disk-offloading "Permanent link")

Disk offloading is most commonly run in `standalone-store` mode: an external `mooncake_client` process owns the CPU pool and the SSD tier, and each vLLM rank is a pure requester. This avoids per-rank duplication of the SSD pool and keeps DirectIO budget tracking on a single process.

Three things need to be aligned for end-to-end disk offloading:

1.  **`mooncake_master`** is started with `--enable_offload=true`.
2.  **`mooncake_client`** (the owner) is started with `--enable_offload=true` plus an SSD path via `MOONCAKE_OFFLOAD_FILE_STORAGE_PATH`.
3.  **vLLM-side** sets `"enable_offload": true` in the JSON config file (this is read by the connector and is **not** an environment variable).

Example `mooncake_config.json` for the vLLM side:

`[](#__codelineno-9-1){   [](#__codelineno-9-2)  "mode": "standalone-store",  [](#__codelineno-9-3)  "metadata_server": "P2PHANDSHAKE",  [](#__codelineno-9-4)  "master_server_address": "127.0.0.1:50051",  [](#__codelineno-9-5)  "global_segment_size": 0,  [](#__codelineno-9-6)  "local_buffer_size": "4GB",  [](#__codelineno-9-7)  "protocol": "rdma",  [](#__codelineno-9-8)  "device_name": "mlx5_0",  [](#__codelineno-9-9)  "enable_offload": true [](#__codelineno-9-10)}`

Steer this rank to the local owner segment with:

`[](#__codelineno-10-1)export MOONCAKE_PREFERRED_SEGMENT=127.0.0.1:50053`

The owner's SSD directory, on-disk eviction policy, and the DirectIO staging buffer size are controlled on the `mooncake_client` side via the standard Mooncake environment variables (`MOONCAKE_OFFLOAD_FILE_STORAGE_PATH`, `MOONCAKE_BUCKET_EVICTION_POLICY`, `MOONCAKE_USE_URING`, `MOONCAKE_OFFLOAD_LOCAL_BUFFER_SIZE_BYTES`, `MOONCAKE_OFFLOAD_TOTAL_SIZE_LIMIT_BYTES`, etc.). Those are independent of the vLLM JSON config.

### Tenant Isolation[¶](#tenant-isolation "Permanent link")

Set `tenant_id` in the Mooncake JSON config when different vLLM deployments should use separate Mooncake tenant namespaces:

`[](#__codelineno-11-1){   [](#__codelineno-11-2)  "mode": "embedded",  [](#__codelineno-11-3)  "metadata_server": "P2PHANDSHAKE",  [](#__codelineno-11-4)  "master_server_address": "127.0.0.1:50051",  [](#__codelineno-11-5)  "global_segment_size": "80GB",  [](#__codelineno-11-6)  "local_buffer_size": "4GB",  [](#__codelineno-11-7)  "protocol": "rdma",  [](#__codelineno-11-8)  "device_name": "",  [](#__codelineno-11-9)  "enable_offload": false,  [](#__codelineno-11-10)  "tenant_id": "tenant-a" [](#__codelineno-11-11)}`

Strict isolation requires a Mooncake master started with `--enable_multi_tenants=true` and a tenant quota policy that registers each tenant. Non-default `tenant_id` also requires a Mooncake version whose `MooncakeDistributedStore.setup()` accepts the `tenant_id` parameter. In `standalone-store` mode, start the external `mooncake_client` with the matching tenant id because that process owns the real store client.

## Environment Variables[¶](#environment-variables "Permanent link")

Variable

Description

Default

`MOONCAKE_CONFIG_PATH`

Path to Mooncake JSON config file

(required)

`VLLM_MOONCAKE_BOOTSTRAP_PORT`

Bootstrap port for MooncakeConnector P2P transfer (disagg mode only)

8998

`MOONCAKE_PREFERRED_SEGMENT`

Pin this rank's replicas to a specific owner segment (`host:port`); used in `standalone-store` mode

—

`MOONCAKE_REQUESTER_LOCAL_HOSTNAME`

Override the hostname the vLLM rank registers with Mooncake as a requester. Defaults to the rank's resolved IP.

—

`VLLM_MOONCAKE_STORE_TIER_LOG`

When `1`, logs a per-batch tier summary (memory vs disk hits) for observability

disabled

`VLLM_MOONCAKE_DISK_STAGING_USABLE_RATIO`

Fraction of the owner's DirectIO staging buffer that the requester will fill in a single `batch_get_into_multi_buffers` call. Lower → more conservative pre-split, more round trips.

0.9

## KV Transfer Config[¶](#kv-transfer-config "Permanent link")

### KV Role Options[¶](#kv-role-options "Permanent link")

*   **kv\_producer**: For instances that store KV caches to the pool.
*   **kv\_consumer**: For instances that load KV caches from the pool.
*   **kv\_both**: The instance both stores and loads KV caches. Use this for single-node CPU offloading or prefiller instances.

### kv\_connector\_extra\_config[¶](#kv_connector_extra_config "Permanent link")

*   `load_async` (bool): Enable asynchronous loading for better compute-I/O overlap. Default: `true`.
*   `lookup_async` (bool): Run the external prefix-cache lookup on a background thread so it never blocks the scheduler step. The request is held until the in-flight lookup completes, then resumed on a later step. Default: `false`.
*   `lookup_rpc_port` (int): Custom port for the ZMQ lookup RPC socket. Default: `0`.
*   `cache_prefix` (str): Namespace prepended to every store key. Lets separate deployments share one Mooncake master without polluting each other — instances configured with different prefixes never see each other's cached blocks, even for identical prompts. All instances that should share a prefix cache must use the same value. Default: `""` (no prefix; keys are byte-identical to the unprefixed format).
*   `save_decode_cache` (bool): Enable offloading decode tokens' KV cache. A `kv_consumer` does not save during prefill; when decode starts, it fills any missing block-aligned prompt prefix before appending completed decode blocks. Default: `false`.
*   `store_tp_size` (int): Common Store TP for endpoints with different local TP sizes. It supports LBHNC and LBNHC local KV caches, with `store_tp_size >= local_tp_size` and `store_tp_size % local_tp_size == 0`. The current topology is one full-attention cache group, PCP/DCP disabled, and cross-layer blocks disabled. For GQA and MHA, the total KV-head count must be divisible by `store_tp_size`. Store shards contain fixed global KV-head ranges in the local layout. Shared endpoints use the same KV cache layout, pipeline-parallel size, and Store TP. The Store namespace includes the layout and PP size. Unsupported configurations use a topology-specific rank-local namespace.

LBHNC/HND is strongly recommended for TP-sharded Store when supported. LBNHC/NHD creates many transfer segments and may significantly reduce PUT/GET performance.

For example, with prefill TP 4, decode TP 2, and eight KV heads, set `store_tp_size` to 4 on both instances. Each decode rank reads and writes two of the four Store shards.

MQA with one total KV head uses a replicated-head layout. For the supported prefill TP 4 to decode TP 2 case, every rank uses the same rank-0 key namespace. The four prefill replicas stripe block PUTs so each object is stored once, while both decode ranks GET every block into their local KV replica. `store_tp_size` does not appear in MQA keys, so identical MQA objects written at different store TP sizes share the same pool entry when PP sizes match.

Tensor-parallel collectives and low-precision arithmetic are not bitwise invariant across TP sizes, so heterogeneous-TP reuse does not guarantee the same greedy output as recomputing the prefix at the decode TP size.

## Notes[¶](#notes "Permanent link")

### Reproducible Block Hashes Across Processes[¶](#reproducible-block-hashes-across-processes "Permanent link")

The [`MooncakeStoreConnector`](https://docs.vllm.ai/en/api/vllm/distributed/kv_transfer/kv_connector/v1/mooncake/store/connector/#vllm.distributed.kv_transfer.kv_connector.v1.mooncake.store.connector.MooncakeStoreConnector "            MooncakeStoreConnector") relies on consistent block hashes across all vLLM processes sharing the distributed store. Block hashes chain from `NONE_HASH`, which is derived from a fixed default seed, so identical prompts produce identical block hashes across processes by default — enabling cross-process prefix cache hits without extra configuration.

The exception is the non-cryptographic `xxhash`/`xxhash_cbor` values of `--prefix-caching-hash-algo`, which seed `NONE_HASH` randomly per process; sharing a store with those requires `PYTHONHASHSEED`.

To use a custom shared seed, set the same `PYTHONHASHSEED` on every instance that shares the store (DP ranks, separate prefiller/decoder nodes, and any other vLLM process pointed at the same Mooncake store):

`[](#__codelineno-12-1)PYTHONHASHSEED=<shared-value> vllm serve ...`

September 1, 2026

Back to top