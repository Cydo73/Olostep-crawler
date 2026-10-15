Command-line interface — Fabric documentation         

Command-line interface[¶](#command-line-interface "Permalink to this headline")
===============================================================================

This page documents the details of Fabric’s command-line interface, `fab`.

Options & arguments[¶](#options-arguments "Permalink to this headline")
-----------------------------------------------------------------------

Note

By default, `fab` honors all of the same CLI options as [Invoke’s ‘inv’ program](https://docs.pyinvoke.org/en/latest/invoke.html#inv "(in Invoke)"); only additions and overrides are listed here!

For example, Fabric implements [`--prompt-for-passphrase`](#cmdoption-prompt-for-passphrase) and [`--prompt-for-login-password`](#cmdoption-prompt-for-login-password) because they are SSH specific, but it inherits a related option – [–prompt-for-sudo-password](https://docs.pyinvoke.org/en/latest/invoke.html#prompt-for-sudo-password "(in Invoke)") – from Invoke, which handles sudo autoresponse concerns.

\-H, \--hosts[¶](#cmdoption-H "Permalink to this definition")

Takes a comma-separated string listing hostnames against which tasks should be executed, in serial. See [Runtime specification of host lists](#runtime-hosts).

\-i, \--identity[¶](#cmdoption-i "Permalink to this definition")

Overrides the `key_filename` value in the `connect_kwargs` config setting (which is read by [`Connection`](api/connection.html#fabric.connection.Connection "fabric.connection.Connection"), and eventually makes its way into Paramiko; see the docstring for [`Connection`](api/connection.html#fabric.connection.Connection "fabric.connection.Connection") for details.)

Typically this can be thought of as identical to `ssh -i <path>`, i.e. supplying a specific, runtime private key file. Like `ssh -i`, it builds an iterable of strings and may be given multiple times.

New in version 3.1: this also ends up in the `authentication.identities` [configuration value](concepts/configuration.html) and will be referenced by [`fabric.auth.OpenSSHAuthStrategy`](api/auth.html#fabric.auth.OpenSSHAuthStrategy "fabric.auth.OpenSSHAuthStrategy"), if in use.

Default: `[]`.

\--prompt-for-login-password[¶](#cmdoption-prompt-for-login-password "Permalink to this definition")

Causes Fabric to prompt ‘up front’ for a value to store as the `connect_kwargs.password` config setting (used by Paramiko when authenticating via passwords and, in some versions, also used for key passphrases.) Useful if you do not want to configure such values in on-disk conf files or via shell environment variables.

\--prompt-for-passphrase[¶](#cmdoption-prompt-for-passphrase "Permalink to this definition")

Causes Fabric to prompt ‘up front’ for a value to store as the `connect_kwargs.passphrase` config setting (used by Paramiko to decrypt private key files.) Useful if you do not want to configure such values in on-disk conf files or via shell environment variables.

\-S, \--ssh-config[¶](#cmdoption-S "Permalink to this definition")

Takes a path to load as a runtime SSH config file. See [Loading and using ssh\_config files](concepts/configuration.html#ssh-config).

\-t, \--connect-timeout[¶](#cmdoption-t "Permalink to this definition")

Takes an integer of seconds after which connection should time out. Supplies the default value for the `timeouts.connect` config setting.

Seeking & loading tasks[¶](#seeking-loading-tasks "Permalink to this headline")
-------------------------------------------------------------------------------

`fab` follows all the same rules as Invoke’s [collection loading](https://docs.pyinvoke.org/en/latest/concepts/loading.html#collection-discovery "(in Invoke)"), with the sole exception that the default collection name sought is `fabfile` instead of `tasks`. Thus, whenever Invoke’s documentation mentions `tasks` or `tasks.py`, Fabric substitutes `fabfile` / `fabfile.py`.

For example, if your current working directory is `/home/myuser/projects/mywebapp`, running `fab --list` will cause Fabric to look for `/home/myuser/projects/mywebapp/fabfile.py` (or `/home/myuser/projects/mywebapp/fabfile/__init__.py` - Python’s import system treats both the same). If it’s not found there, `/home/myuser/projects/fabfile.py` is sought next; and so forth.

Runtime specification of host lists[¶](#runtime-specification-of-host-lists "Permalink to this headline")
---------------------------------------------------------------------------------------------------------

While advanced use cases may need to take matters into their own hands, you can go reasonably far with the core [`--hosts`](#cmdoption-H) flag, which specifies one or more hosts the given task(s) should execute against.

By default, execution is a serial process: for each task on the command line, run it once for each host given to [`--hosts`](#cmdoption-H). Imagine tasks that simply print `Running <task name> on <host>!`:

$ fab --hosts host1,host2,host3 taskA taskB
Running taskA on host1!
Running taskA on host2!
Running taskA on host3!
Running taskB on host1!
Running taskB on host2!
Running taskB on host3!

Note

When [`--hosts`](#cmdoption-H) is not given, `fab` behaves similarly to Invoke’s [command-line interface](https://docs.pyinvoke.org/en/latest/invoke.html#inv "(in Invoke)"), generating regular instances of [`Context`](https://docs.pyinvoke.org/en/latest/api/context.html#invoke.context.Context "(in Invoke)") instead of [`Connections`](api/connection.html#fabric.connection.Connection "fabric.connection.Connection").

Executing arbitrary/ad-hoc commands[¶](#executing-arbitrary-ad-hoc-commands "Permalink to this headline")
---------------------------------------------------------------------------------------------------------

`fab` leverages a lesser-known command line convention and may be called in the following manner:

$ fab \[options\] -- \[shell command\]

where everything after the `--` is turned into a temporary [`Connection.run`](api/connection.html#fabric.connection.Connection.run "fabric.connection.Connection.run") call, and is not parsed for `fab` options. If you’ve specified a host list via an earlier task or the core CLI flags, this usage will act like a one-line anonymous task.

For example, let’s say you wanted kernel info for a bunch of systems:

$ fab -H host1,host2,host3 -- uname -a

Such a command is equivalent to the following Fabric library code:

from fabric import Group

Group('host1', 'host2', 'host3').run("uname -a")

Most of the time you will want to just write out the task in your fabfile (anything you use once, you’re likely to use again) but this feature provides a handy, fast way to dash off an SSH-borne command while leveraging predefined connection settings.

[![Logo](_static/logo.png)](index.html)

[Fabric](index.html)
====================

[](index.html)

Pythonic remote execution

### Navigation

*   [Getting started](getting-started.html)

*   [Authentication](concepts/authentication.html)
*   [Configuration](concepts/configuration.html)
*   [Networking](concepts/networking.html)

*   [Command-line interface](#)
    *   [Options & arguments](#options-arguments)
    *   [Seeking & loading tasks](#seeking-loading-tasks)
    *   [Runtime specification of host lists](#runtime-specification-of-host-lists)
    *   [Executing arbitrary/ad-hoc commands](#executing-arbitrary-ad-hoc-commands)

*   [`auth`](api/auth.html)
*   [`config`](api/config.html)
*   [`connection`](api/connection.html)
*   [`exceptions`](api/exceptions.html)
*   [`executor`](api/executor.html)
*   [`group`](api/group.html)
*   [`runners`](api/runners.html)
*   [`tasks`](api/tasks.html)
*   [`testing`](api/testing.html)
*   [`transfer`](api/transfer.html)
*   [`tunnels`](api/tunnels.html)
*   [`util`](api/util.html)

* * *

*   [Main website](https://www.fabfile.org)

### Quick search

 

### Donate/support

Professionally-supported Fabric is available with the [Tidelift Subscription](https://tidelift.com/subscription/pkg/pypi-fabric?utm_source=pypi-fabric&utm_medium=referral&utm_campaign=docs).

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](_sources/cli.rst.txt)