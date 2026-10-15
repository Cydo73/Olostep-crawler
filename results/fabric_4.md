executor — Fabric documentation         

# `executor`[¶](#module-fabric.executor "Permalink to this headline")

_class_ fabric.executor.Executor(_collection: Collection_, _config: Optional\[Config\] \= None_, _core: Optional\[ParseResult\] \= None_)[¶](#fabric.executor.Executor "Permalink to this definition")

[`Executor`](https://docs.pyinvoke.org/en/latest/api/executor.html#invoke.executor.Executor "(in Invoke)") subclass which understands Fabric concepts.

Designed to work in tandem with Fabric’s [`@task`](tasks.html#fabric.tasks.task "fabric.tasks.task")/[`Task`](tasks.html#fabric.tasks.Task "fabric.tasks.Task"), and is capable of acting on information stored on the resulting objects – such as default host lists.

This class is written to be backwards compatible with vanilla Invoke-level tasks, which it simply delegates to its superclass.

Please see the parent class’ [`documentation`](https://docs.pyinvoke.org/en/latest/api/executor.html#invoke.executor.Executor "(in Invoke)") for details on most public API members and object lifecycle.

normalize\_hosts(_hosts_)[¶](#fabric.executor.Executor.normalize_hosts "Permalink to this definition")

Normalize mixed host-strings-or-kwarg-dicts into kwarg dicts only.

In other words, transforms data taken from the CLI (–hosts, always strings) or decorator arguments (may be strings or kwarg dicts) into kwargs suitable for creating Connection instances.

Subclasses may wish to override or extend this to perform, for example, database or custom config file lookups (vs this default behavior, which is to simply assume that strings are ‘host’ kwargs).

Parameters

**hosts** – Potentially heterogenous list of host connection values, as per the `hosts` param to [`task`](tasks.html#fabric.tasks.task "fabric.tasks.task").

Returns

Homogenous list of Connection init kwarg dicts.

parameterize(_call_, _connection\_init\_kwargs_)[¶](#fabric.executor.Executor.parameterize "Permalink to this definition")

Parameterize a Call with its Context set to a per-host Connection.

Parameters

*   **call** – The generic `Call` being parameterized.
    
*   **connection\_init\_kwargs** – The dict of [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") init params/kwargs to attach to the resulting [`ConnectionCall`](tasks.html#fabric.tasks.ConnectionCall "fabric.tasks.ConnectionCall").
    

Returns

[`ConnectionCall`](tasks.html#fabric.tasks.ConnectionCall "fabric.tasks.ConnectionCall").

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
*   [`executor`](#)
*   [`group`](group.html)
*   [`runners`](runners.html)
*   [`tasks`](tasks.html)
*   [`testing`](testing.html)
*   [`transfer`](transfer.html)
*   [`tunnels`](tunnels.html)
*   [`util`](util.html)

* * *

*   [Main website](https://www.fabfile.org)

### Quick search

 

### Donate/support

Professionally-supported Fabric is available with the [Tidelift Subscription](https://tidelift.com/subscription/pkg/pypi-fabric?utm_source=pypi-fabric&utm_medium=referral&utm_campaign=docs).

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/api/executor.rst.txt)

[**AI-powered ad network for devs.** Get your message in front of the right developers with EthicalAds.](https://server.ethicalads.io/proxy/click/8174/01a13ea8-5829-7d32-876f-15c0c1b0820d/)

[Ads by EthicalAds](https://www.ethicalads.io/advertisers/?ref=ea-text)

Close Ad

![](https://server.ethicalads.io/proxy/view/8174/01a13ea8-5829-7d32-876f-15c0c1b0820d/)