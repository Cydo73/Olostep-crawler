KV Offloading Usage Guide - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/kv_offloading_usage/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fkv_offloading_usage%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fkv_offloading_usage%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/kv_offloading_usage.md "Edit this page")

# KV Offloading Usage Guide[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#kv-offloading-usage-guide "Permanent link")

This guide covers configuration of the [`OffloadingConnector`](https://docs.vllm.ai/en/latest/features/disagg_prefill/), which extends the prefix cache by offloading completed KV blocks to slower but larger tiers (CPU host memory, plus optional secondary tiers) as they are produced. Hits in the offload tiers are promoted back to GPU on demand. Transfers between GPU and CPU use DMA (`cudaMemcpyAsync`) and run asynchronously alongside model computation, so offloading adds minimal CPU- and GPU-core overhead.

Note

The `OffloadingConnector` currently supports CUDA, ROCm, and XPU only.

## Overview[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#overview "Permanent link")

Two specs are available, selected by the `spec_name` key in `kv_connector_extra_config`:

*   `CPUOffloadingSpec` (default): single CPU tier. Completed GPU blocks are copied into pinned host memory.
*   [`TieringOffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/spec/#vllm.v1.kv_offload.tiering.spec.TieringOffloadingSpec "            TieringOffloadingSpec"): multi-tier. A CPU primary tier plus one or more secondary tiers.

Only the CPU primary tier has direct GPU access. Secondary tiers cannot read from or write to GPU memory; all GPU↔secondary transfers are staged through the CPU primary tier.

## Per-request load control[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#per-request-load-control "Permanent link")

Individual requests can cap how many tokens are loaded from offloaded storage by setting `max_load_tokens` in `kv_transfer_params`. The cap applies to tokens beyond those already available in the GPU prefix cache. Set it to `0` to disable external loading for the request:

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-0-1){   [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-0-2)  "kv_transfer_params": {    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-0-3)    "max_load_tokens": 0  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-0-4)  } [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-0-5)}`

GPU prefix-cache reuse remains enabled, and tokens beyond the aligned load cap are recomputed. Omitting the field leaves loading uncapped. The value must be a non-negative integer; invalid values are ignored. Positive caps are rounded down to a boundary supported by the configured KV cache groups. Offloading remains enabled unless it is controlled separately with `max_offload_tokens`.

Warning

`max_load_tokens` is experimental and subject to change.

`kv_load_tiers` continues to select secondary tiers. CPU is always included: it can satisfy a resident hit directly and is the required staging tier for secondary-to-GPU loads. Consequently, an empty tier list allows CPU hits but does not query any secondary tier.

## Terminology: Chunks[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#terminology-chunks "Permanent link")

The unit of operation is a **chunk** — a fixed-size piece of KV data covering a group of tokens. By default, a chunk maps to a single accelerator block. A configurable `blocks_per_chunk` parameter allows larger chunks, yielding larger I/Os to the host and secondary tiers.

## Single-Tier Setup (CPU Only)[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#single-tier-setup-cpu-only "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-1)vllm serve <model> \   [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-2)  --kv-transfer-config '{    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-3)    "kv_connector": "OffloadingConnector",    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-4)    "kv_role": "kv_both",    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-5)    "kv_connector_extra_config": {      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-6)      "block_size": 64,      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-7)      "cpu_bytes_to_use": 1000000000    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-8)    }  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-1-9)  }'`

## Multi-Tier Setup[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#multi-tier-setup "Permanent link")

Set `spec_name` to `"TieringOffloadingSpec"` and supply a `secondary_tiers` list. Each entry is a dict with a required `type` key plus tier-specific fields (and an optional `module_path` for out-of-tree tiers). The list is ordered: tier 0 is consulted before tier 1, and so on. See [Secondary Tiers](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#secondary-tiers) for tier-specific keys.

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-1)vllm serve <model> \   [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-2)  --kv-transfer-config '{    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-3)    "kv_connector": "OffloadingConnector",    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-4)    "kv_role": "kv_both",    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-5)    "kv_connector_extra_config": {      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-6)      "spec_name": "TieringOffloadingSpec",      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-7)      "cpu_bytes_to_use": 10737418240,      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-8)      "block_size": 16,      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-9)      "eviction_policy": "lru",      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-10)      "secondary_tiers": [        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-11)        {          [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-12)          "type": "fs",          [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-13)          "root_dir": "/mnt/kv_cache",          [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-14)          "n_read_threads": 32,          [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-15)          "n_write_threads": 16        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-16)        }      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-17)      ]    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-18)    }  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-2-19)  }'`

## `kv_connector_extra_config` Reference[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#kv_connector_extra_config-reference "Permanent link")

Key

Required

Default

Scope

Notes

`spec_name`

no

`CPUOffloadingSpec`

both

Set to [`TieringOffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/spec/#vllm.v1.kv_offload.tiering.spec.TieringOffloadingSpec "            TieringOffloadingSpec") for multi-tier.

`cpu_bytes_to_use`

yes

—

both

Total bytes of host memory reserved for the CPU tier across all workers (not per-worker).

`block_size`

no

GPU block size

both

Offloaded block size in tokens; must be a multiple of the GPU block size. Mutually exclusive with `blocks_per_chunk`.

`blocks_per_chunk`

no

`1`

both

Offloaded chunk size in GPU blocks; must be > 0. Alternative to `block_size` for models whose KV cache groups have different block sizes.

`eviction_policy`

no

`lru`

both

Primary tier policy: built-in `lru`/`arc`, or a custom [`CachePolicy`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/cpu/policies/base/#vllm.v1.kv_offload.cpu.policies.base.CachePolicy "            CachePolicy") name (see [Custom Eviction Policies](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#custom-eviction-policies)).

`cache_policy_module_path`

no

—

both

Python import path for a custom [`CachePolicy`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/cpu/policies/base/#vllm.v1.kv_offload.cpu.policies.base.CachePolicy "            CachePolicy") not in the built-in registry. Required only when `eviction_policy` is not built-in and wasn't pre-registered via [`CachePolicyFactory`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/cpu/policies/factory/#vllm.v1.kv_offload.cpu.policies.factory.CachePolicyFactory "            CachePolicyFactory") (advanced).

`store_threshold`

no

`0`

single-tier

Min lookups before a block is offloaded. Values ≥ 2 are rejected by [`TieringOffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/spec/#vllm.v1.kv_offload.tiering.spec.TieringOffloadingSpec "            TieringOffloadingSpec").

`max_tracker_size`

no

`64000`

single-tier

Max entries in the lookup tracker.

`secondary_tiers`

no

`[]`

multi-tier

List of secondary tier configs (see below).

`tier_poll_interval_s`

no

`0.001`

multi-tier

Pause between tier-poll rounds for tiers that must be serviced between engine steps (currently `p2p`). See [Threading model](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#threading-model). Set to `0` to disable the thread and service those tiers once per engine step instead.

`offload_prompt_only`

no

`true`

both

If `true`, only prompt (prefill) blocks are offloaded; decode blocks are skipped.

`self_describing_kv_events`

no

`false`

both

Opt-in. When `true` _and_ KV cache events are enabled (`--kv-events-config` with `enable_kv_cache_events`), the connector emits self-describing block-granular `BlockStored`/`BlockRemoved` payloads (constituent block hashes, whole-chunk `token_ids`, per-block `block_size`, parent hash, LoRA + group/cache-spec metadata) instead of the placeholder fallback, so external KV-event consumers can index offloaded blocks. Inert unless events are enabled. With [`TieringOffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/spec/#vllm.v1.kv_offload.tiering.spec.TieringOffloadingSpec "            TieringOffloadingSpec"), a CPU promotion is self-describing when a local request observes its primary-tier `HIT` before event translation; otherwise its stored event may retain the placeholder, while a later `HIT` can backfill metadata for removal. Pending-removal/re-promotion races and externally initiated promotions may also produce placeholders, and consumers must ignore removals for unknown hashes. Partial recurrent tails emit the hash-aligned portion from the physical block start through the tail boundary. Other sliding-window/SSM chunks keep the placeholder fallback. In chunk mode (`block_size` > GPU block size, or `blocks_per_chunk` > 1), overlapping chunks re-announce shared per-block hashes, so consumers must reference-count (deduplicate) repeated store/remove announcements.

`spec_module_path`

no

—

both

Python import path for a custom [`OffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/base/#vllm.v1.kv_offload.base.OffloadingSpec "            OffloadingSpec") not in the built-in registry. Required only when `spec_name` is not built-in (advanced).

## Info Metric Labels[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#info-metric-labels "Permanent link")

The connector publishes one Prometheus gauge, `vllm:kv_offload_config_info`, and always sets it to 1. The labels hold static facts of the offloading configuration, so a user reads the resolved numbers instead of the launch flags. The gauge appears from the first scheduler step, so an idle engine exposes no series. Each engine reports its own configuration, and not the instance total.

The gauge holds one series for each configuration that the manager reports. A manager that holds one configuration gives one series. A manager that holds several adds a label of its own, which tells the series apart.

Label

Declared by

Meaning

Notes

`tier`

[`TieringOffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/spec/#vllm.v1.kv_offload.tiering.spec.TieringOffloadingSpec "            TieringOffloadingSpec")

The tier that this series reports.

`<index>:<type>`. Index `0` is the CPU primary tier, and a secondary tier index starts at 1. `<type>` is the `type` key of the tier config, such as `1:fs`.

`cpu_num_chunks`

`CPUOffloadingSpec` or [`TieringOffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/spec/#vllm.v1.kv_offload.tiering.spec.TieringOffloadingSpec "            TieringOffloadingSpec")

Chunk slots in the CPU tier.

Chunks, not GPU blocks. `cpu_bytes_to_use` divided by the bytes of one chunk.

The spec declares the label names in the API server process, and the manager fills the values in the engine process. The names of every series bind once, at the declaration. A label that one series owns reads empty on every other series.

`CPUOffloadingSpec` publishes `cpu_num_chunks` on its one series. [`TieringOffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/spec/#vllm.v1.kv_offload.tiering.spec.TieringOffloadingSpec "            TieringOffloadingSpec") publishes it on the `0:primary` series. For a worked example of a secondary tier, the `example` tier publishes one label, `example_info`.

A manager adds a label with `config_info_keys()` of its spec and `config_info()` of its own class. A name that a manager fills and the spec does not declare is dropped, and the engine log then holds one warning line.

## Custom Eviction Policies[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#custom-eviction-policies "Permanent link")

`eviction_policy` resolves through [`CachePolicyFactory`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/cpu/policies/factory/#vllm.v1.kv_offload.cpu.policies.factory.CachePolicyFactory "            CachePolicyFactory") (`vllm/v1/kv_offload/cpu/policies/factory.py`), which pre-registers the built-in `lru` and `arc` policies.

### Out-of-tree (recommended)[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#out-of-tree-recommended "Permanent link")

Implement [`CachePolicy`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/cpu/policies/base/#vllm.v1.kv_offload.cpu.policies.base.CachePolicy "            CachePolicy") (`vllm/v1/kv_offload/cpu/policies/base.py`) in your own package — no vLLM fork or patch required — and point `kv_connector_extra_config` at it directly:

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-3-1){   [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-3-2)  "cpu_bytes_to_use": 10737418240,  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-3-3)  "eviction_policy": "MyCachePolicy",  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-3-4)  "cache_policy_module_path": "my_package.my_module" [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-3-5)}`

`eviction_policy` is checked against the built-in registry first; if it isn't a registered name, vLLM imports `cache_policy_module_path` and looks up `eviction_policy` as a class name in that module — the same fallback `spec_module_path` provides for a custom [`OffloadingSpec`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/base/#vllm.v1.kv_offload.base.OffloadingSpec "            OffloadingSpec"). No import or registration call needs to run before the server starts.

### Registering a friendly short name (in-process only)[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#registering-a-friendly-short-name-in-process-only "Permanent link")

If you control the process that constructs the vLLM engine (e.g. an embedding application), you can register a short name once at startup instead of repeating the module path in every config:

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-4-1)from vllm.v1.kv_offload.cpu.policies.factory import CachePolicyFactory [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-4-2)[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-4-3)CachePolicyFactory.register_cache_policy("my_policy", "my_package.my_module", "MyCachePolicy")`

Then set `"eviction_policy": "my_policy"` in `kv_connector_extra_config`, the same as `"lru"`/`"arc"`. This only takes effect within the process that ran the `register_cache_policy` call — it does not help when the server is launched as a separate process (e.g. via the `vllm serve` CLI), where the out-of-tree `cache_policy_module_path` config above is the only option.

## Secondary Tiers[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#secondary-tiers "Permanent link")

Each entry in `secondary_tiers` is a dict with a required `type` field plus tier-specific fields.

The filesystem and object-store tiers can publish hash-only `BlockStored` KV events for blocks they successfully store. Both tiers use the coarse-grained wire medium value `STORAGE`; the medium does not distinguish filesystem from object-store storage. To recover location semantics, set the optional `locality` field (`LOCAL` / `REMOTE`) on the tier entry — that field, not the medium, tells consumers whether the tier's blocks are local to the publishing vLLM instance. Set `enable_kv_events: true` in the tier's entry to opt in; events are published only when KV cache events are also enabled globally via `--kv-events-config`.

Set the optional `locality` tier field to `LOCAL` or `REMOTE` to describe the tier's storage location relative to the publishing vLLM instance. `LOCAL` marks storage local to that instance, while `REMOTE` marks storage that is not local to it. When the setting is omitted, locality is unspecified. vLLM does not infer it from the tier type, so an `obj` tier is not implicitly `REMOTE`. A KV event includes `locality` only when the tier explicitly configures it. This metadata describes the tier property without implying that a consumer can already route requests to its blocks.

### Threading model[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#threading-model "Permanent link")

Tier methods run in the scheduler process, under the tiering manager's lock, so they are never entered concurrently. They are not always called from the same thread, though.

Most tiers only ever see the scheduler thread, which holds the lock for the length of one engine step. A tier whose counterpart is not driven by the engine — the `p2p` tier, answering a remote peer — needs servicing while the engine is busy running the model, because otherwise a peer's lookup or fetch waits for the next step boundary. On a saturated rank that wait can be seconds, dwarfing the transfer it gates. Such tiers set `tolerates_off_thread_polling`, and the tiering manager runs one tier-poll thread that, once per `tier_poll_interval_s`, polls them for finished jobs and lets them serve external requests. A tier that implements `serve_external_requests()` without setting the flag is served once per engine step only.

Two consequences worth knowing:

*   Any tier can be reached from that thread indirectly, because serving a peer looks keys up through the tiering manager, which fans out to the other tiers. Tier state must therefore not assume a particular thread, only that the manager lock is held.
*   Work the thread deliberately leaves alone is batched per step: a promotion it initiates is submitted at the next `on_schedule_end()`, not immediately.

Setting `tier_poll_interval_s` to `0` disables the thread; opted-in tiers then get serviced once per engine step, as they were before it existed.

### Filesystem (FS)[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#filesystem-fs "Permanent link")

The filesystem tier (`type: "fs"`) writes blocks to a filesystem directory.

Key

Required

Default

Notes

`type`

yes

—

Must be `fs`.

`root_dir`

yes

—

Base directory; vLLM creates subdirectories beneath it (see [On-Disk Layout](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#on-disk-layout)).

`n_read_threads`

no

`16`

Read-priority I/O threads (load path).

`n_write_threads`

no

`16`

Write-priority I/O threads (store path).

`enable_kv_events`

no

`false`

Publish `BlockStored` KV events (medium `STORAGE`) for successfully stored blocks. Requires KV cache events to be enabled globally.

`locality`

no

unspecified

`LOCAL` or `REMOTE` relative to the publishing vLLM instance. Included in the tier's KV events only when explicitly configured.

Each thread group prefers its own queue but pulls from the other when its primary queue is empty, so a write-heavy or read-heavy burst won't leave the off-priority queue waiting. Size the totals to your storage's effective concurrency.

#### On-Disk Layout[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#on-disk-layout "Permanent link")

Under `root_dir`, vLLM creates a subdirectory `<model>_<digest>`, where `<model>` is the model name with `/` replaced by `_` (so HuggingFace IDs like `meta-llama/Llama-3-8B` don't nest), and `<digest>` is a short SHA256 prefix derived from the run configuration (model, block size, parallelism, dtype, etc.). Runs with the same configuration share the same subdirectory; runs with different configurations live side-by-side under the same `root_dir` without colliding.

Inside that subdirectory, blocks are sharded across hash-prefix subdirectories to limit directory fan-out:

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-5-1)<root_dir>/   [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-5-2)  <model>_<digest>/    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-5-3)    config.json  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-5-4)  <model>_<digest>_r<rank>/    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-5-5)    <hhh>/                    # first 3 hex chars of the block hash      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-5-6)      <hh>_g<group_idx>/      # next 2 hex chars + KV cache group index        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-5-7)        <hash_hex>.bin        # full block hash (in hex)`

`config.json` records the run (block size, number of KV groups, etc.) and is written on first start. Each rank writes blocks under its own `_r<rank>` sibling directory, so multiple ranks can safely share the same `root_dir`.

#### Cross-Process Sharing[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#cross-process-sharing "Permanent link")

KV cache sharing between multiple vLLM instances using the same `root_dir` (e.g., via a shared PVC) works by default: `NONE_HASH` (the chain-hash seed for block content hashes) is derived from a fixed default seed, so identical token content produces identical block filenames across instances. To use a custom shared seed instead, set the `PYTHONHASHSEED` environment variable to the same value on every instance.

The exception is the non-cryptographic `xxhash` and `xxhash_cbor` values of `--prefix-caching-hash-algo`, which seed `NONE_HASH` randomly per process so the seed stays unpredictable. Sharing a cache across instances with those algorithms requires setting the same `PYTHONHASHSEED` on every instance.

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-6-1)PYTHONHASHSEED=<shared-value> vllm serve ...`

### Object Store (OBJ)[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#object-store-obj "Permanent link")

The object-store tier (`type: "obj"`) offloads blocks to an S3-compatible object store through the NIXL OBJ backend.

Key

Required

Default

Notes

`type`

yes

—

Must be `obj`.

`store_config`

yes

—

Object store connection parameters (see below).

`prefix`

no

`""`

Key prefix prepended to all object keys.

`io_threads`

no

`4`

Number of NIXL OBJ backend I/O threads.

`enable_kv_events`

no

`false`

Publish `BlockStored` KV events (medium `STORAGE`) for successfully stored blocks. Requires KV cache events to be enabled globally.

`locality`

no

unspecified

`LOCAL` or `REMOTE` relative to the publishing vLLM instance. Included in the tier's KV events only when explicitly configured.

`store_config` fields:

Key

Required

Default

Notes

`bucket`

yes

—

Bucket name.

`endpoint_override`

yes

—

Object store endpoint host; the URL scheme is set separately via `scheme`.

`scheme`

no

`http`

`http` or `https`.

`access_key`, `secret_key`, `session_token`

no

`""`

Explicit credentials. When left empty, the NIXL OBJ plugin falls back to the AWS SDK default credential provider chain (IAM roles, environment variables, credential files), which enables workload-identity auth on Kubernetes.

`region`

no

`""`

Bucket region, if the endpoint requires one.

`ca_bundle`

no

`""`

CA bundle path for TLS verification.

Object keys follow the same run-configuration digest scheme as the filesystem tier (see [On-Disk Layout](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#on-disk-layout)) and are stored under the optional `prefix`. The [Cross-Process Sharing](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#cross-process-sharing) behavior applies to shared buckets as well, so instances sharing a bucket produce identical keys for identical content; set a shared `PYTHONHASHSEED` if you want a custom seed. At startup the tier probes object store connectivity and fails fast with a configuration error if the bucket is unreachable.

### P2P (Including P/D)[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#p2p-including-pd "Permanent link")

The P2P tier (`type: "p2p"`) shares completed KV blocks between vLLM instances over RDMA via NIXL. Each instance binds a control socket on `host:port` and exchanges blocks directly with peers — no shared filesystem required.

Block content hashes must match across instances for peers to exchange blocks (see [Cross-Process Sharing](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#cross-process-sharing)). This works by default via the deterministic `NONE_HASH` seed, so setting `PYTHONHASHSEED` is optional. If you do set it, it must be the same value on all nodes. Each peer's effective seed is verified during the connect handshake — a peer advertising a different seed is rejected. With the `xxhash`/`xxhash_cbor` algorithms the seed is random per process, so `PYTHONHASHSEED` must be set on every peer or the handshake rejects them.

Key

Required

Default

Notes

`type`

yes

—

Must be `p2p`.

`host`

no

`$VLLM_P2P_SIDE_CHANNEL_HOST` (`localhost`)

Address the control socket binds to, used verbatim as the identity peers dial back. When omitted, resolves from the env var below. The `localhost` default binds loopback only — for cross-host P2P you **must** set it to the node's routable IP (see below).

`port`

no

`$VLLM_P2P_SIDE_CHANNEL_PORT` (`5710`)

Base port for the control socket. Must be reachable from peers. The bound port is `base + data_parallel_index` (one socket per DP replica). When omitted, the base resolves from the env var below.

`backends`

no

`["UCX"]`

NIXL transport backends. See [NixlConnector Usage Guide](https://docs.vllm.ai/en/latest/features/nixl_connector_usage/#selecting-a-nixl-transport-backend-plugin) for available backends and selection guidance.

`num_threads`

no

`4`

NIXL agent worker threads. Only used when `backends` is UCX-only; ignored when any non-UCX backend is requested.

`unbound_store_timeout_s`

no

`60`

Seconds a producer holds stored blocks for a consumer that has not fetched them yet. Raise it for deployments whose prefills outlast the default; the blocks keep primary-tier CPU slots pinned for the whole window. Once it expires a late fetch is rejected in a single round trip, so the consumer falls back to local prefill immediately.

The `backends` and `num_threads` options mirror the conditional logic used by [`NixlConnector`](https://docs.vllm.ai/en/latest/features/nixl_connector_usage/#selecting-a-nixl-transport-backend-plugin): when any non-UCX backend is configured, NIXL is initialised with `backends=...`; otherwise it falls back to a UCX-only agent with the configured `num_threads`. This lets the P2P tier use a different transport (e.g. `MOONCAKE`, `GDS_MT`, `LIBFABRIC`) than the main `NixlConnector` running in the same process.

A producer parks a request's blocks until the consumer's [`FetchMsg`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/p2p/session/protocol/#vllm.v1.kv_offload.tiering.p2p.session.protocol.FetchMsg "            FetchMsg") arrives; if none arrives within `unbound_store_timeout_s` the blocks are released so they stop pinning primary-tier slots. Raise it when prefills legitimately take longer than the default:

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-1)vllm serve <model> \   [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-2)  --kv-transfer-config '{    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-3)    "kv_connector": "OffloadingConnector",    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-4)    "kv_role": "kv_both",    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-5)    "kv_connector_extra_config": {      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-6)      "spec_name": "TieringOffloadingSpec",      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-7)      "secondary_tiers": [        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-8)        {          [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-9)          "type": "p2p",          [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-10)          "unbound_store_timeout_s": 180        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-11)        }      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-12)      ]    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-13)    }  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-7-14)  }'`

#### Environment Variables[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#environment-variables "Permanent link")

Rather than embedding `host`/`port` in each `secondary_tiers` entry, set them once at deploy time via environment variables (mirroring `VLLM_NIXL_SIDE_CHANNEL_HOST`/`VLLM_NIXL_SIDE_CHANNEL_PORT`). Explicit `host`/`port` config keys, when present, take precedence.

*   `VLLM_P2P_SIDE_CHANNEL_HOST` (default `localhost`): address the P2P control socket binds to. It is used **verbatim** as both the bind address and the identity peers dial back — there is no auto-detection (this mirrors `VLLM_NIXL_SIDE_CHANNEL_HOST`). The default binds the loopback interface only, so peers on another host cannot reach it. **For any cross-host P2P deployment you must set this explicitly to the node's routable IP** (e.g. the pod IP) before launching `vllm serve` — otherwise remote peers will fail to connect. The NIXL agent name is a separate per-process identifier, so peers sharing a `host:port` never collide.
*   `VLLM_P2P_SIDE_CHANNEL_PORT` (default `5710`): base port for the P2P control socket. The port actually bound is `VLLM_P2P_SIDE_CHANNEL_PORT + data_parallel_index` — one socket per DP replica, matching NIXL (for DP=1 the offset is 0). The peer's port is passed as `remote_port` in `kv_transfer_params`; the router/EPP that selects the DP rank (e.g. via the `X-data-parallel-rank` header) computes `remote_port = base + rank`. The DP-index offset separates replicas _within_ one deployment; two co-located _deployments_ (a prefiller and a decoder on the same host) still need distinct base ports (e.g. decoder base `5711`) to avoid a bind collision.

#### Orchestration-Layer Protocol[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#orchestration-layer-protocol "Permanent link")

The P2P tier does not decide _which_ peer to pull from — that is the orchestration layer's job (the router/EPP and its scheduler). The orchestrator drives every transfer through a request's `kv_transfer_params` dict: it picks the request's role, allocates a unique transaction ID, and supplies the remote peer's address. All block lookup, hash matching, and NIXL transfer happen at the tier level below; the orchestrator only sets the correct role keys and enforces the allowed combinations.

Every vLLM instance is a symmetric **peer**. Per request it acts as a **consumer** (pulls KV blocks from a remote peer's CPU cache instead of computing locally) or a **producer** (serves blocks from its own CPU cache to remote consumers) — or both, on the same session, for different requests. Roles are chosen per request by the keys below; there are no fixed prefiller/decoder processes.

Three role keys are defined, each mapping to a sub-dict. All are optional; a request with none of them uses the tier only as a local CPU cache.

Each key names the **remote counterpart** this peer transfers with (not this peer's own role), so the name reads as "the remote \_\_\_ I transfer with".

Key

Set on

Value fields

Meaning

`remote_decoder`

prefill producer request

`kv_request_id`

Peer computes KV and keeps it available in CPU cache for the remote decoder to pull.

`remote_prefiller`

decode consumer request

`kv_request_id`, `remote_host`, `remote_port`

Peer pulls KV from the remote prefiller at the given address (classic P/D disaggregation).

`remote_kv_source`

P2P consumer request

`kv_request_id`, `remote_host`, `remote_port`

Peer looks up and pulls whatever blocks the remote source currently holds in CPU cache.

Field semantics:

*   `kv_request_id` (str): unique transaction ID allocated by the orchestrator and pushed to every peer involved in the transfer; used to correlate the lookup, fetch, and transfer-done messages. The producer is implicit — it serves whatever block hashes it currently holds in its CPU cache for that ID.
*   `remote_host` (str): IP/hostname of the remote peer's control socket to query. Must be the peer's routable node IP (see [Environment Variables](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#environment-variables)).
*   `remote_port` (int): the peer's bound control-socket port, i.e. `base + data_parallel_index` for the selected DP rank.

Allowed and forbidden combinations:

*   **`remote_decoder` + `remote_kv_source`** is the only legal multi-key combination: a prefill producer may _also_ act as a P2P consumer for the same request — skipping prefix prefill by pulling cached blocks from a source while still keeping its own computed blocks available for a downstream decoder.
*   Forbidden: `remote_prefiller` + `remote_decoder` (contradictory roles), `remote_prefiller` + `remote_kv_source` (two competing fetch sources), and all three together.

Minimal examples (values that would appear in the request's `kv_transfer_params`):

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-1)# Prefill producer — compute and keep KV for a remote decoder to pull [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-2)kv_transfer_params = {"remote_decoder": {"kv_request_id": "<unique-transfer-id>"}} [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-3)[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-4)# Decode consumer — pull KV from a specific prefiller (classic P/D) [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-5)kv_transfer_params = {     [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-6)    "remote_prefiller": {        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-7)        "kv_request_id": "<unique-transfer-id>",        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-8)        "remote_host": "<prefiller-node-ip>",        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-9)        "remote_port": 5710,    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-10)    } [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-11)} [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-12)[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-13)# P2P consumer — pull whatever the source already has cached [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-14)kv_transfer_params = {     [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-15)    "remote_kv_source": {        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-16)        "kv_request_id": "<unique-transfer-id>",        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-17)        "remote_host": "<source-node-ip>",        [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-18)        "remote_port": 5710,    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-19)    } [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-8-20)}`

Runtime handshake for a P2P (or P/D) pull, once the orchestrator has set the keys above:

1.  Both peers already have listener threads on their control sockets (see [Environment Variables](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#environment-variables)).
2.  **Lookup.** The consumer's tiering manager does per-block lookups; in P2P mode the tier returns `None` and registers the key. At `on_schedule_end` the consumer sends one **[`LookupMsg`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/p2p/session/protocol/#vllm.v1.kv_offload.tiering.p2p.session.protocol.LookupMsg "            LookupMsg")** (`kv_request_id` + block hashes) to the peer, per request, per step.
3.  The producer matches those hashes against its local CPU cache and replies with a **[`LookupRespMsg`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/p2p/session/protocol/#vllm.v1.kv_offload.tiering.p2p.session.protocol.LookupRespMsg "            LookupRespMsg")** carrying the hit block hashes.
4.  **Resolve.** Retried lookups now return hit / miss / in-flight. The consumer calls `submit_load` for hits only, allocating CPU slots only for hits.
5.  The consumer sends a **[`FetchMsg`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/p2p/session/protocol/#vllm.v1.kv_offload.tiering.p2p.session.protocol.FetchMsg "            FetchMsg")** (`kv_request_id`, block hashes, destination block indexes).
6.  The producer performs the **NIXL WRITE** transfer and sends **`TransferDone`** with a success status.
7.  On `get_finished`, hits are loaded into GPU as ordinary cache hits; misses are recomputed by the engine.

In classic **P/D mode** (`remote_prefiller` set, no `remote_kv_source`), the lookup phase (steps 2–4) is skipped: the decode consumer assumes the prefiller holds all of the request's blocks, so every block `lookup()` returns an immediate hit and the consumer jumps straight to the **[`FetchMsg`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/p2p/session/protocol/#vllm.v1.kv_offload.tiering.p2p.session.protocol.FetchMsg "            FetchMsg")** in step 5. The [`LookupMsg`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/p2p/session/protocol/#vllm.v1.kv_offload.tiering.p2p.session.protocol.LookupMsg "            LookupMsg")/[`LookupRespMsg`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/p2p/session/protocol/#vllm.v1.kv_offload.tiering.p2p.session.protocol.LookupRespMsg "            LookupRespMsg") round-trip only happens in P2P mode, where the consumer does not know in advance which blocks the peer has cached.

### Out-of-Tree Secondary Tiers[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#out-of-tree-secondary-tiers "Permanent link")

Implement [`SecondaryTierManager`](https://docs.vllm.ai/en/latest/api/vllm/v1/kv_offload/tiering/base/#vllm.v1.kv_offload.tiering.base.SecondaryTierManager "            SecondaryTierManager") (`vllm/v1/kv_offload/tiering/base.py`) in your own package — no vLLM fork or patch required — and point the tier config at it directly:

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-1){   [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-2)  "spec_name": "TieringOffloadingSpec",  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-3)  "cpu_bytes_to_use": 10737418240,  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-4)  "secondary_tiers": [    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-5)    {      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-6)      "type": "MyCustomTier",      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-7)      "module_path": "my_package.my_module",      [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-8)      "custom_param": "value"    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-9)    }  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-10)  ] [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-9-11)}`

`type` is checked against the built-in registry first; if it isn't a registered name, vLLM imports `module_path` and looks up `type` as a class name in that module.

## Tuning Tips[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#tuning-tips "Permanent link")

*   `cpu_bytes_to_use`: a bigger CPU tier means fewer trips to slower secondary tiers and a higher hit rate. The value is total across all workers, not per-worker. Leave headroom for the rest of the host workload.
*   For single-tier (CPU-only) setups, set `cpu_bytes_to_use` larger than the aggregate GPU KV cache. Because offloading is immediate, a smaller CPU tier just mirrors what the GPU already holds and adds no hit rate.
*   `block_size` / `blocks_per_chunk`: larger offloaded chunks reduce per-block bookkeeping overhead but increase the granularity of lookups.
*   FS thread counts: tune `n_read_threads` and `n_write_threads` to the parallelism your storage can sustain. Reads are latency-sensitive on the prefill path, so prefer more read threads when prefill hit rates are high.
*   Sharing `root_dir` across runs: runs with the same model, `block_size`, parallelism layout, and dtype share files under the same `<digest>` subdirectory. Changing any of these produces a new subdirectory; old ones are orphaned but harmless. Delete them to reclaim disk.

## Per-Request Selective Offload[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#per-request-selective-offload "Permanent link")

Individual requests can cap how many of their tokens are eligible for offload by setting `max_offload_tokens` in the request's `kv_transfer_params`. Only the first `max_offload_tokens` tokens of the request are offloaded; blocks beyond that point are skipped on the store path. This is useful when a known prefix (e.g., a system prompt or shared context) is worth caching but later request-specific tokens are not.

Key

Type

Notes

`max_offload_tokens`

non-negative `int`

Upper bound on tokens to offload for this request. `0` disables offload for the request entirely; omit the key (or set to `None`) for no cap. Non-`int`, negative, or `bool` values are rejected with a warning and treated as no cap.

Note

`max_offload_tokens` is experimental and subject to change.

Example (OpenAI-compatible completions request):

`[](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-10-1){   [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-10-2)  "model": "<model>",  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-10-3)  "prompt": "...",  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-10-4)  "kv_transfer_params": {    [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-10-5)    "max_offload_tokens": 1024  [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-10-6)  } [](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#__codelineno-10-7)}`

## Further Reading[¶](https://docs.vllm.ai/en/latest/features/kv_offloading_usage/#further-reading "Permanent link")

*   [vLLM blog: KV Offloading Connector](https://vllm.ai/blog/2026-01-08-kv-offloading-connector) — motivation, architecture (DMA-based async transfer), and benchmarks (TTFT and throughput).

October 15, 2026

Back to top