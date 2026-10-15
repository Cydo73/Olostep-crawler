Cross-Encoder Output Reuse - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/cross_encoder_cache/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fcross_encoder_cache%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fcross_encoder_cache%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/cross_encoder_cache.md "Edit this page")

# Cross-Encoder Output Reuse[¶](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#cross-encoder-output-reuse "Permanent link")

Cross-Encoder output reuse lets an Encoder load image embeddings computed by another Encoder from a shared Mooncake Store. Local cache misses check the Store before encoding; newly computed outputs are published asynchronously. Both paths use the existing [`ECMooncakeConnector`](https://docs.vllm.ai/en/latest/api/vllm/distributed/ec_transfer/ec_connector/mooncake_ec_connector/#vllm.distributed.ec_transfer.ec_connector.mooncake_ec_connector.ECMooncakeConnector "            ECMooncakeConnector") P2P delivery to Prefill.

## Requirements[¶](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#requirements "Permanent link")

*   A working [disaggregated Encoder](https://docs.vllm.ai/en/latest/features/disagg_encoder/) deployment using [`ECMooncakeConnector`](https://docs.vllm.ai/en/latest/api/vllm/distributed/ec_transfer/ec_connector/mooncake_ec_connector/#vllm.distributed.ec_transfer.ec_connector.mooncake_ec_connector.ECMooncakeConnector "            ECMooncakeConnector"). See the [Mooncake integration example](https://github.com/vllm-project/vllm/blob/main/tests/v1/ec_connector/integration/run_epd_mooncake_ec_full_pipeline.sh) for the base E/PD configuration.
*   Model Runner V2 (`VLLM_USE_V2_MODEL_RUNNER=1`), Encoder TP=1, and no dynamic LoRA.
*   `--mm-processor-cache-gb` greater than zero to preserve content identifiers.
*   Mooncake 0.3.12 or later with a running RAM Store. Disk offloading (`enable_offload: true`) is not supported.

Shared reuse supports images with contiguous 2D FP16, BF16 or FP32 encoder outputs. Other modalities use normal encoding; non-contiguous outputs are not published.

## Usage[¶](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#usage "Permanent link")

On each Encoder, add `cross_encoder_cache: true` to the existing producer `--ec-transfer-config`, preserving its P2P settings:

`[](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-0-1){   [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-0-2)  "ec_connector": "ECMooncakeConnector",  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-0-3)  "ec_role": "ec_producer",  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-0-4)  "ec_connector_extra_config": {    [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-0-5)    "cross_encoder_cache": true  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-0-6)  } [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-0-7)}`

Prefill keeps its existing [`ECMooncakeConnector`](https://docs.vllm.ai/en/latest/api/vllm/distributed/ec_transfer/ec_connector/mooncake_ec_connector/#vllm.distributed.ec_transfer.ec_connector.mooncake_ec_connector.ECMooncakeConnector "            ECMooncakeConnector") consumer configuration and does not need a Store client.

Create a JSON file pointing to an existing Store. For an independently managed RAM pool, use `standalone-store` with `global_segment_size` set to zero:

`[](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-1){   [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-2)  "metadata_server": "http://STORE_HOST:2379/metadata",  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-3)  "master_server_address": "STORE_HOST:50051",  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-4)  "protocol": "tcp",  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-5)  "device_name": "",  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-6)  "mode": "standalone-store",  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-7)  "global_segment_size": 0,  [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-8)  "local_buffer_size": "4GB" [](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-1-9)}`

Replace the addresses with your Store endpoints and set the path on each Encoder before starting vLLM:

`[](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#__codelineno-2-1)export MOONCAKE_CONFIG_PATH=/path/to/mooncake_config.json`

This connects to an existing Store; it does not start the storage services. For Store setup and tenant configuration, see the [Mooncake Store guide](https://docs.vllm.ai/en/latest/features/mooncake_store_connector_usage/#prerequisites).

## Configuration[¶](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#configuration "Permanent link")

These options belong in the producer's `ec_connector_extra_config`:

Option

Default

Description

`cross_encoder_cache`

`false`

Enable shared output reuse.

`embedding_cache_prefix`

`""`

Namespace prefix for shared embeddings.

`embedding_model_identity`

Configured model path

Override the model field in Store keys. Matching multimodal identifiers are still required.

`store_max_pending_items`

`32`

Maximum pending publications per Encoder. Must be positive.

`store_max_pending_bytes`

`2147483648` (2 GiB)

Maximum retained tensor storage for pending publications per Encoder. Must be positive.

`store_read_buffer_bytes`

`134217728` (128 MiB)

Maximum reusable CPU staging buffer per Encoder; pinned for CUDA outputs. Must be positive.

Encoders sharing outputs must use the same immutable weights, compatible preprocessing and matching multimodal identifiers. Use the same configured model path for automatic identifiers: `embedding_model_identity` alone does not enable reuse across different paths. Change `embedding_cache_prefix` when replacing weights in place or changing output-affecting settings. Caller-provided UUIDs must consistently identify the same input; see [cached inputs](https://docs.vllm.ai/en/latest/features/multimodal_inputs/#cached-inputs).

## Limitations[¶](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/#limitations "Permanent link")

*   Store reads are synchronous. Reuse skips Encoder computation, but not preprocessing, P2P delivery or the scheduler's Encoder budget reservation.
*   Hits are read in batches through one lazily allocated, registered CPU staging buffer. Each chunk is copied to independent output tensors before the buffer is reused. Reads are split by `store_read_buffer_bytes`; an individual object larger than this capacity (including its 24-byte header) falls back to encoding. Staging memory is additional to the Store's `local_buffer_size` and is released on healthy shutdown. The first load includes allocation and registration costs.
*   Publication is best-effort. A request can finish before its outputs reach the Store, so concurrent cold requests may still encode the same image.
*   Publication budgets count each retained backing storage once across pending views. Its charge is released after the last view is safely reclaimed. Exceeding a budget skips the write. Store client buffers and the P2P pool consume additional memory.
*   Cache misses and recoverable read errors fall back to encoding. Recoverable publication errors skip the write. Unexpected native errors or unconfirmed I/O completion or buffer release can fail the worker.
*   Incompatible objects are rejected without replacement; they can trigger repeated fallback until evicted.
*   An independent Store can retain embeddings across Encoder restarts. Capacity, eviction and resilience to Store failures depend on the Store deployment.
*   The `protocol:v3` namespace isolates the compact embedding format from older cache objects. Encoders using different format versions do not share hits.

September 17, 2026

Back to top