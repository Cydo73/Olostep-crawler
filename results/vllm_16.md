LoRA Adapters - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/lora/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Flora%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Flora%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/lora.md "Edit this page")

# LoRA Adapters[¶](https://docs.vllm.ai/en/latest/features/lora/#lora-adapters "Permanent link")

This document shows you how to use [LoRA adapters](https://arxiv.org/abs/2106.09685) with vLLM on top of a base model.

LoRA adapters can be used with any vLLM model that implements [SupportsLoRA](https://docs.vllm.ai/en/latest/api/vllm/model_executor/models/interfaces/#vllm.model_executor.models.interfaces.SupportsLoRA "            SupportsLoRA").

Adapters can be efficiently served on a per-request basis with minimal overhead. First we download the adapter(s) and save them locally with

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-0-1)from huggingface_hub import snapshot_download [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-0-2)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-0-3)sql_lora_path = snapshot_download(repo_id="jeeejeee/llama32-3b-text2sql-spider")`

Then we instantiate the base model and pass in the `enable_lora=True` flag:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-1-1)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-1-2)from vllm.lora.request import LoRARequest [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-1-3)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-1-4)llm = LLM(model="meta-llama/Llama-3.2-3B-Instruct", enable_lora=True)`

We can now submit the prompts and call `llm.generate` with the `lora_request` parameter. The first parameter of [`LoRARequest`](https://docs.vllm.ai/en/latest/api/vllm/lora/request/#vllm.lora.request.LoRARequest "            LoRARequest") is a human identifiable name, the second parameter is a globally unique ID for the adapter and the third parameter is the path to the LoRA adapter.

Code

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-1)sampling_params = SamplingParams(     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-2)    temperature=0,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-3)    max_tokens=256,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-4)    stop=["[/assistant]"], [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-5)) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-6)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-7)prompts = [     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-8)    "[user] Write a SQL query to answer the question based on the table schema.\n\n context: CREATE TABLE table_name_74 (icao VARCHAR, airport VARCHAR)\n\n question: Name the ICAO for lilongwe international airport [/user] [assistant]",    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-9)    "[user] Write a SQL query to answer the question based on the table schema.\n\n context: CREATE TABLE table_name_11 (nationality VARCHAR, elector VARCHAR)\n\n question: When Anchero Pantaleone was the elector what is under nationality? [/user] [assistant]", [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-10)] [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-11)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-12)outputs = llm.generate(     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-13)    prompts,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-14)    sampling_params,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-15)    lora_request=LoRARequest("sql_adapter", 1, sql_lora_path), [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-2-16))`

Check out [examples/features/lora/multilora\_offline.py](https://github.com/vllm-project/vllm/blob/main/examples/features/lora/multilora_offline.py) for an example of how to use LoRA adapters with the async engine and how to use more advanced configuration options.

## Serving LoRA Adapters[¶](https://docs.vllm.ai/en/latest/features/lora/#serving-lora-adapters "Permanent link")

LoRA adapted models can also be served with the Open-AI compatible vLLM server. To do so, we use `--lora-modules {name}={path} {name}={path}` to specify each LoRA module when we kick off the server:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-3-1)vllm serve meta-llama/Llama-3.2-3B-Instruct \     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-3-2)    --enable-lora \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-3-3)    --lora-modules sql-lora=jeeejeee/llama32-3b-text2sql-spider`

The server entrypoint accepts all other LoRA configuration parameters (`max_loras`, `max_lora_rank`, `max_cpu_loras`, etc.), which will apply to all forthcoming requests. Upon querying the `/models` endpoint, we should see our LoRA along with its base model (if `jq` is not installed, you can follow [this guide](https://jqlang.org/download/) to install it.):

Command

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-1)curl localhost:8000/v1/models | jq . [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-2){     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-3)    "object": "list",    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-4)    "data": [        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-5)        {            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-6)            "id": "meta-llama/Llama-3.2-3B-Instruct",            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-7)            "object": "model",            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-8)            ...        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-9)        },        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-10)        {            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-11)            "id": "sql-lora",            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-12)            "object": "model",            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-13)            ...        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-14)        }    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-15)    ] [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-4-16)}`

Requests can specify the LoRA adapter as if it were any other model via the `model` request parameter. The requests will be processed according to the server-wide LoRA configuration (i.e. in parallel with base model requests, and potentially other LoRA adapter requests if they were provided and `max_loras` is set high enough).

The following is an example request

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-5-1)curl http://localhost:8000/v1/completions \     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-5-2)    -H "Content-Type: application/json" \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-5-3)    -d '{        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-5-4)        "model": "sql-lora",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-5-5)        "prompt": "San Francisco is a",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-5-6)        "max_tokens": 7,        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-5-7)        "temperature": 0    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-5-8)    }' | jq`

## Dynamically serving LoRA Adapters[¶](https://docs.vllm.ai/en/latest/features/lora/#dynamically-serving-lora-adapters "Permanent link")

In addition to serving LoRA adapters at server startup, the vLLM server supports dynamically configuring LoRA adapters at runtime through dedicated API endpoints and plugins. This feature can be particularly useful when the flexibility to change models on-the-fly is needed.

Warning

This feature comes with security risks. It should not be used in production unless it is an isolated, fully trusted environment.

To enable dynamic LoRA configuration, ensure that the environment variable `VLLM_ALLOW_RUNTIME_LORA_UPDATING` is set to `True`.

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-6-1)export VLLM_ALLOW_RUNTIME_LORA_UPDATING=True`

### Using API Endpoints[¶](https://docs.vllm.ai/en/latest/features/lora/#using-api-endpoints "Permanent link")

Loading a LoRA Adapter:

To dynamically load a LoRA adapter, send a POST request to the `/v1/load_lora_adapter` endpoint with the necessary details of the adapter to be loaded. The request payload should include the name and path to the LoRA adapter.

Example request to load a LoRA adapter:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-7-1)curl -X POST http://localhost:8000/v1/load_lora_adapter \ [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-7-2)-H "Content-Type: application/json" \ [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-7-3)-d '{     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-7-4)    "lora_name": "sql_adapter",    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-7-5)    "lora_path": "/path/to/sql-lora-adapter" [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-7-6)}'`

Upon a successful request, the API will respond with a `200 OK` status code from `vllm serve`, and `curl` returns the response body: `Success: LoRA adapter 'sql_adapter' added successfully`. If an error occurs, such as if the adapter cannot be found or loaded, an appropriate error message will be returned.

Unloading a LoRA Adapter:

To unload a LoRA adapter that has been previously loaded, send a POST request to the `/v1/unload_lora_adapter` endpoint with the name or ID of the adapter to be unloaded.

Upon a successful request, the API responds with a `200 OK` status code from `vllm serve`, and `curl` returns the response body: `Success: LoRA adapter 'sql_adapter' removed successfully`.

Example request to unload a LoRA adapter:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-8-1)curl -X POST http://localhost:8000/v1/unload_lora_adapter \ [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-8-2)-H "Content-Type: application/json" \ [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-8-3)-d '{     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-8-4)    "lora_name": "sql_adapter" [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-8-5)}'`

### Using Plugins[¶](https://docs.vllm.ai/en/latest/features/lora/#using-plugins "Permanent link")

Alternatively, you can use the LoRAResolver plugin to dynamically load LoRA adapters. LoRAResolver plugins enable you to load LoRA adapters from both local and remote sources such as local file system and S3. On every request, when there's a new model name that hasn't been loaded yet, the LoRAResolver will try to resolve and load the corresponding LoRA adapter.

You can set up multiple LoRAResolver plugins if you want to load LoRA adapters from different sources. For example, you might have one resolver for local files and another for S3 storage. vLLM will load the first LoRA adapter that it finds.

You can either install existing plugins or implement your own. By default, vLLM comes with a [resolver plugin to load LoRA adapters from a local directory, as well as a resolver plugin to load LoRA adapters from repositories on Hugging Face Hub](https://github.com/vllm-project/vllm/tree/main/vllm/plugins/lora_resolvers) To enable either of these resolvers, you must `set VLLM_ALLOW_RUNTIME_LORA_UPDATING` to True.

*   To leverage a local directory, set `VLLM_PLUGINS` to include `lora_filesystem_resolver` and set `VLLM_LORA_RESOLVER_CACHE_DIR` to a local directory. When vLLM receives a request using a LoRA adapter `foobar`, it will first look in the local directory for a directory `foobar`, and attempt to load the contents of that directory as a LoRA adapter. If successful, the request will complete as normal and that adapter will then be available for normal use on the server.
*   To leverage repositories on Hugging Face Hub, set `VLLM_PLUGINS` to include `lora_hf_hub_resolver` and set `VLLM_LORA_RESOLVER_HF_REPO_LIST` to a comma separated list of repository IDs on Hugging Face Hub. When vLLM receives a request for the LoRA adapter `my/repo/subpath`, it will download the adapter at the `subpath` of `my/repo` if it exists and contains an `adapter_config.json`, then build a request to the cached dir for the adapter, similar to the `lora_filesystem_resolver`. Please note that enabling remote downloads is insecure and not intended for use in production environments.

Alternatively, follow these example steps to implement your own plugin:

1.  Implement the LoRAResolver interface.
    
    Example of a simple S3 LoRAResolver implementation
    
    `[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-1)import os [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-2)import s3fs [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-3)from vllm.lora.request import LoRARequest [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-4)from vllm.lora.resolver import LoRAResolver [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-5)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-6)class S3LoRAResolver(LoRAResolver):     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-7)    def __init__(self):        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-8)        self.s3 = s3fs.S3FileSystem()        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-9)        self.s3_path_format = os.getenv("S3_PATH_TEMPLATE")        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-10)        self.local_path_format = os.getenv("LOCAL_PATH_TEMPLATE") [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-11)    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-12)    async def resolve_lora(self, base_model_name, lora_name):        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-13)        s3_path = self.s3_path_format.format(base_model_name=base_model_name, lora_name=lora_name)        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-14)        local_path = self.local_path_format.format(base_model_name=base_model_name, lora_name=lora_name) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-15)        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-16)        # Download the LoRA from S3 to the local path        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-17)        await self.s3._get(            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-18)            s3_path, local_path, recursive=True, maxdepth=1        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-19)        ) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-20)        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-21)        lora_request = LoRARequest(            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-22)            lora_name=lora_name,            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-23)            lora_path=local_path,            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-24)            lora_int_id=abs(hash(lora_name)),        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-25)        )        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-9-26)        return lora_request`
    
2.  Register [`LoRAResolver`](https://docs.vllm.ai/en/latest/api/vllm/lora/resolver/#vllm.lora.resolver.LoRAResolver "            LoRAResolver") plugin.
    
    `[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-10-1)from vllm.lora.resolver import LoRAResolverRegistry [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-10-2)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-10-3)s3_resolver = S3LoRAResolver() [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-10-4)LoRAResolverRegistry.register_resolver("s3_resolver", s3_resolver)`
    
    For more details, refer to the [vLLM's Plugins System](https://docs.vllm.ai/en/latest/design/plugin_system/).
    

### In-Place LoRA Reloading[¶](https://docs.vllm.ai/en/latest/features/lora/#in-place-lora-reloading "Permanent link")

When dynamically loading LoRA adapters, you may need to replace an existing adapter with updated weights while keeping the same name. The `load_inplace` parameter enables this functionality. This commonly occurs in asynchronous reinforcement learning setups, where adapters are continuously updated and swapped in without interrupting ongoing inference.

When `load_inplace=True`, vLLM will replace the existing adapter with the new one.

Example request to load or replace a LoRA adapter with the same name:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-11-1)curl -X POST http://localhost:8000/v1/load_lora_adapter \ [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-11-2)-H "Content-Type: application/json" \ [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-11-3)-d '{     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-11-4)    "lora_name": "my-adapter",    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-11-5)    "lora_path": "/path/to/adapter/v2",    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-11-6)    "load_inplace": true [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-11-7)}'`

## New format for `--lora-modules`[¶](https://docs.vllm.ai/en/latest/features/lora/#new-format-for-lora-modules "Permanent link")

In the previous version, users would provide LoRA modules via the following format, either as a key-value pair or in JSON format. For example:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-12-1)--lora-modules  sql-lora=jeeejeee/llama32-3b-text2sql-spider`

This would only include the `name` and `path` for each LoRA module, but did not provide a way to specify a `base_model_name`. Now, you can specify a base\_model\_name alongside the name and path using JSON format. For example:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-13-1)--lora-modules '{"name": "sql-lora", "path": "jeeejeee/llama32-3b-text2sql-spider", "base_model_name": "meta-llama/Llama-3.2-3B-Instruct"}'`

To provide the backward compatibility support, you can still use the old key-value format (name=path), but the `base_model_name` will remain unspecified in that case.

## Mixing 2D and 3D MoE LoRA Adapters[¶](https://docs.vllm.ai/en/latest/features/lora/#mixing-2d-and-3d-moe-lora-adapters "Permanent link")

To serve 2D-format(based on `megatron`) and 3D-format (based on `peft`) adapters from the same engine instance, start the server with `--enable-mixed-moe-lora-format` and declare the layout of each adapter explicitly via the `is_3d_lora_weight` field.

Server startup (static modules):

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-14-1)vllm serve Qwen/Qwen3.6-35B-A3B \     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-14-2)    --enable-lora \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-14-3)    --enable-mixed-moe-lora-format \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-14-4)    --tensor-parallel-size 4 \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-14-5)    --enable-expert-parallel \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-14-6)    --lora-modules \        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-14-7)        '{"name": "lora-2d", "path": "jeeejeee/qwen36-35ba3b-2d-weights-poken-lora", "is_3d_lora_weight": false}' \        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-14-8)        '{"name": "lora-3d", "path": "jeeejeee/qwen36-35ba3b-moe-all-linear-poken-lora", "is_3d_lora_weight": true}'`

Dynamic load via `/v1/load_lora_adapter`:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-15-1)curl -X POST http://localhost:8000/v1/load_lora_adapter \ [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-15-2)-H "Content-Type: application/json" \ [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-15-3)-d '{     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-15-4)    "lora_name": "lora-3d",    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-15-5)    "lora_path": "/path/to/3d-format-lora",    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-15-6)    "is_3d_lora_weight": true [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-15-7)}'`

You must know your adapter's layout

Under `--enable-mixed-moe-lora-format`, vLLM trusts whatever `is_3d_lora_weight` the caller declares. Loading checks reject fused 3D expert weights routed to a 2D wrapper without the required flags, but do not validate every layout mismatch. A wrong declaration can still cause loading failures or incorrect outputs. Confirm the layout before serving:

*   **2D (per-expert, megatron-style)** → set `is_3d_lora_weight: false`. Adapter keys look like `...experts.{idx}.gate_proj.lora_A.weight`, `...experts.{idx}.up_proj.lora_A.weight`, `...experts.{idx}.down_proj.lora_A.weight` — one set per expert.
*   **3D (fused, peft-style)** → set `is_3d_lora_weight: true`. Adapter keys look like `...experts.gate_up_proj.lora_A.weight`, `...experts.down_proj.lora_A.weight` — a single tensor that stacks all experts on the leading dim.

When `--enable-mixed-moe-lora-format` is **not** set, `is_3d_lora_weight` is ignored: vLLM picks the wrapper from the base model's `is_3d_moe_weight` and the adapter is required to match. The field is also ignored for non-MoE models.

For a model using a 2D MoE wrapper (such as Qwen3-MoE), loading fused 3D expert adapter weights requires both `enable_mixed_moe_lora_format=True` on the engine and `is_3d_lora_weight=True` on the request. Otherwise, adapter loading raises a `ValueError` naming these settings before activation.

## LoRA model lineage in model card[¶](https://docs.vllm.ai/en/latest/features/lora/#lora-model-lineage-in-model-card "Permanent link")

The new format of `--lora-modules` is mainly to support the display of parent model information in the model card. Here's an explanation of how your current response supports this:

*   The `parent` field of LoRA model `sql-lora` now links to its base model `meta-llama/Llama-3.2-3B-Instruct`. This correctly reflects the hierarchical relationship between the base model and the LoRA adapter.
*   The `root` field points to the artifact location of the lora adapter.

Command output

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-1)$ curl http://localhost:8000/v1/models [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-2)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-3){     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-4)    "object": "list",    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-5)    "data": [        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-6)        {        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-7)        "id": "meta-llama/Llama-3.2-3B-Instruct",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-8)        "object": "model",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-9)        "created": 1715644056,        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-10)        "owned_by": "vllm",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-11)        "root": "meta-llama/Llama-3.2-3B-Instruct",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-12)        "parent": null,        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-13)        "permission": [            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-14)            {            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-15)            .....            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-16)            }        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-17)        ]        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-18)        },        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-19)        {        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-20)        "id": "sql-lora",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-21)        "object": "model",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-22)        "created": 1715644056,        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-23)        "owned_by": "vllm",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-24)        "root": "jeeejeee/llama32-3b-text2sql-spider",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-25)        "parent": "meta-llama/Llama-3.2-3B-Instruct",        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-26)        "permission": [            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-27)            {            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-28)            ....            [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-29)            }        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-30)        ]        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-31)        }    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-32)    ] [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-16-33)}`

## LoRA Support for Tower and Connector of Multi-Modal Model[¶](https://docs.vllm.ai/en/latest/features/lora/#lora-support-for-tower-and-connector-of-multi-modal-model "Permanent link")

Currently, vLLM experimentally supports LoRA for the Tower and Connector components of multi-modal models. To enable this feature, you need to implement the corresponding token helper functions for the tower and connector. For more details on the rationale behind this approach, please refer to [PR 26674](https://github.com/vllm-project/vllm/pull/26674). We welcome contributions to extend LoRA support to additional models' tower and connector. Please refer to [Issue 31479](https://github.com/vllm-project/vllm/issues/31479) to check the current model support status.

## Default LoRA Models For Multimodal Models[¶](https://docs.vllm.ai/en/latest/features/lora/#default-lora-models-for-multimodal-models "Permanent link")

Some models, e.g., [Granite Speech](https://huggingface.co/ibm-granite/granite-speech-3.3-8b) and [Phi-4-multimodal-instruct](https://huggingface.co/microsoft/Phi-4-multimodal-instruct) multimodal, contain LoRA adapter(s) that are expected to always be applied when a given modality is present. This can be a bit tedious to manage with the above approaches, as it requires the user to send the [`LoRARequest`](https://docs.vllm.ai/en/latest/api/vllm/lora/request/#vllm.lora.request.LoRARequest "            LoRARequest") (offline) or to filter requests between the base model and LoRA model (server) depending on the content of the request's multimodal data.

To this end, we allow registration of default multimodal LoRAs to handle this automatically, where users can map each modality to a LoRA adapter to automatically apply it when the corresponding inputs are present. Note that currently, we only allow one LoRA per prompt; if several modalities are provided, each of which are registered to a given modality, none of them will be applied.

Example usage for offline inference

``[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-1)from transformers import AutoTokenizer [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-2)from vllm import LLM, SamplingParams [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-3)from vllm.assets.audio import AudioAsset [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-4)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-5)model_id = "ibm-granite/granite-speech-3.3-2b" [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-6)tokenizer = AutoTokenizer.from_pretrained(model_id) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-7)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-8)def get_prompt(question: str, has_audio: bool):     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-9)    """Build the input prompt to send to vLLM."""    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-10)    if has_audio:        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-11)        question = f"<|audio|>{question}"    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-12)    chat = [        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-13)        {"role": "user", "content": question},    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-14)    ]    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-15)    return tokenizer.apply_chat_template(chat, tokenize=False) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-16) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-17)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-18)llm = LLM(     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-19)    model=model_id,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-20)    enable_lora=True,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-21)    max_lora_rank=64,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-22)    max_model_len=2048,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-23)    limit_mm_per_prompt={"audio": 1},    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-24)    # Will always pass a [`LoRARequest`][vllm.lora.request.LoRARequest] with the `model_id`    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-25)    # whenever audio is contained in the request data.    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-26)    default_mm_loras = {"audio": model_id},    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-27)    enforce_eager=True, [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-28)) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-29)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-30)question = "can you transcribe the speech into a written format?" [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-31)prompt_with_audio = get_prompt(     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-32)    question=question,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-33)    has_audio=True, [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-34)) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-35)audio = AudioAsset("mary_had_lamb").audio_and_sample_rate [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-36)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-37)inputs = {     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-38)    "prompt": prompt_with_audio,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-39)    "multi_modal_data": {        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-40)        "audio": audio,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-41)    } [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-42)} [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-43) [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-44)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-45)outputs = llm.generate(     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-46)    inputs,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-47)    sampling_params=SamplingParams(        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-48)        temperature=0.2,        [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-49)        max_tokens=64,    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-50)    ), [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-17-51))``

You can also pass a json dictionary of `--default-mm-loras` mapping modalities to LoRA model IDs. For example, when starting the server:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-18-1)vllm serve ibm-granite/granite-speech-3.3-2b \     [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-18-2)    --max-model-len 2048 \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-18-3)    --enable-lora \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-18-4)    --default-mm-loras '{"audio":"ibm-granite/granite-speech-3.3-2b"}' \    [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-18-5)    --max-lora-rank 64`

Note: Default multimodal LoRAs are currently only available for `.generate` and chat completions.

## Sequence-Classification LoRA Adapters[¶](https://docs.vllm.ai/en/latest/features/lora/#sequence-classification-lora-adapters "Permanent link")

vLLM supports PEFT sequence-classification adapters that save a complete, single-layer linear classification head through `modules_to_save`. The saved module must be named `score` or `classifier`.

See [classification\_with\_lora\_offline.py](https://github.com/vllm-project/vllm/blob/main/examples/pooling/classify/classification_with_lora_offline.py) for an offline classification example using a LoRA adapter.

To batch adapters with different `num_labels`, set the maximum number of labels:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-19-1)vllm serve model --enable-lora --max-lora-cls-labels 8`

The equivalent [`LLM`](https://docs.vllm.ai/en/latest/api/vllm/entrypoints/llm/#vllm.entrypoints.llm.LLM "            LLM") argument is `max_lora_cls_labels`. It defaults to the base model's `num_labels`, and each request returns its adapter's number of labels.

This support has the following limitations:

*   A classification head stored as float32 is converted to the runtime head dtype when it is loaded.
*   Token-classification adapters are not supported by this feature.

## Using Tips[¶](https://docs.vllm.ai/en/latest/features/lora/#using-tips "Permanent link")

### Configuring `max_lora_rank`[¶](https://docs.vllm.ai/en/latest/features/lora/#configuring-max_lora_rank "Permanent link")

The `--max-lora-rank` parameter controls the maximum rank allowed for LoRA adapters. This setting affects memory allocation and performance:

*   **Set it to the maximum rank** among all LoRA adapters you plan to use
*   **Avoid setting it too high** - using a value much larger than needed wastes memory and can cause performance issues

For example, if your LoRA adapters have ranks \[16, 32, 64\], use `--max-lora-rank 64` rather than 256

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-20-1)# Good: matches actual maximum rank [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-20-2)vllm serve model --enable-lora --max-lora-rank 64 [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-20-3)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-20-4)# Bad: unnecessarily high, wastes memory [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-20-5)vllm serve model --enable-lora --max-lora-rank 256`

### Restricting LoRA to Specific Modules[¶](https://docs.vllm.ai/en/latest/features/lora/#restricting-lora-to-specific-modules "Permanent link")

The `--lora-target-modules` parameter allows you to restrict which model modules have LoRA applied at deployment time. This is useful for performance tuning when you only need LoRA on specific layers:

`[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-21-1)# Apply LoRA only to output projection layers [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-21-2)vllm serve model --enable-lora --lora-target-modules o_proj [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-21-3)[](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-21-4)# Apply LoRA to multiple specific modules [](https://docs.vllm.ai/en/latest/features/lora/#__codelineno-21-5)vllm serve model --enable-lora --lora-target-modules o_proj qkv_proj down_proj`

When `--lora-target-modules` is not specified, LoRA will be applied to all supported modules in the model. This parameter accepts module suffixes (the last component of the module name), such as `o_proj`, `qkv_proj`, `gate_proj`, etc.

October 9, 2026

Back to top