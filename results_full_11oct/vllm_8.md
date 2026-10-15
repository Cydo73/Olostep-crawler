Custom Arguments - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/custom_arguments/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fcustom_arguments%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fcustom_arguments%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/custom_arguments.md "Edit this page")

Custom Arguments[¶](https://docs.vllm.ai/en/latest/features/custom_arguments/#custom-arguments "Permanent link")
================================================================================================================

You can use vLLM _custom arguments_ to pass in arguments which are not part of the vLLM [`SamplingParams`](https://docs.vllm.ai/en/latest/api/vllm/sampling_params/#vllm.sampling_params.SamplingParams "            SamplingParams") and REST API specifications. Adding or removing a vLLM custom argument does not require recompiling vLLM, since the custom arguments are passed in as a dictionary.

Custom arguments can be useful if, for example, you want to use a [custom logits processor](https://docs.vllm.ai/en/latest/features/custom_logitsprocs/) without modifying the vLLM source code.

Note

Make sure your custom logits processor have implemented `validate_params` for custom arguments. Otherwise, invalid custom arguments can cause unexpected behaviour.

Offline Custom Arguments[¶](https://docs.vllm.ai/en/latest/features/custom_arguments/#offline-custom-arguments "Permanent link")
--------------------------------------------------------------------------------------------------------------------------------

Custom arguments passed to `SamplingParams.extra_args` as a `dict` will be visible to any code which has access to [`SamplingParams`](https://docs.vllm.ai/en/latest/api/vllm/sampling_params/#vllm.sampling_params.SamplingParams "            SamplingParams"):

`[](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-0-1)SamplingParams(extra_args={"your_custom_arg_name": 67})`

This allows arguments which are not already part of [`SamplingParams`](https://docs.vllm.ai/en/latest/api/vllm/sampling_params/#vllm.sampling_params.SamplingParams "            SamplingParams") to be passed into [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") as part of a request.

Online Custom Arguments[¶](https://docs.vllm.ai/en/latest/features/custom_arguments/#online-custom-arguments "Permanent link")
------------------------------------------------------------------------------------------------------------------------------

The OpenAI-compatible REST API and Anthropic-compatible `/v1/messages` endpoint allow custom arguments to be passed to the vLLM server via `vllm_xargs`. The example below integrates custom arguments into a vLLM REST API request:

`[](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-1-1)curl http://localhost:8000/v1/completions \     [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-1-2)    -H "Content-Type: application/json" \    [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-1-3)    -d '{        [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-1-4)        "model": "Qwen/Qwen2.5-1.5B-Instruct",        [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-1-5)        ...        [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-1-6)        "vllm_xargs": {"your_custom_arg": 67}    [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-1-7)    }'`

Furthermore, OpenAI SDK users can access `vllm_xargs` via the `extra_body` argument:

`[](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-1)batch = await client.completions.create(     [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-2)    model="Qwen/Qwen2.5-1.5B-Instruct",    [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-3)    ...,    [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-4)    extra_body={        [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-5)        "vllm_xargs": {            [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-6)            "your_custom_arg": 67        [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-7)        }    [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-8)    } [](https://docs.vllm.ai/en/latest/features/custom_arguments/#__codelineno-2-9))`

Note

`vllm_xargs` is assigned to `SamplingParams.extra_args` under the hood, so code which uses `SamplingParams.extra_args` is compatible with both offline and online scenarios.

August 21, 2026

Back to top