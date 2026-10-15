Custom Logits Processors - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/custom_logitsprocs/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fcustom_logitsprocs%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fcustom_logitsprocs%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/custom_logitsprocs.md "Edit this page")

Custom Logits Processors[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#custom-logits-processors "Permanent link")
==================================================================================================================================

Important

Some logits processors design changes are still in progress and the API may change in the near future. We hope to stabilize this part of the API soon

A "custom" logits processor is written by a user of vLLM and is loaded into vLLM at initialization without needing to modify or recompile the vLLM source code. It is the opposite of a built-in logits processor.

This document shows how to write, load and use a custom logits processor.

Note

This document covers the Model Runner V2 (MRV2) interface. The legacy V1 model runner (`VLLM_USE_V2_MODEL_RUNNER=0`) uses a different interface, `vllm.v1.sample.logits_processor.LogitsProcessor`, which is not covered here.

Logits Processors Background[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#logits-processors-background "Permanent link")
------------------------------------------------------------------------------------------------------------------------------------------

A logits processor adjusts the next-token probability distribution, usually with the intention of steering the model towards a desired type of behavior.

In vLLM, logits processors operate at batch granularity. During a given engine step, the logits processor consumes a `(num_logits_rows) x (vocab_size)` tensor of raw logits output by the model. Note that a logits row is not a request: rows are reordered every step, and under speculative decoding a request owns one row per draft token. The logits processor applies a transformation to the rows of the logits tensor, while leaving other rows unmodified. The transformed logits tensor is then used for sampling.

Creating a Custom Logits Processor[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#creating-a-custom-logits-processor "Permanent link")
------------------------------------------------------------------------------------------------------------------------------------------------------

Custom logits processors must subclass `vllm.v1.worker.gpu.sample.logits_processor.LogitsProcessor` and define (at minimum) the following methods:

*   `__init__(self, vllm_config: VllmConfig, req_states: LogitsProcRequestState)`:
    
    *   `vllm_config`: engine configuration data structure
    *   `req_states`: a narrow, read-only view of the persistent batch, exposing the on-device token history (`all_token_ids`, `prompt_len`, `prefill_len`, `total_len`) plus `device`, `max_num_reqs` and `vocab_size`
*   `add_request(self, req_idx, sampling_params) -> bool`:
    
    *   Initialize per-slot state for a request entering the batch. Slots are recycled through a free list, so per-slot state must be fully (re)initialized here; there is no removal hook, since freed slots are never read
    *   Return whether this processor modifies logits for the request. The sampler skips the logits-processing pipeline for batches in which no request needs it
*   `apply_staged_writes(self) -> None` (optional):
    
    *   Flush host-side writes staged by `add_request()` to the device; called once per step before the forward pass
*   `validate_params(cls, sampling_params) -> None` (optional classmethod):
    
    *   Raise `ValueError` for invalid per-request arguments (especially custom arguments); runs at request admission, so invalid arguments fail the request instead of reaching the sampler
*   `apply(self, logits: torch.Tensor, ctx: LogitsContext) -> torch.Tensor`:
    
    *   Consume a `(num_logits_rows) x (vocab_size)` logits tensor and the step's batch layout (`ctx`: row-to-slot mappings, `input_ids`, positions)
    *   Apply logits processor transformation at batch granularity
    *   Return a transformed logits tensor. You can modify the input logits in-place or out-of-place; in-place is more memory-efficient

### Passing Custom Argument to a Custom Logits Processor[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#passing-custom-argument-to-a-custom-logits-processor "Permanent link")

Unlike built-in logits processors, custom logits processors may require configuration arguments that are not hard-coded into [`SamplingParams`](https://docs.vllm.ai/en/latest/api/vllm/sampling_params/#vllm.sampling_params.SamplingParams "            SamplingParams") or the vLLM server REST API. To solve this problem, custom logits processors may leverage vLLM [custom arguments](https://docs.vllm.ai/en/latest/features/custom_arguments/) support to receive configuration settings from the user (although you are also free to design a custom logits processor which utilizes the pre-existing fields in [`SamplingParams`](https://docs.vllm.ai/en/latest/api/vllm/sampling_params/#vllm.sampling_params.SamplingParams "            SamplingParams").)

### Example Custom Logits Processor Implementation[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#example-custom-logits-processor-implementation "Permanent link")

The contrived example below implements a custom logits processor which masks out all tokens except for one (`target_token`) for the requests that enable it. The processor is disabled for any request that does not specify `target_token`; `add_request()` reports this via its return value, so the sampler can skip the logits-processing pipeline entirely when no request enables the processor. To determine whether the logits processor is enabled and which token to leave unmasked, the processor checks `SamplingParams.extra_args` for a `target_token` custom argument associated with each request:

Example custom logits processor definition

``[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-1)import torch [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-2)from vllm.config import VllmConfig [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-3)from vllm.sampling_params import SamplingParams [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-4)from vllm.v1.worker.gpu.sample.logits_processor import (     [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-5)    LogitsProcRequestState,    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-6)    LogitsContext,    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-7)    LogitsProcessor, [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-8)) [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-9) [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-10)[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-11)class TargetTokenLogitsProcessor(LogitsProcessor):     [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-12)    """Masks out all tokens except `target_token` (a per-request custom    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-13)    argument); requests without it are left alone.""" [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-14)    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-15)    def __init__(self, vllm_config: "VllmConfig", req_states: LogitsProcRequestState):        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-16)        # Per-slot target; -1 means disabled. Staged on the host and        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-17)        # flushed to the device once per step in apply_staged_writes().        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-18)        self.target_token = torch.full(            [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-19)            (req_states.max_num_reqs,), -1, dtype=torch.int64        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-20)        )        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-21)        self.target_token_dev = torch.full(            [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-22)            (req_states.max_num_reqs,), -1, dtype=torch.int64, device=req_states.device        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-23)        ) [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-24)    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-25)    def add_request(self, req_idx: int, sampling_params: SamplingParams) -> bool:        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-26)        target = (sampling_params.extra_args or {}).get("target_token")        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-27)        self.target_token[req_idx] = target if target is not None else -1        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-28)        return target is not None [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-29)    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-30)    def apply_staged_writes(self) -> None:        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-31)        self.target_token_dev.copy_(self.target_token, non_blocking=True) [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-32)    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-33)    def apply(self, logits: torch.Tensor, ctx: LogitsContext) -> torch.Tensor:        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-34)        # ctx.expanded_idx_mapping maps each logits row to its request slot.        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-35)        cols = self.target_token_dev[ctx.expanded_idx_mapping.long()]        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-36)        rows = torch.nonzero(cols >= 0).squeeze(1)        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-37)        if rows.numel() == 0:            [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-38)            return logits        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-39)        kept = logits[rows, cols[rows]].clone()        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-40)        logits[rows] = float("-inf")        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-41)        logits[rows, cols[rows]] = kept        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-0-42)        return logits``

Per-request state is keyed by the request slot index, and slots are recycled through a free list. The example keeps a per-slot state where `-1` means disabled; note that `add_request()` overwrites the slot's entry unconditionally, which is what keeps recycled slots from leaking state between requests.

Ways to Load Your Custom Logits Processor in vLLM[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#ways-to-load-your-custom-logits-processor-in-vllm "Permanent link")
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Logits processors are loaded at initialization. Critically, the set of loaded logits processors cannot be modified after the vLLM engine finishes loading, and new logits processors cannot be loaded on-demand for individual requests.

Loaded classes are validated against the Model Runner V2 interface; a class that does not subclass `vllm.v1.worker.gpu.sample.logits_processor.LogitsProcessor` is rejected with a clear error.

This section details different ways of making your logits processor visible to vLLM and triggering vLLM to load your logits processor.

### Method 1: Pass the Custom Logits Processor Fully-Qualified Class Name (FQCN) to vLLM at Initialization Time[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#method-1-pass-the-custom-logits-processor-fully-qualified-class-name-fqcn-to-vllm-at-initialization-time "Permanent link")

This method is supported in both offline and online vLLM usage scenarios. The custom logits processor's FQCN (in the form of `dotted.path.to.module:ClassName`) can be passed as an argument to the [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") and [`AsyncLLM`](https://docs.vllm.ai/en/latest/api/vllm/v1/engine/async_llm/#vllm.v1.engine.async_llm.AsyncLLM "            AsyncLLM") Python constructors, or as a CLI argument to `vllm serve` with the following syntax

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-1-1)vllm serve ... --logits_processors <logits processor 1> <logits processor 2> ...`

The only requirements on the FQCN are

1.  Python's `importlib.import_module()` must be able to resolve the dotted path portion of the FQCN and load it as a module
    
2.  The class-name portion of the FQCN must be possible to import from the loaded module
    
3.  The object pointed to by the FQCN must be a subclass of [`LogitsProcessor`](https://docs.vllm.ai/en/latest/api/vllm/model_executor/layers/logits_processor/#vllm.model_executor.layers.logits_processor.LogitsProcessor "            LogitsProcessor")
    

See examples below:

Passing custom logits processor FQCN to [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") in Python

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-2-1)# Pass in FQCN [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-2-2)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-2-3)    model="facebook/opt-125m",    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-2-4)    logits_processors=["your.module.path:TargetTokenLogitsProcessor"], [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-2-5))`
Passing custom logits processor FQCN to [`AsyncLLM`](https://docs.vllm.ai/en/latest/api/vllm/v1/engine/async_llm/#vllm.v1.engine.async_llm.AsyncLLM "            AsyncLLM") in Python

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-3-1)# Pass in FQCN [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-3-2)engine_args = AsyncEngineArgs(model="facebook/opt-125m",                               [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-3-3)                              logits_processors=["your.module.path:TargetTokenLogitsProcessor"]) [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-3-4)async_llm = AsyncLLM.from_engine_args(engine_args)`
Passing custom logits processor FQCN to vLLM server via CLI

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-4-1)vllm serve facebook/opt-125m --logits_processors your.module.path:TargetTokenLogitsProcessor`

### Method 2: Automatically Detect Custom Logits Processors Installed in Your Python Environment As Entry Points[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#method-2-automatically-detect-custom-logits-processors-installed-in-your-python-environment-as-entry-points "Permanent link")

[`setuptools`](https://setuptools.pypa.io/en/latest/userguide/entry_point.html) can enable installed packages to make themselves available as plugins to other Python programs, via pieces of metadata known as "entry points".

During initialization, vLLM automatically scans the `vllm.logits_processors` entry point group and loads any installed logits processors which it finds.

Suppose that you have developed a Python package that holds your custom logits processors. You can expose each logits processor to vLLM by adding a unique entrypoint for each logits processor to your logits processor Python package. The example below shows how to add an entrypoint to your project's `pyproject.toml` file:

Exposing a custom logits processor as a Python entrypoint

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-5-1)[project.entry-points."vllm.logits_processors"] [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-5-2)target_token_logits_processor = "your.module.path:TargetTokenLogitsProcessor"`

Once your package is installed, your custom logits processor will be loaded automatically whenever vLLM is initialized. You do _not_ need to pass the custom logits processor to the [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") or [`AsyncLLM`](https://docs.vllm.ai/en/latest/api/vllm/v1/engine/async_llm/#vllm.v1.engine.async_llm.AsyncLLM "            AsyncLLM") constructors or to the vLLM server explicitly at initialization time if your logits processor is exposed as an entry point.

Note

vLLM will _always_ load _all_ logits processors which are exposed via entrypoints under the `vllm.logits_processors` grouping.

### Method 3 (Offline-only): Pass a Python Class Object to the vLLM Constructor[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#method-3-offline-only-pass-a-python-class-object-to-the-vllm-constructor "Permanent link")

You can pass one or more custom logits processor class objects to the [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") and [`AsyncLLM`](https://docs.vllm.ai/en/latest/api/vllm/v1/engine/async_llm/#vllm.v1.engine.async_llm.AsyncLLM "            AsyncLLM") constructors. This option is very flexible, as the logits processor classes may either be (1) defined locally within the same Python source file where [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") or [`AsyncLLM`](https://docs.vllm.ai/en/latest/api/vllm/v1/engine/async_llm/#vllm.v1.engine.async_llm.AsyncLLM "            AsyncLLM") is instantiated, or (2) imported from a Python package.

Passing custom logits processor class object to [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") or [`AsyncLLM`](https://docs.vllm.ai/en/latest/api/vllm/v1/engine/async_llm/#vllm.v1.engine.async_llm.AsyncLLM "            AsyncLLM") in Python

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-1)# Import custom logits processor [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-2)from some.module import TargetTokenLogitsProcessor [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-3)[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-4)# ...or... [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-5)[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-6)# Define custom logits processor locally [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-7)from vllm.v1.worker.gpu.sample.logits_processor import LogitsProcessor [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-8)[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-9)class TargetTokenLogitsProcessor(LogitsProcessor):     [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-10)    # See TargetTokenLogitsProcessor implementation above    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-11)    ... [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-12)[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-13)# Pass class object to LLM constructor [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-14)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-15)    model="facebook/opt-125m",    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-16)    logits_processors=[TargetTokenLogitsProcessor], [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-17)) [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-18)[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-19)# Pass class object to AsyncLLM constructor [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-20)engine_args = AsyncEngineArgs(model="facebook/opt-125m",                               [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-21)                              logits_processors=[TargetTokenLogitsProcessor]) [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-6-22)async_llm = AsyncLLM.from_engine_args(engine_args)`

Invoking a Custom Logits Processor Against a Request[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#invoking-a-custom-logits-processor-against-a-request "Permanent link")
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

The design of the custom logits processor determines whether the logits processor must be enabled/disabled for a given request, and what arguments must be provided to configure the logits processor.

The examples below show how a user would pass a custom argument (`target_token`) to `TargetTokenLogitsProcessor` in order to (1) enable the logits processor for that particular request and (2) control the logits processor's behavior.

vLLM REST API: configure custom logits processor for a request

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-7-1)curl http://localhost:8000/v1/completions \     [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-7-2)    -H "Content-Type: application/json" \    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-7-3)    -d '{        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-7-4)        "model": "Qwen/Qwen2.5-1.5B-Instruct",        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-7-5)        ...        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-7-6)        "vllm_xargs": {"target_token": 67}    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-7-7)    }'`
OpenAI SDK: configure custom logits processor for a request

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-1)batch = await client.completions.create(     [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-2)    model="Qwen/Qwen2.5-1.5B-Instruct",    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-3)    ...,    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-4)    extra_body={        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-5)        "vllm_xargs": {            [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-6)            "target_token": 67        [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-7)        }    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-8)    } [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-8-9))`
Offline: configure custom logits processor for an [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") request

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-9-1)outputs_logitproc = llm.generate("your prompt",                                  [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-9-2)                                 SamplingParams(...,                                    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-9-3)                                    extra_args={"target_token": 67}))`
Offline: configure custom logits processor for an [`AsyncLLM`](https://docs.vllm.ai/en/latest/api/vllm/v1/engine/async_llm/#vllm.v1.engine.async_llm.AsyncLLM "            AsyncLLM") request

`[](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-10-1)async for out in engine.generate(request_id="your request id",                                  [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-10-2)                                 prompt="your prompt",                                 [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-10-3)                                 sampling_params=SamplingParams(...,                                    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-10-4)                                    extra_args={"target_token": 67})): [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-10-5)    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-10-6)    # Process async request outputs    [](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#__codelineno-10-7)    ...`

Best Practices for Writing Custom Logits Processors[¶](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/#best-practices-for-writing-custom-logits-processors "Permanent link")
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

*   Write an efficient `apply()` implementation in light of the fact that logits processors operate at batch granularity. For example, you may be able to use efficient vectorized operations to implement `apply()`, and to stage per-request state into contiguous tensors in `add_request()` instead of per-row Python loops
    
*   It is up to the logits processor author to determine:
    
    1.  **The per-request attributes which configure the logits processor's behavior against that request.** Your custom logits processor's `add_request()` override determines how [`SamplingParams`](https://docs.vllm.ai/en/latest/api/vllm/sampling_params/#vllm.sampling_params.SamplingParams "            SamplingParams") fields are mapped into logits processor state
        
    2.  **The conditions under which the logits processor is or is not enabled on a per-request basis.** Unless your intention is for the custom logits processor to act on all requests all the time, you should write your logits processor in such a way that it is possible to disable the logits processor for a given request, i.e. by defaulting an argument to `None` or by passing in a specific do-nothing argument value i.e. `0.0`. Return `False` from `add_request()` for such requests so that the sampler can skip the logits-processing pipeline for batches in which no request needs it
        
*   Stage host-side writes in `add_request()` and flush them once per step in `apply_staged_writes()`, instead of writing device tensors directly; this is the discipline every built-in sampler state follows
    
*   Since there is no removal hook, `add_request()` must fully (re)initialize the slot's state; do not rely on state left behind by the slot's previous occupant
    

September 19, 2026

Back to top