MoRIIOConnector Usage Guide - vLLM         

You are viewing the latest developer preview docs. [Click here](https://docs.vllm.ai/en/stable/features/moriio_connector_usage/) to view docs for the latest stable release.

[](https://github.com/vllm-project/vllm/issues/new?template=100-documentation.yml&title=%5BDocs%5D%20Feedback%20for%20%60%2Fen%2Flatest%2Ffeatures%2Fmoriio_connector_usage%2F%60&body=%F0%9F%93%84%20**Reference%3A**%0Ahttps%3A%2F%2Fdocs.vllm.ai%2Fen%2Flatest%2Ffeatures%2Fmoriio_connector_usage%2F%0A%0A%F0%9F%93%9D%20**Feedback%3A**%0A_Your%20response_ "Provide feedback")[](https://github.com/vllm-project/vllm/edit/main/docs/features/moriio_connector_usage.md "Edit this page")

# MoRIIOConnector Usage Guide[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#moriioconnector-usage-guide "Permanent link")

`MoRIIOConnector` is a high-performance KV connector used for KV cache transfer in PD disaggregated deployments, built on ROCm's [MoRI-IO](https://github.com/rocm/mori) communication library for point-to-point communication with ultra-low overhead.

## Prerequisites[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#prerequisites "Permanent link")

### Installation[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#installation "Permanent link")

**Docker:** MoRI is shipped with the official ROCm vLLM image: `vllm/vllm-openai-rocm:nightly`.

**Manual installation:** MoRI wheel can be installed with

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-0-1)pip install amd_mori`

Refer to the [Dockerfile.rocm\_base](https://github.com/vllm-project/vllm/blob/main/docker/Dockerfile.rocm_base) for more information, or [official MoRI repository](https://github.com/rocm/mori) for instructions on how to build MoRI from source.

For instructions on installing appropriate NIC userspace libraries, see [Installing NIC userspace libraries](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#appendix-installing-nic-userspace-libraries).

## Basic usage (single host)[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#basic-usage-single-host "Permanent link")

Start the proxy first; the producer and consumer instances will retry registration until the proxy is reachable.

### Producer (prefiller) configuration[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#producer-prefiller-configuration "Permanent link")

Start a prefiller instance that produces KV caches

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-1)# Prefill instance (GPU 0-3)  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-2)export VLLM_ROCM_USE_AITER=1 [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-3)export CUDA_VISIBLE_DEVICES=0,1,2,3 [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-4)export HIP_VISIBLE_DEVICES=0,1,2,3 [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-5)[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-6)vllm serve Qwen/Qwen3-235B-A22B-FP8 \   [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-7)  -tp 4 \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-8)  --port 20005 \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-9)  --gpu-memory-utilization 0.9 \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-10)  --kv-transfer-config '{    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-11)    "kv_connector": "MoRIIOConnector",    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-12)    "kv_role": "kv_producer",    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-13)    "kv_connector_extra_config": {      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-14)      "proxy_ip": "127.0.0.1",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-15)      "proxy_ping_port": "36367",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-16)      "http_port": "20005",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-17)      "handshake_port": "6301",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-18)      "notify_port": "6105"    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-19)    }  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-1-20)  }'`

### Consumer (decoder) configuration[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#consumer-decoder-configuration "Permanent link")

Start a decoder instance that consumes KV caches:

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-1)# Decode instance (GPU 4-7) [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-2)export VLLM_ROCM_USE_AITER=1 [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-3)export CUDA_VISIBLE_DEVICES=4,5,6,7 [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-4)export HIP_VISIBLE_DEVICES=4,5,6,7 [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-5)[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-6)vllm serve Qwen/Qwen3-235B-A22B-FP8 \   [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-7)  -tp 4 \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-8)  --port 40005 \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-9)  --gpu-memory-utilization 0.9 \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-10)  --kv-transfer-config '{    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-11)    "kv_connector": "MoRIIOConnector",    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-12)    "kv_role": "kv_consumer",    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-13)    "kv_connector_extra_config": {      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-14)      "proxy_ip": "127.0.0.1",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-15)      "http_port": "40005",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-16)      "proxy_ping_port": "36367",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-17)      "handshake_port": "7301",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-18)      "notify_port": "7501"    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-19)    }  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-2-20)  }'`

### Proxy server[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#proxy-server "Permanent link")

The proxy fronts the producer and consumer instances and routes incoming requests to them. `vllm-router` is the recommended proxy; it can be installed manually or run as a Docker container. Note that the port `36367` below is the `proxy_ping_port` configured on each vLLM instance.

**Docker:**

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-3-1)docker run \   [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-3-2)  --network host \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-3-3)  vllm/vllm-router:nightly \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-3-4)  vllm-router \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-3-5)  --vllm-pd-disaggregation \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-3-6)  --kv-connector moriio \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-3-7)  --vllm-discovery-address "0.0.0.0:36367"`

**Manual install:**

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-4-1)pip install vllm-router [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-4-2)vllm-router \   [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-4-3)  --vllm-pd-disaggregation \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-4-4)  --kv-connector moriio \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-4-5)  --vllm-discovery-address "0.0.0.0:36367"`

Alternatively, you can use the reference implementation proxy shipped with vLLM:

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-5-1)cd <path_to>/vllm [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-5-2)pip install quart aiohttp msgpack [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-5-3)python examples/disaggregated/disaggregated_serving/moriio_toy_proxy_server.py`

## Configuration[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#configuration "Permanent link")

The connector is configured at two levels: the application level and the transport level.

### Application-level configuration[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#application-level-configuration "Permanent link")

**Modes:** MoRI has two modes of operation: WRITE and READ mode.

*   In WRITE mode, the producer actively pushes computed KV blocks after every layer into the consumer's memory.
*   In READ mode, the consumer pulls the KV blocks from the producer all at once, as soon as it has been notified those blocks are ready.

WRITE mode is used by default. READ mode can be configured by setting `--kv-transfer-config.kv_connector_extra_config.read_mode true`.

**Control-plane configuration:** MoRI moves KV bytes over RDMA/xGMI, but producers and consumers also need out-of-band TCP channels for handshake, block id exchange, liveness, and completion signaling. These keys live under `kv_connector_extra_config`:

*   `proxy_ip`: IP address of the disaggregation proxy/router that fronts the prefiller and decoder. Each vLLM instance uses it to register itself and to send heartbeats so the proxy knows where to route incoming requests.
*   `proxy_ping_port`: TCP port on `proxy_ip` where the proxy listens for instance heartbeats and registration messages. Used to detect dead vLLM instances and keep routing tables fresh.
*   `http_port`: HTTP port that this vLLM instance exposes its OpenAI-compatible API on. The proxy registers this port, and forwards user requests to this port once it has picked an instance.
*   `handshake_port`: TCP port used for the one-time MoRI engine handshake between a prefiller and a decoder. The two sides exchange RDMA engine descriptors here before any KV transfer can happen.
*   `notify_port`: TCP port used for control and synchronization messages between prefiller and decoder. Used differently in the two modes:
    *   WRITE mode: **Block allocation:** the decoder notifies the prefiller about its block ids, so the prefiller can push its computed KV blocks into the correct place on the decoder instance. **Completion:** once all blocks have been transferred, the prefiller notifies the decoder that it's safe to use its blocks.
    *   READ mode: **Completion:** once the decoder has read all blocks from the prefiller, it notifies the prefiller so it can free its KV cache blocks.

Note

`notify_port` is used as a _base_ port: each (DP rank, TP rank) pair within an instance uses `notify_port + offset` where the offset is based on the rank. Make sure the range starting at `notify_port` is free on the host.

### Transport configuration[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#transport-configuration "Permanent link")

MoRI has two transport backends: RDMA and xGMI. You can select backend using `--kv-transfer-config.kv_connector_extra_config.backend $BACKEND`, with `$BACKEND` being `rdma` or `xgmi`. RDMA is the default backend and should be used in multi-node deployments.

The configuration options for each backend are as follows.

#### RDMA backend[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#rdma-backend "Permanent link")

*   `qp_per_transfer`: number of RDMA Queue Pairs (QPs) used per transfer. More QPs let a single transfer be striped over multiple QPs to increase NIC concurrency, at the cost of more RDMA resources.
*   `post_batch_size`: how many RDMA Work Requests (WR) are batched into one `ibv_post_send` doorbell. Defaults to -1, meaning the backend default. Larger batches reduce the posting overhead per WR.
*   `num_workers`: number of worker threads MoRI uses to post and poll transfer completions.

Advanced users can also configure MoRI itself using environment variables such as `MORI_IO_QP_MAX_SEND_WR`, `MORI_IO_QP_MAX_CQE`, etc. These are MoRI library variables and are separate from vLLM's own `VLLM_MORIIO_*` settings. Refer to the [MoRI repository](https://github.com/rocm/mori) for more information.

#### xGMI backend[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#xgmi-backend "Permanent link")

Use xGMI when the prefiller and decoder run on the same physical host so transfers go over the AMD GPU fabric and skip the NIC entirely. Currently only configured using MoRI-specific environment variables; see the [MoRI repository](https://github.com/rocm/mori).

## Multi-node deployment[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#multi-node-deployment "Permanent link")

The example below shows how to run a 1P1D deployment on two nodes. We run the proxy on the same node as the prefill instance.

### On both nodes[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#on-both-nodes "Permanent link")

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-6-1)# Set on both nodes before running any command [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-6-2)export PREFILL_IP=<node1-ip> [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-6-3)export DECODE_IP=<node2-ip>`

### On node 1[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#on-node-1 "Permanent link")

Start the proxy first as described in [Proxy server](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#proxy-server), then start the prefill instance:

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-1)docker run \   [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-2)  --name moriio-prefill \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-3)  --init --network host --ipc host --privileged \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-4)  --security-opt seccomp=unconfined \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-5)  --ulimit memlock=-1 --ulimit stack=67108864 --shm-size 256G \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-6)  --group-add video --group-add render \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-7)  --device /dev/kfd --device /dev/dri --device /dev/infiniband \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-8)  -e VLLM_ROCM_USE_AITER=1 \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-9)  vllm/vllm-openai-rocm:nightly \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-10)  deepseek-ai/DeepSeek-R1-0528 \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-11)    --port 8100 \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-12)    --tensor-parallel-size 8 \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-13)    --enable-expert-parallel \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-14)    --gpu-memory-utilization 0.8 \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-15)    --trust-remote-code \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-16)    --kv-transfer-config '{      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-17)      "kv_connector": "MoRIIOConnector",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-18)      "kv_role": "kv_producer",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-19)      "kv_connector_extra_config": {        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-20)        "proxy_ip": "'"${PREFILL_IP}"'",        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-21)        "proxy_ping_port": "36367",        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-22)        "http_port": "8100",        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-23)        "handshake_port": "6301",        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-24)        "notify_port": "61005"      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-25)      }    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-7-26)    }'`

### On node 2[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#on-node-2 "Permanent link")

Decode instance:

`[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-1)docker run \   [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-2)  --name moriio-decode \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-3)  --init --network host --ipc host --privileged \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-4)  --security-opt seccomp=unconfined \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-5)  --ulimit memlock=-1 --ulimit stack=67108864 --shm-size 256G \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-6)  --group-add video --group-add render \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-7)  --device /dev/kfd --device /dev/dri --device /dev/infiniband \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-8)  -e VLLM_ROCM_USE_AITER=1 \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-9)  vllm/vllm-openai-rocm:nightly \  [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-10)  deepseek-ai/DeepSeek-R1-0528 \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-11)    --port 8200 \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-12)    --tensor-parallel-size 8 \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-13)    --gpu-memory-utilization 0.8 \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-14)    --trust-remote-code \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-15)    --enable-expert-parallel \    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-16)    --kv-transfer-config '{      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-17)      "kv_connector": "MoRIIOConnector",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-18)      "kv_role": "kv_consumer",      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-19)      "kv_connector_extra_config": {        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-20)        "proxy_ip": "'"${PREFILL_IP}"'",        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-21)        "proxy_ping_port": "36367",        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-22)        "http_port": "8200",        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-23)        "handshake_port": "6301",        [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-24)        "notify_port": "61005"      [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-25)      }    [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-8-26)    }'`

## Troubleshooting[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#troubleshooting "Permanent link")

### `availDevices.size() > 0` assertion failure[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#availdevicessize-0-assertion-failure "Permanent link")

**Problem:** vLLM fails to launch with the following log:

``[](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-9-1)libibverbs: Warning: Driver bnxt_re does not support the kernel ABI of 6 (supports 1 to 1) for device /sys/class/infiniband/rdma4 [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-9-2)... [](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#__codelineno-9-3)ker: /app/mori/src/io/rdma/backend_impl.cpp: mori::io::RdmaManager::RdmaManager(const RdmaBackendConfig, application::RdmaContext *): Assertion `availDevices.size() > 0' failed.``

**Fix:** The installed RDMA userspace libraries do not match the driver and firmware version installed on the host. You must install NIC userspace libraries corresponding to your RDMA kernel module and firmware version. See [Installing NIC userspace libraries](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#appendix-installing-nic-userspace-libraries) for more information.

## Appendix: installing NIC userspace libraries[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#appendix-installing-nic-userspace-libraries "Permanent link")

To run MoRI with RDMA, your environment must have the necessary RDMA userspace libraries installed that match the associated kernel module and firmware version.

The official image `vllm/vllm-openai-rocm:nightly` comes pre-installed with userspace libraries for the following NICs and kernel module versions:

*   AINIC (AMD Pensando Pollara): version `1.117.5-a-77`, ships `libionic1=54.0-187-1`, tested with `ionic-dkms=26.03.3.001`
*   Thor2 (Broadcom): version `235.2.86.0`, tested with `bnxt-en-dkms=1.10.3.235.2.86.0`, `bnxt-re-dkms=235.2.86.0`

Refer to [Dockerfile.rocm](https://github.com/vllm-project/vllm/blob/main/docker/Dockerfile.rocm) for more details. For users with NICs, kernel modules, and/or FW other than those stated above we refer to the vendors' own installation instructions.

## Further reading[¶](https://docs.vllm.ai/en/latest/features/moriio_connector_usage/#further-reading "Permanent link")

*   [Next-Level Inference: Why Your Single-Node vLLM Setup Needs Prefill-Decode Disaggregation](https://vllm.ai/blog/2026-04-07-moriio-kv-connector).

September 11, 2026

Back to top