Per-Request Metrics - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/per_request_metrics/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fper_request_metrics%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fper_request_metrics%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/per_request_metrics.md "Edit this page")

# Per-Request Metrics[¶](https://docs.vllm.ai/en/latest/features/per_request_metrics/#per-request-metrics "Permanent link")

vLLM can return per-request timing metrics directly in API responses. This is useful for billing, SLA monitoring, and latency analysis at the individual request level, as a complement to the server-aggregated Prometheus metrics exposed at `/metrics`.

## Enabling[¶](https://docs.vllm.ai/en/latest/features/per_request_metrics/#enabling "Permanent link")

Start the server with `--enable-per-request-metrics`:

`[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-0-1)vllm serve meta-llama/Llama-3.1-8B-Instruct --enable-per-request-metrics`

When this flag is set, supported API responses include metrics for each attributable request.

Note

At high concurrency, enabling per-request metrics computation may introduce non-negligible CPU overhead. Benchmark your specific workload to evaluate the impact before enabling in production.

## Response Format[¶](https://docs.vllm.ai/en/latest/features/per_request_metrics/#response-format "Permanent link")

When per-request metrics are enabled, the response includes a `metrics` object:

`[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-1){   [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-2)  "id": "chatcmpl-abc123",  [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-3)  "object": "chat.completion",  [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-4)  "model": "meta-llama/Llama-3.1-8B-Instruct",  [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-5)  "choices": [ ... ],  [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-6)  "usage": {    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-7)    "prompt_tokens": 42,    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-8)    "completion_tokens": 128,    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-9)    "total_tokens": 170  [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-10)  },  [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-11)  "metrics": {    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-12)    "time_to_first_token_ms": 85.2,    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-13)    "generation_time_ms": 1240.5,    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-14)    "queue_time_ms": 12.3,    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-15)    "mean_itl_ms": 9.1,    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-16)    "tokens_per_second": 103.2  [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-17)  } [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-1-18)}`

Field

Description

`time_to_first_token_ms`

Time from when the request was scheduled until the first output token was generated (TTFT).

`generation_time_ms`

Decode time: time from the first output token to the last output token. Excludes both queue wait and prefill/TTFT.

`queue_time_ms`

Time the request spent waiting in the scheduler queue before processing began.

`mean_itl_ms`

Mean inter-token latency (average time between successive output tokens) during the decode phase. `null` for single-token responses.

`tokens_per_second`

Overall output token throughput: all generated tokens over the inference interval (scheduling to last output token). Unlike `generation_time_ms`, this includes the prefill phase, so it reflects end-to-end generation speed rather than pure decode speed.

All fields are `null` if the underlying timing data is not available for that request.

Note

Timing metrics describe a single generation stream, so they are only returned when the request maps to exactly one. They are suppressed (the `metrics` object is `null`) for requests with `n > 1`, because the underlying timing data reflects only one of the `n` sequences and cannot be accurately attributed to the request as a whole. Token usage (`prompt_tokens`, `completion_tokens`) remains accurate in these cases. Per-request metrics also require server-side statistics logging, which is on by default. vLLM rejects `--enable-per-request-metrics` when `--disable-log-stats` is also set.

## Example Request[¶](https://docs.vllm.ai/en/latest/features/per_request_metrics/#example-request "Permanent link")

[Non-streaming](#non-streaming)[Streaming](#streaming)

`[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-2)[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-3)client = OpenAI(base_url="http://localhost:8000/v1", api_key="token") [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-4)[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-5)response = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-6)    model="meta-llama/Llama-3.1-8B-Instruct",    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-7)    messages=[{"role": "user", "content": "What is the capital of France?"}], [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-8)) [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-9)[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-10)print(response.usage) [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-2-11)print(response.model_extra.get("metrics"))`

In streaming responses, metrics are attached to the final usage chunk (the chunk sent after all content chunks). That chunk is only emitted when usage reporting is enabled with `stream_options.include_usage: true` or forced server-side with `--enable-force-include-usage`. Without forced usage, a streaming client must set `stream_options.include_usage: true` to receive metrics.

`[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-1)from openai import OpenAI [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-2)[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-3)client = OpenAI(base_url="http://localhost:8000/v1", api_key="token") [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-4)[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-5)stream = client.chat.completions.create(     [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-6)    model="meta-llama/Llama-3.1-8B-Instruct",    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-7)    messages=[{"role": "user", "content": "What is the capital of France?"}],    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-8)    stream=True,    [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-9)    stream_options={"include_usage": True}, [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-10)) [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-11)[](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-12)for chunk in stream:     [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-13)    if chunk.usage:        [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-14)        print("Usage:", chunk.usage)        [](https://docs.vllm.ai/en/latest/features/per_request_metrics/#__codelineno-3-15)        print("Metrics:", chunk.model_extra.get("metrics"))`

## Completions API[¶](https://docs.vllm.ai/en/latest/features/per_request_metrics/#completions-api "Permanent link")

Per-request metrics are also available on the `/v1/completions` endpoint using the same `metrics` response field. As with `n > 1`, metrics are omitted for requests with multiple prompts, because the timing data cannot be attributed to a single prompt's generation.

## Responses API[¶](https://docs.vllm.ai/en/latest/features/per_request_metrics/#responses-api "Permanent link")

Per-request metrics are available on the `/v1/responses` endpoint using the common `metrics` object described above. Non-streaming responses include it at the top level. Streaming responses include it in the final response carried by the `response.completed` event; intermediate events do not include metrics.

Metrics are omitted for Responses requests that perform multiple model-generation turns, such as built-in tool-call workflows, because the response retains timing data for only one generation turn while token usage is accumulated across all turns.

## Relationship to Prometheus Metrics[¶](https://docs.vllm.ai/en/latest/features/per_request_metrics/#relationship-to-prometheus-metrics "Permanent link")

The `metrics` response field provides per-request values for a single request. The `/metrics` Prometheus endpoint exposes server-level histograms (e.g. `vllm:time_to_first_token_seconds`) that aggregate across all requests.

## Speculative Decoding Acceptance[¶](https://docs.vllm.ai/en/latest/features/per_request_metrics/#speculative-decoding-acceptance "Permanent link")

When speculative decoding is enabled, per-request acceptance metrics (mean acceptance length and the accepted-draft-length distribution) can be returned via `--per-request-spec-decode-metrics`. They share this `metrics` object as `metrics.speculative_decoding`, and — like the timing fields — are reported only for single-sequence (`n == 1`) requests. See [Per-Request Acceptance Metrics](https://docs.vllm.ai/en/latest/features/speculative_decoding/acceptance_metrics/).

September 16, 2026

Back to top