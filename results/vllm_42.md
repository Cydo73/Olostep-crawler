Hidden State Extraction - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/speculative_decoding/extract_hidden_states/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fspeculative_decoding%2Fextract_hidden_states%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fspeculative_decoding%2Fextract_hidden_states%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/speculative_decoding/extract_hidden_states.md "Edit this page")

# Hidden State Extraction[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#hidden-state-extraction "Permanent link")

The Hidden State Extraction feature allows vLLM to save intermediate layer activations from a target model during inference. This is useful for training [EAGLE](https://docs.vllm.ai/en/latest/features/speculative_decoding/eagle/)\-style draft models, knowledge distillation, or offline analysis of model internals.

Note

It is possible to save the last-layer's output hidden states by passing `num_hidden_layers` as a layer id. Note that these are _not_ normalized using the output norm.

## Offline Example[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#offline-example "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-1)import tempfile [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-2)[](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-3)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-4)from vllm.config.kv_transfer import KVTransferConfig [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-5)from vllm.distributed.kv_transfer.kv_connector.v1 import (     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-6)    example_hidden_states_connector, [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-7)) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-8)[](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-9)with tempfile.TemporaryDirectory() as tmpdir:     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-10)    llm = LLM(        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-11)        model="Qwen/Qwen3-8B",        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-12)        speculative_config={            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-13)            "method": "extract_hidden_states",            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-14)            "num_speculative_tokens": 1,            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-15)            "draft_model_config": {                [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-16)                "hf_config": {                    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-17)                    "eagle_aux_hidden_state_layer_ids": [1, 2, 3, 4],                [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-18)                },            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-19)            },        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-20)        },        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-21)        kv_transfer_config=KVTransferConfig(            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-22)            kv_connector="ExampleHiddenStatesConnector",            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-23)            kv_role="kv_producer",            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-24)            kv_connector_extra_config={                [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-25)                "shared_storage_path": tmpdir,            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-26)            },        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-27)        ),    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-28)    ) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-29)    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-30)    outputs = llm.generate(        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-31)        ["The future of AI is"],        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-32)        SamplingParams(max_tokens=1),    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-33)    ) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-34)    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-35)    for output in outputs:        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-36)        path = output.kv_transfer_params["hidden_states_path"]        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-37)        obj = example_hidden_states_connector.load_hidden_states(path)        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-38)        print(f"token_ids: {obj['token_ids'].shape}")        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-0-39)        print(f"hidden_states: {obj['hidden_states'].shape}")`

A complete example is available at [`examples/features/speculative_decoding/extract_hidden_states_offline.py`](https://github.com/vllm-project/vllm/blob/main/examples/features/speculative_decoding/extract_hidden_states_offline.py).

## Online Example[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#online-example "Permanent link")

For improved performance, it is recommended to use a RAM-mounted file system such as `/dev/shm/` for online usage in which the client cleans up the files soon after they are generated.

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-1-1)vllm serve Qwen/Qwen3-8B \     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-1-2)    --speculative_config '{"method": "extract_hidden_states", "num_speculative_tokens": 1, "draft_model_config": {"hf_config": {"eagle_aux_hidden_state_layer_ids": [1, 2, 3, 4]}}}' \    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-1-3)    --kv_transfer_config '{"kv_connector": "ExampleHiddenStatesConnector", "kv_role": "kv_producer", "kv_connector_extra_config": {"shared_storage_path": "/dev/shm/hidden_states"}}'`

## Per-Request Options[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#per-request-options "Permanent link")

Both offline and online modes support per-request options via `kv_transfer_params`:

Parameter

Default

Description

`hidden_states_path`

Auto-generated

Custom file path for saving hidden states. If not set, files are saved to `<shared_storage_path>/<request_id>.safetensors`. Requires `allow_custom_save_path` to be enabled in the server config.

`include_output_tokens`

`False`

When `True`, save hidden states for both prompt and generated output tokens. When `False`, only prompt token hidden states are saved.

### Offline usage[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#offline-usage "Permanent link")

Pass per-request options via `extra_args` on [`SamplingParams`](https://docs.vllm.ai/en/latest/api/vllm/sampling_params/#vllm.sampling_params.SamplingParams "            SamplingParams"):

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-1)SamplingParams(     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-2)    max_tokens=32,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-3)    extra_args={        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-4)        "kv_transfer_params": {            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-5)            "hidden_states_path": "/tmp/my_output.safetensors",            [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-6)            "include_output_tokens": True,        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-7)        }    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-8)    }, [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-2-9))`

### Online usage[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#online-usage "Permanent link")

Pass `kv_transfer_params` as a top-level field in the API request:

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-1){     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-2)    "model": "Qwen/Qwen3-8B",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-3)    "messages": [{"role": "user", "content": "Hello"}],    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-4)    "max_tokens": 32,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-5)    "kv_transfer_params": {        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-6)        "hidden_states_path": "/tmp/my_output.safetensors",        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-7)        "include_output_tokens": true    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-8)    } [](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#__codelineno-3-9)}`

## Configuration[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#configuration "Permanent link")

The `kv_connector_extra_config` dict accepts these server-level options:

Parameter

Default

Description

`shared_storage_path`

`/tmp`

Directory where hidden state files are saved (used when `hidden_states_path` is not set per-request)

`allow_custom_save_path`

`False`

Allow API clients to specify custom file paths via `hidden_states_path`. When disabled, client-provided paths are ignored with a warning. Enable only with trusted clients — custom paths can write to arbitrary locations on the server.

`num_writer_threads`

`8`

Thread pool size for async disk writes

`use_synchronization_lock`

`True`

Use file locks so concurrent readers block until writes complete. Can be disabled for batch generation where synchronization is not needed.

## Output Format[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/#output-format "Permanent link")

Each request produces a `.safetensors` file containing:

*   **`hidden_states`** — shape `[num_tokens, num_extracted_layers, hidden_size]`
*   **`token_ids`** — shape `[num_tokens]`

The file path is returned in `output.kv_transfer_params["hidden_states_path"]`. Use `load_hidden_states()` from the connector module to read the file with proper synchronization.

Note

Chunked prefill is not compatible with this feature and must be disabled.

June 11, 2026

Back to top