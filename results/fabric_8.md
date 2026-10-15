tunnels — Fabric documentation         

# `tunnels`[¶](#module-fabric.tunnels "Permalink to this headline")

Tunnel and connection forwarding internals.

If you’re looking for simple, end-user-focused connection forwarding, please see [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection"), e.g. [`Connection.forward_local`](connection.html#fabric.connection.Connection.forward_local "fabric.connection.Connection.forward_local").

_class_ fabric.tunnels.Tunnel(_channel_, _sock_, _finished_)[¶](#fabric.tunnels.Tunnel "Permalink to this definition")

Bidirectionally forward data between an SSH channel and local socket.

New in version 2.0.

read\_and\_write(_reader_, _writer_, _chunk\_size_)[¶](#fabric.tunnels.Tunnel.read_and_write "Permalink to this definition")

Read `chunk_size` from `reader`, writing result to `writer`.

Returns `None` if successful, or `True` if the read was empty.

New in version 2.0.

_class_ fabric.tunnels.TunnelManager(_local\_host_, _local\_port_, _remote\_host_, _remote\_port_, _transport_, _finished_)[¶](#fabric.tunnels.TunnelManager "Permalink to this definition")

Thread subclass for tunnelling connections over SSH between two endpoints.

Specifically, one instance of this class is sufficient to sit around forwarding any number of individual connections made to one end of the tunnel or the other. If you need to forward connections between more than one set of ports, you’ll end up instantiating multiple TunnelManagers.

Wraps a [`Transport`](https://docs.paramiko.org/en/latest/api/transport.html#paramiko.transport.Transport "(in Paramiko)"), which should already be connected to the remote server.

New in version 2.0.

[![Logo](../_static/logo.png)](../index.html)

# [Fabric](../index.html)

[](../index.html)

Pythonic remote execution

### Navigation

*   [Getting started](../getting-started.html)

*   [Authentication](../concepts/authentication.html)
*   [Configuration](../concepts/configuration.html)
*   [Networking](../concepts/networking.html)

*   [Command-line interface](../cli.html)

*   [`auth`](auth.html)
*   [`config`](config.html)
*   [`connection`](connection.html)
*   [`exceptions`](exceptions.html)
*   [`executor`](executor.html)
*   [`group`](group.html)
*   [`runners`](runners.html)
*   [`tasks`](tasks.html)
*   [`testing`](testing.html)
*   [`transfer`](transfer.html)
*   [`tunnels`](#)
*   [`util`](util.html)

* * *

*   [Main website](https://www.fabfile.org)

### Quick search

 

### Donate/support

Professionally-supported Fabric is available with the [Tidelift Subscription](https://tidelift.com/subscription/pkg/pypi-fabric?utm_source=pypi-fabric&utm_medium=referral&utm_campaign=docs).

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/api/tunnels.rst.txt)

[**AI-powered ad network for devs.** Get your message in front of the right developers with EthicalAds.](https://server.ethicalads.io/proxy/click/8174/01a13ea8-5bc5-7531-b298-051169083158/)

[Ads by EthicalAds](https://www.ethicalads.io/advertisers/?ref=ea-text)

Close Ad

![](https://server.ethicalads.io/proxy/view/8174/01a13ea8-5bc5-7531-b298-051169083158/)