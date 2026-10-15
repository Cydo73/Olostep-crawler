tasks — Fabric documentation         

# `tasks`[¶](#module-fabric.tasks "Permalink to this headline")

_class_ fabric.tasks.ConnectionCall(_\*args_, _\*\*kwargs_)[¶](#fabric.tasks.ConnectionCall "Permalink to this definition")

Subclass of [`invoke.tasks.Call`](https://docs.pyinvoke.org/en/latest/api/tasks.html#invoke.tasks.Call "(in Invoke)") that generates [`Connections`](connection.html#fabric.connection.Connection "fabric.connection.Connection").

\_\_init\_\_(_\*args_, _\*\*kwargs_)[¶](#fabric.tasks.ConnectionCall.__init__ "Permalink to this definition")

Creates a new [`ConnectionCall`](#fabric.tasks.ConnectionCall "fabric.tasks.ConnectionCall").

Performs minor extensions to [`Call`](https://docs.pyinvoke.org/en/latest/api/tasks.html#invoke.tasks.Call "(in Invoke)") – see its docstring for most details. Only specific-to-subclass params are documented here.

Parameters

**init\_kwargs** ([_dict_](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)")) – Keyword arguments used to create a new [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") when the wrapped task is executed. Default: `None`.

_class_ fabric.tasks.Task(_\*args_, _\*\*kwargs_)[¶](#fabric.tasks.Task "Permalink to this definition")

Extends [`invoke.tasks.Task`](https://docs.pyinvoke.org/en/latest/api/tasks.html#invoke.tasks.Task "(in Invoke)") with knowledge of target hosts and similar.

As [`invoke.tasks.Task`](https://docs.pyinvoke.org/en/latest/api/tasks.html#invoke.tasks.Task "(in Invoke)") relegates documentation responsibility to its [`@task`](https://docs.pyinvoke.org/en/latest/api/tasks.html#invoke.tasks.task "(in Invoke)") expression, so we relegate most details to our version of [`@task`](#fabric.tasks.task "fabric.tasks.task") - please see its docs for details.

New in version 2.1.

fabric.tasks.task(_\*args_, _\*\*kwargs_)[¶](#fabric.tasks.task "Permalink to this definition")

Wraps/extends Invoke’s [`@task`](https://docs.pyinvoke.org/en/latest/api/tasks.html#invoke.tasks.task "(in Invoke)") with extra kwargs.

See [`the Invoke-level API docs`](https://docs.pyinvoke.org/en/latest/api/tasks.html#invoke.tasks.task "(in Invoke)") for most details; this Fabric-specific implementation adds the following additional keyword arguments:

Parameters

**hosts** –

An iterable of host-connection specifiers appropriate for eventually instantiating a [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection"). The existence of this argument will trigger automatic parameterization of the task when invoked from the CLI, similar to the behavior of [`--hosts`](../cli.html#cmdoption-H).

Note

This parameterization is “lower-level” than that driven by [`--hosts`](../cli.html#cmdoption-H): if a task decorated with this parameter is executed in a session where [`--hosts`](../cli.html#cmdoption-H) was given, the CLI-driven value will win out.

List members may be one of:

*   A string appropriate for being the first positional argument to [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") - see its docs for details, but these are typically shorthand-only convenience strings like `hostname.example.com` or `user@host:port`.
    
*   A dictionary appropriate for use as keyword arguments when instantiating a [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection"). Useful for values that don’t mesh well with simple strings (e.g. statically defined IPv6 addresses) or to bake in more complex info (eg `connect_timeout`, `connect_kwargs` params like auth info, etc).
    

These two value types _may_ be mixed together in the same list, though we recommend that you keep things homogenous when possible, to avoid confusion when debugging.

Note

No automatic deduplication of values is performed; if you pass in multiple references to the same effective target host, the wrapped task will execute on that host multiple times (including making separate connections).

New in version 2.1.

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
*   [`tasks`](#)
*   [`testing`](testing.html)
*   [`transfer`](transfer.html)
*   [`tunnels`](tunnels.html)
*   [`util`](util.html)

* * *

*   [Main website](https://www.fabfile.org)

### Quick search

 

### Donate/support

Professionally-supported Fabric is available with the [Tidelift Subscription](https://tidelift.com/subscription/pkg/pypi-fabric?utm_source=pypi-fabric&utm_medium=referral&utm_campaign=docs).

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/api/tasks.rst.txt)

[**Monetize your audience:** Fund an OSS project or website with EthicalAds, **a privacy-first ad network**](https://server.ethicalads.io/proxy/click/8175/01a12a78-07ab-7cf3-9ff7-5841570002bd/)

[Ads by EthicalAds](https://www.ethicalads.io/advertisers/?ref=ea-text)

Close Ad

![](https://server.ethicalads.io/proxy/view/8175/01a12a78-07ab-7cf3-9ff7-5841570002bd/)