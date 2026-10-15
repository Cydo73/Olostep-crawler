Networking — Fabric documentation         

# Networking[¶](#networking "Permalink to this headline")

## SSH connection gateways[¶](#ssh-connection-gateways "Permalink to this headline")

### Background[¶](#background "Permalink to this headline")

When connecting to well-secured networks whose internal hosts are not directly reachable from the Internet, a common pattern is “bouncing”, “gatewaying” or “proxying” SSH connections via an intermediate host (often called a “bastion”, “gateway” or “jump box”).

Gatewaying requires making an initial/outer SSH connection to the gateway system, then using that connection as a transport for the “real” connection to the final/internal host.

At a basic level, one could `ssh gatewayhost`, then `ssh internalhost` from the resulting shell. This works for individual long-running sessions, but becomes a burden when it must be done frequently.

There are two gateway solutions available in Fabric, mirroring the functionality of OpenSSH’s client: `ProxyJump` style (easier, less overhead, can be nested) or `ProxyCommand` style (more overhead, can’t be nested, sometimes more flexible). Both support the usual range of configuration sources: Fabric’s own config framework, SSH config files, or runtime parameters.

### `ProxyJump`[¶](#proxyjump "Permalink to this headline")

This style of gateway uses the SSH protocol’s `direct-tcpip` channel type - a lightweight method of requesting that the gateway’s `sshd` open a connection on our behalf to another system. (This has been possible in OpenSSH server for a long time; support in OpenSSH’s client is new as of 7.3.)

Channel objects (instances of [`paramiko.channel.Channel`](https://docs.paramiko.org/en/latest/api/channel.html#paramiko.channel.Channel "(in Paramiko)")) implement Python’s socket API and are thus usable in place of real operating system sockets for nearly any Python code.

`ProxyJump` style gatewaying is simple to use: create a new [`Connection`](../api/connection.html#fabric.connection.Connection "fabric.connection.Connection") object parameterized for the gateway, and supply it as the `gateway` parameter when creating your inner/real [`Connection`](../api/connection.html#fabric.connection.Connection "fabric.connection.Connection"):

from fabric import Connection

c \= Connection('internalhost', gateway\=Connection('gatewayhost'))

As with any other [`Connection`](../api/connection.html#fabric.connection.Connection "fabric.connection.Connection"), the gateway connection may be configured with its own username, port number, and so forth. (This includes `gateway` itself - they can be chained indefinitely!)

### `ProxyCommand`[¶](#proxycommand "Permalink to this headline")

The traditional OpenSSH command-line client has long offered a `ProxyCommand` directive (see [man ssh\_config](http://man.openbsd.org/ssh_config)), which pipes the inner connection’s input and output through an arbitrary local subprocess.

Compared to `ProxyJump` style gateways, this adds overhead (the extra subprocess) and can’t easily be nested. In trade, it allows for advanced tricks like use of SOCKS proxies, or custom filtering/gatekeeping applications.

`ProxyCommand` subprocesses are typically another `ssh` command, such as `ssh -W %h:%p gatewayhost`; or (on SSH versions lacking `-W`) the widely available `netcat`, via `ssh gatewayhost nc %h %p`.

Fabric supports `ProxyCommand` by accepting command string objects in the `gateway` kwarg of [`Connection`](../api/connection.html#fabric.connection.Connection "fabric.connection.Connection"); this is used to populate a [`paramiko.proxy.ProxyCommand`](https://docs.paramiko.org/en/latest/api/proxy.html#paramiko.proxy.ProxyCommand "(in Paramiko)") object at connection time.

### Additional concerns[¶](#additional-concerns "Permalink to this headline")

If you’re unsure which of the two approaches to use: use `ProxyJump` style. It performs better, uses fewer resources on your local system, and has an easier-to-use API.

Warning

Requesting both types of gateways simultaneously to the same host (i.e. supplying a [`Connection`](../api/connection.html#fabric.connection.Connection "fabric.connection.Connection") as the `gateway` via kwarg or config, _and_ loading a config file containing `ProxyCommand`) is considered an error and will result in an exception.

[![Logo](../_static/logo.png)](../index.html)

# [Fabric](../index.html)

[](../index.html)

Pythonic remote execution

### Navigation

*   [Getting started](../getting-started.html)

*   [Authentication](authentication.html)
*   [Configuration](configuration.html)
*   [Networking](#)
    *   [SSH connection gateways](#ssh-connection-gateways)

*   [Command-line interface](../cli.html)

*   [`auth`](../api/auth.html)
*   [`config`](../api/config.html)
*   [`connection`](../api/connection.html)
*   [`exceptions`](../api/exceptions.html)
*   [`executor`](../api/executor.html)
*   [`group`](../api/group.html)
*   [`runners`](../api/runners.html)
*   [`tasks`](../api/tasks.html)
*   [`testing`](../api/testing.html)
*   [`transfer`](../api/transfer.html)
*   [`tunnels`](../api/tunnels.html)
*   [`util`](../api/util.html)

* * *

*   [Main website](https://www.fabfile.org)

### Quick search

 

### Donate/support

Professionally-supported Fabric is available with the [Tidelift Subscription](https://tidelift.com/subscription/pkg/pypi-fabric?utm_source=pypi-fabric&utm_medium=referral&utm_campaign=docs).

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/concepts/networking.rst.txt)

[**Built an AI plugin?** Add it free to HOL's open directory for Claude, Codex, Gemini & MCP. **List It**](https://server.ethicalads.io/proxy/click/10872/01a1299e-787b-7a72-b408-08e5dd8eccde/)

[Ads by EthicalAds](https://www.ethicalads.io/advertisers/topics/backend-web/?ref=ea-text)

Close Ad

![](https://server.ethicalads.io/proxy/view/10872/01a1299e-787b-7a72-b408-08e5dd8eccde/)