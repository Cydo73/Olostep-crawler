Disaggregated Encoder - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/disagg_encoder/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fdisagg_encoder%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fdisagg_encoder%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/disagg_encoder.md "Edit this page")

# Disaggregated Encoder[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#disaggregated-encoder "Permanent link")

A **disaggregated encoder** runs the vision-encoder stage of a multimodal LLM in a process that is separate from the pre-fill / decoder stage. Deploying these two stages in independent vLLM instances brings three practical benefits:

1.  **Independent, fine-grained scaling**
2.  **Lower time-to-first-token (TTFT)**
3.  **Cross-process reuse and caching of encoder outputs**

Design doc: [https://docs.google.com/document/d/1aed8KtC6XkXtdoV87pWT0a8OJlZ-CpnuLLzmR8l9BAE](https://docs.google.com/document/d/1aed8KtC6XkXtdoV87pWT0a8OJlZ-CpnuLLzmR8l9BAE)

* * *

## 1 Motivation[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#1-motivation "Permanent link")

### 1\. Independent, fine-grained scaling[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#1-independent-fine-grained-scaling "Permanent link")

*   Vision encoders are lightweight, while language models are orders of magnitude larger.
*   The language model can be parallelised without affecting the encoder fleet.
*   Encoder nodes can be added or removed independently.

### 2\. Lower time-to-first-token (TTFT)[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#2-lower-time-to-first-token-ttft "Permanent link")

*   Language-only requests bypass the vision encoder entirely.
*   Encoder output is injected only at required attention layers, shortening the pre-fill critical path.

### 3\. Cross-process reuse and caching[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#3-cross-process-reuse-and-caching "Permanent link")

*   In-process encoders confine reuse to a single worker.
*   A remote, shared cache lets any worker retrieve existing embeddings, eliminating redundant computation.

* * *

## 2 Usage Example[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#2-usage-example "Permanent link")

### ExampleConnector[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#exampleconnector "Permanent link")

The following scripts demonstrate the workflow with **ExampleConnector**:

1 Encoder instance + 1 PD instance: `examples/disaggregated/disaggregated_encoder/disagg_1e1pd_example.sh`

1 Encoder instance + 1 Prefill instance + 1 Decode instance: `examples/disaggregated/disaggregated_encoder/disagg_1e1p1d_example.sh`

### ECMooncakeConnector[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#ecmooncakeconnector "Permanent link")

**ECMooncakeConnector** transfers encoder outputs using the Mooncake TransferEngine. See the [ECMooncakeConnector Usage Guide](https://docs.vllm.ai/en/latest/features/mooncake_ec_connector_usage/) for producer/consumer `--ec-transfer-config`, proxy `--ec-consumer-zmq-addrs`, and transport options. The [Mooncake integration example](https://github.com/vllm-project/vllm/blob/main/tests/v1/ec_connector/integration/run_epd_mooncake_ec_full_pipeline.sh) is a complete 1 Encoder instance + 1 PD instance setup.

With vLLM and Mooncake installed, run the example from the repository root:

`[](https://docs.vllm.ai/en/latest/features/disagg_encoder/#__codelineno-0-1)GPU_E=0 GPU_PD=1 MOONCAKE_EC_PROTOCOL=tcp \     [](https://docs.vllm.ai/en/latest/features/disagg_encoder/#__codelineno-0-2)    bash tests/v1/ec_connector/integration/run_epd_mooncake_ec_full_pipeline.sh`

The script uses `Qwen/Qwen2.5-VL-3B-Instruct` by default, runs a single-GPU baseline, and compares the disaggregated outputs against it. Set `MODEL` to use another model or `MOONCAKE_EC_PROTOCOL=rdma` to use RDMA on supported hardware. See the script for additional configuration options.

### Audio inputs[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#audio-inputs "Permanent link")

The Python EPD proxy also rewrites audio in `/v1/chat/completions` into metadata-only references for Qwen2-Audio, AudioFlamingo3, Ultravox, Qwen2.5-Omni, and Qwen3-Omni. The encoder publishes `audio_num_tokens` (the placeholder token count of each audio) together with any feature lengths the model needs; the consumer uses them to reconstruct the audio placeholders and receives the embeddings through its EC connector without repeating audio preprocessing.

This covers pure audio inputs, not video with an embedded audio track. It does not add `/v1/audio/transcriptions` or realtime routes to the example proxy.

* * *

## 3 Test Script[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#3-test-script "Permanent link")

For optional cross-Encoder output reuse while retaining Mooncake P2P delivery, see [Cross-encoder output reuse](https://docs.vllm.ai/en/latest/features/cross_encoder_cache/).

Please refer to the directories `tests/v1/ec_connector`

## 4 Development[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#4-development "Permanent link")

Disaggregated encoding is implemented by running two parts:

*   **Encoder instance** – a vLLM instance to performs vision encoding.
*   **Prefill/Decode (PD) instance(s)** – runs language pre-fill and decode.
    *   PD can be in either a single normal instance with `disagg_encoder_example.sh` (E->PD) or in disaggregated instances with `disagg_epd_example.sh` (E->P->D)

A connector transfers encoder-cache (EC) embeddings from the encoder instance to the PD instance.  
All related code is under `vllm/distributed/ec_transfer`.

### Key abstractions[¶](https://docs.vllm.ai/en/latest/features/disagg_encoder/#key-abstractions "Permanent link")

*   **ECConnector** – interface for retrieving EC caches produced by the encoder.
    *   _Scheduler role_ – checks cache existence and schedules loads.
    *   _Worker role_ – loads the embeddings into memory.

Here is a figure illustrating disaggregate encoder flow:

[![Disaggregated Encoder Flow](https://docs.vllm.ai/en/latest/assets/features/disagg_encoder/disagg_encoder_flow.png)](https://docs.vllm.ai/en/latest/assets/features/disagg_encoder/disagg_encoder_flow.png)

For the PD disaggregation part, the Prefill instance receives cache exactly the same as the disaggregated encoder flow above. Prefill instance executes 1 step (prefill -> 1 token output) and then transfers KV cache to the Decode instance for the remaining execution. The KV transfer part purely happens after the execution of the PD instance.

`docs/features/disagg_prefill.md` shows the brief idea about the disaggregated prefill (v0)

We create the example setup with the **NixlConnector** from `vllm/distributed/kv_transfer/kv_connector/v1/nixl/` and referred to the `tests/v1/kv_connector/nixl_integration/toy_proxy_server.py` to facilitate the kv transfer between P and D;

October 2, 2026

Back to top