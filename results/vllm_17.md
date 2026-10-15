Suffix Decoding - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/speculative_decoding/suffix/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fspeculative_decoding%2Fsuffix%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fspeculative_decoding%2Fsuffix%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/speculative_decoding/suffix.md "Edit this page")

# Suffix Decoding[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#suffix-decoding "Permanent link")

The following code configures vLLM to use speculative decoding where proposals are generated using Suffix Decoding ([technical report](https://arxiv.org/abs/2411.04975)).

Like n-gram, Suffix Decoding can generate draft tokens by pattern-matching using the last `n` generated tokens. Unlike n-gram, Suffix Decoding (1) can pattern-match against both the prompt and previous generations, (2) uses frequency counts to propose the most likely continuations, and (3) speculates an adaptive number of tokens for each request at each iteration to get better acceptance rates.

Suffix Decoding can achieve better performance for tasks with high repetition, such as code-editing, agentic loops (e.g. self-reflection, self-consistency), and RL rollouts.

Install Arctic Inference

Suffix Decoding requires [Arctic Inference](https://github.com/snowflakedb/ArcticInference). You can install it with `pip install arctic-inference`.

Suffix Decoding Speculative Tokens

Suffix Decoding will speculate a dynamic number of tokens for each request at each decoding step, so the `num_speculative_tokens` configuration specifies the _maximum_ number of speculative tokens. It is suggested to use a high number such as `16` or `32` (default).

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-1)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-2)[](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-3)prompts = ["The future of AI is"] [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-4)sampling_params = SamplingParams(temperature=0.8, top_p=0.95) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-5)[](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-6)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-7)    model="Qwen/Qwen3-8B",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-8)    tensor_parallel_size=1,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-9)    speculative_config={        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-10)        "method": "suffix",        [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-11)        "num_speculative_tokens": 32,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-12)    }, [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-13)) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-14)outputs = llm.generate(prompts, sampling_params) [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-15)[](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-16)for output in outputs:     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-17)    prompt = output.prompt    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-18)    generated_text = output.outputs[0].text    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/suffix/#__codelineno-0-19)    print(f"Prompt: {prompt!r}, Generated text: {generated_text!r}")`

February 18, 2026

Back to top