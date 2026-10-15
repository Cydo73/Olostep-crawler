Dynamic Speculative Decoding - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/speculative_decoding/dynamic_speculative_decoding/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fspeculative_decoding%2Fdynamic_speculative_decoding%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fspeculative_decoding%2Fdynamic_speculative_decoding%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/speculative_decoding/dynamic_speculative_decoding.md "Edit this page")

# Dynamic Speculative Decoding[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#dynamic-speculative-decoding "Permanent link")

## Why is Dynamic SD needed?[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#why-is-dynamic-sd-needed "Permanent link")

SD methods need to verify K tokens for each sequence during decoding. As BS increases, the effective BS becomes BS\*K which increases the compute requirement during verification. When this BS\*K goes beyond a critical BS then SD negatively impacts the decode speed (TPOT). DSD helps by tuning the K to an optimal value such that we continue to reap the benefits from SD.

## Use cases[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#use-cases "Permanent link")

*   Variable concurrency workload using same deployment. K would decrease as concurrency increases.
*   During RL rollout where we start off with high BS but then end up with small BS due to very few long tail request which end up generating a lot of tokens stalling the progress of the current rollout. Here K would go up during the end of rollout.

## `--speculative-config` schema[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#-speculative-config-schema "Permanent link")

To use Dynamic SD, add `num_speculative_tokens_per_batch_size` to the config of an SD method which is a list of list. Here, an entry is `[start_bs, end_bs, optimal_K]` which means when the concurrency is within range `[start_bs, end_bs]` then `optimal_K` number of draft tokens are used. For e.g.,

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-1)--speculative-config '{     [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-2)    "method": "eagle",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-3)    "model": "yuhuili/EAGLE-LLaMA3.1-Instruct-8B",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-4)    "num_speculative_tokens": 3,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-5)    "num_speculative_tokens_per_batch_size": [      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-6)      [1, 64, 3],      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-7)      [65, 128, 1],      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-8)      [129, 512, 0]    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-9)    ]  [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-0-10)  }'`

implies that:

*   K=3 will be used when the concurrency is in range \[1, 64\]
*   K=1 will be used when the concurrency is in range \[65, 128\]
*   K=0 will be used when the concurrency is in range \[129, 512\], i.e., no draft tokens will be produced.

## Online Examples[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#online-examples "Permanent link")

### Dynamic SD Eagle Drafter[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#dynamic-sd-eagle-drafter "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-1)VLLM_USE_V2_MODEL_RUNNER=0 vllm serve meta-llama/Llama-3.1-8B-Instruct \   [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-2)  --speculative-config '{    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-3)    "method": "eagle",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-4)    "model": "yuhuili/EAGLE-LLaMA3.1-Instruct-8B",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-5)    "num_speculative_tokens": 3,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-6)    "num_speculative_tokens_per_batch_size": [      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-7)      [1, 64, 3],      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-8)      [65, 128, 1],      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-9)      [129, 512, 0]    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-10)    ]  [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-1-11)  }'`

### Dynamic SD Eagle3 Drafter[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#dynamic-sd-eagle3-drafter "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-1)VLLM_USE_V2_MODEL_RUNNER=0 vllm serve meta-llama/Llama-3.1-8B-Instruct \   [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-2)  --speculative-config '{    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-3)    "method": "eagle3",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-4)    "model": "yuhuili/EAGLE3-LLaMA3.1-Instruct-8B",    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-5)    "num_speculative_tokens": 3,    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-6)    "num_speculative_tokens_per_batch_size": [      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-7)      [1, 16, 5],      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-8)      [17, 32, 4],      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-9)      [33, 64, 3],      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-10)      [65, 128, 1],      [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-11)      [129, 512, 0]    [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-12)    ]  [](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#__codelineno-2-13)  }'`

## Limitations[¶](https://docs.vllm.ai/en/latest/features/speculative_decoding/dynamic_speculative_decoding/#limitations "Permanent link")

*   Tested with Eagle, Eagle-3, and DFlash. Other SD methods may or may not work out of the box
*   Full Cudagraph only works with Model Runner V2. MRv1 only supports piece-wise cuda graph with this feature
*   Not compatible with data parallelism (`--data-parallel-size > 1`). Each DP rank schedules independently, so ranks can pick different K values, causing DP collective divergence and deadlocks. When DP is enabled, vLLM automatically disables `num_speculative_tokens_per_batch_size` and falls back to the static `num_speculative_tokens` value.

July 7, 2026

Back to top