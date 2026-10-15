auth — Fabric documentation         

`auth`[¶](#module-fabric.auth "Permalink to this headline")
===========================================================

_class_ fabric.auth.OpenSSHAuthStrategy(_ssh\_config_, _fabric\_config_, _username_)[¶](#fabric.auth.OpenSSHAuthStrategy "Permalink to this definition")

Auth strategy that tries very hard to act like the OpenSSH client.

Warning

As of version 3.1, this class is **EXPERIMENTAL** and **incomplete**. It works best with passphraseless (eg ssh-agent) private key auth for now and will grow more features in future releases.

For example, it accepts a [`SSHConfig`](https://docs.paramiko.org/en/latest/api/config.html#paramiko.config.SSHConfig "(in Paramiko)") and uses any relevant `IdentityFile` directives from that object, along with keys from your home directory and any local SSH agent. Keys specified at runtime are tried last, just as with `ssh -i /path/to/key` (this is one departure from the legacy/off-spec auth behavior observed in older Paramiko and Fabric versions).

We explicitly do not document the full details here, because the point is to match the documented/observed behavior of OpenSSH. Please see the [ssh](https://man.openbsd.org/ssh) and [ssh\_config](https://man.openbsd.org/ssh_config) man pages for more information.

New in version 3.1.

\_\_init\_\_(_ssh\_config_, _fabric\_config_, _username_)[¶](#fabric.auth.OpenSSHAuthStrategy.__init__ "Permalink to this definition")

Extends superclass with additional inputs.

Specifically:

*   `fabric_config`, a `fabric.Config` instance for the current session.
    
*   `username`, which is unified by our intended caller so we don’t have to - it’s a synthesis of CLI, runtime, invoke/fabric-configuration, and ssh\_config configuration.
    

Also handles connecting to an SSH agent, if possible, for easier lifecycle tracking.

close()[¶](#fabric.auth.OpenSSHAuthStrategy.close "Permalink to this definition")

Shut down any resources we ourselves opened up.

[![Logo](../_static/logo.png)](../index.html)

[Fabric](../index.html)
=======================

[](../index.html)

Pythonic remote execution

### Navigation

*   [Getting started](../getting-started.html)

*   [Authentication](../concepts/authentication.html)
*   [Configuration](../concepts/configuration.html)
*   [Networking](../concepts/networking.html)

*   [Command-line interface](../cli.html)

*   [`auth`](#)
*   [`config`](config.html)
*   [`connection`](connection.html)
*   [`exceptions`](exceptions.html)
*   [`executor`](executor.html)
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

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/api/auth.rst.txt)