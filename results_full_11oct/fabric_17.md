runners — Fabric documentation         

# `runners`[¶](#module-fabric.runners "Permalink to this headline")

_class_ fabric.runners.Remote(_\*args_, _\*\*kwargs_)[¶](#fabric.runners.Remote "Permalink to this definition")

Run a shell command over an SSH connection.

This class subclasses [`invoke.runners.Runner`](https://docs.pyinvoke.org/en/latest/api/runners.html#invoke.runners.Runner "(in Invoke)"); please see its documentation for most public API details.

Note

[`Remote`](#fabric.runners.Remote "fabric.runners.Remote")’s `__init__` method expects a [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") (or subclass) instance for its `context` argument.

New in version 2.0.

\_\_init\_\_(_\*args_, _\*\*kwargs_)[¶](#fabric.runners.Remote.__init__ "Permalink to this definition")

Thin wrapper for superclass’ `__init__`; please see it for details.

Additional keyword arguments defined here are listed below.

Parameters

**inline\_env** ([_bool_](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)")) – Whether to ‘inline’ shell env vars as prefixed parameters, instead of trying to submit them via `Channel.update_environment`. Default: `True`.

Changed in version 2.3: Added the `inline_env` parameter.

Changed in version 3.0: Changed the default value of `inline_env` from `False` to `True`.

handle\_window\_change(_signum_, _frame_)[¶](#fabric.runners.Remote.handle_window_change "Permalink to this definition")

Respond to a [`signal.SIGWINCH`](https://docs.python.org/3/library/signal.html#signal.SIGWINCH "(in Python v3.14)") (as a standard signal handler).

Sends a window resize command via Paramiko channel method.

_class_ fabric.runners.Result(_\*\*kwargs_)[¶](#fabric.runners.Result "Permalink to this definition")

An [`invoke.runners.Result`](https://docs.pyinvoke.org/en/latest/api/runners.html#invoke.runners.Result "(in Invoke)") exposing which [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") was run against.

Exposes all attributes from its superclass, then adds a `.connection`, which is simply a reference to the [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") whose method yielded this result.

New in version 2.0.

[![Logo](https://docs.fabfile.org/en/latest/_static/logo.png)](https://docs.fabfile.org/en/latest/index.html)

# [Fabric](https://docs.fabfile.org/en/latest/index.html)

[](https://docs.fabfile.org/en/latest/index.html)

Pythonic remote execution

### Navigation

*   [Getting started](https://docs.fabfile.org/en/latest/getting-started.html)

*   [Authentication](https://docs.fabfile.org/en/latest/concepts/authentication.html)
*   [Configuration](https://docs.fabfile.org/en/latest/concepts/configuration.html)
*   [Networking](https://docs.fabfile.org/en/latest/concepts/networking.html)

*   [Command-line interface](https://docs.fabfile.org/en/latest/cli.html)

*   [`auth`](https://docs.fabfile.org/en/latest/api/auth.html)
*   [`config`](https://docs.fabfile.org/en/latest/api/config.html)
*   [`connection`](https://docs.fabfile.org/en/latest/api/connection.html)
*   [`exceptions`](https://docs.fabfile.org/en/latest/api/exceptions.html)
*   [`executor`](https://docs.fabfile.org/en/latest/api/executor.html)
*   [`group`](https://docs.fabfile.org/en/latest/api/group.html)
*   [`runners`](#)
*   [`tasks`](https://docs.fabfile.org/en/latest/api/tasks.html)
*   [`testing`](https://docs.fabfile.org/en/latest/api/testing.html)
*   [`transfer`](https://docs.fabfile.org/en/latest/api/transfer.html)
*   [`tunnels`](https://docs.fabfile.org/en/latest/api/tunnels.html)
*   [`util`](https://docs.fabfile.org/en/latest/api/util.html)

* * *

*   [Main website](https://www.fabfile.org)

### Quick search

 

### Donate/support

Professionally-supported Fabric is available with the [Tidelift Subscription](https://tidelift.com/subscription/pkg/pypi-fabric?utm_source=pypi-fabric&utm_medium=referral&utm_campaign=docs).

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](https://docs.fabfile.org/en/latest/_sources/api/runners.rst.txt)