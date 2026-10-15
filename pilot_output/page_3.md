Authentication — Fabric documentation         

# Authentication[¶](#authentication "Permalink to this headline")

Even in the ‘vanilla’ OpenSSH client, authenticating to remote servers involves multiple potential sources for secrets and configuration; Fabric not only supports most of those, but has more of its own. This document outlines the available methods for setting authentication secrets.

Note

Since Fabric itself tries not to reinvent too much Paramiko functionality, most of the time configuring authentication values boils down to “how to set keyword argument values for [`SSHClient.connect`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient.connect "(in Paramiko)")”, which in turn means to set values inside either the `connect_kwargs` [config](configuration.html) subtree, or the `connect_kwargs` keyword argument of [`Connection`](../api/connection.html#fabric.connection.Connection "fabric.connection.Connection").

## Private key files[¶](#private-key-files "Permalink to this headline")

Private keys stored on-disk are probably the most common auth mechanism for SSH. Fabric offers multiple methods of configuring which paths to use, most of which end up merged into one list of paths handed to `SSHClient.connect(key_filename=[...])`, in the following order:

*   If a `key_filename` key exists in the `connect_kwargs` argument to [`Connection`](../api/connection.html#fabric.connection.Connection "fabric.connection.Connection"), they come first in the list. (This is basically the “runtime” option for non-CLI users.)
    
*   The config setting `connect_kwargs.key_filename` can be set in a number of ways (as per the [config docs](configuration.html)) including via the [`--identity`](../cli.html#cmdoption-i) CLI flag (which sets the `overrides` level of the config; so when this flag is used, key filename values from other config sources will be overridden.) This value comes next in the overall list.
    
*   Using an [ssh\_config](configuration.html#ssh-config) file with `IdentityFile` directives lets you share configuration with other SSH clients; such values come last.
    

### Encryption passphrases[¶](#encryption-passphrases "Permalink to this headline")

If your private key file is protected via a passphrase, it can be supplied in a handful of ways:

*   The `connect_kwargs.passphrase` config option is the most direct way to supply a passphrase to be used automatically.
    
    Note
    
    Using actual on-disk config files for this type of material isn’t always wise, but recall that the [configuration system](configuration.html) is capable of loading data from other sources, such as your shell environment or even arbitrary remote databases.
    
*   If you prefer to enter the passphrase manually at runtime, you may use the command-line option [`--prompt-for-passphrase`](../cli.html#cmdoption-prompt-for-passphrase), which will cause Fabric to interactively prompt the user at the start of the process, and store the entered value in `connect_kwargs.passphrase` (at the ‘overrides’ level.)
    

## Private key objects[¶](#private-key-objects "Permalink to this headline")

Instantiate your own [`PKey`](https://docs.paramiko.org/en/latest/api/keys.html#paramiko.pkey.PKey "(in Paramiko)") object (see its subclasses’ API docs for details) and place it into `connect_kwargs.pkey`. That’s it! You’ll be responsible for any handling of passphrases, if the key material you’re loading (these classes can load from file paths or strings) is encrypted.

## SSH agents[¶](#ssh-agents "Permalink to this headline")

By default (similar to how OpenSSH behaves) Paramiko will attempt to connect to a running SSH agent (Unix style, e.g. a live `SSH_AUTH_SOCK`, or Pageant if one is on Windows). This can be disabled by setting `connect_kwargs.allow_agent` to `False`.

## Passwords[¶](#passwords "Permalink to this headline")

Password authentication is relatively straightforward:

*   You can configure it via `connect_kwargs.password` directly.
    
*   If you want to be prompted for it at the start of a session, specify [`--prompt-for-login-password`](../cli.html#cmdoption-prompt-for-login-password).
    

## GSSAPI[¶](#gssapi "Permalink to this headline")

Fabric doesn’t provide any extra GSSAPI support on top of Paramiko’s existing connect-time parameters (see e.g. `gss_kex`/`gss_auth`/`gss_host`/etc in [`SSHClient.connect`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient.connect "(in Paramiko)")) and the modules implementing the functionality itself (such as [`paramiko.ssh_gss`](https://docs.paramiko.org/en/latest/api/ssh_gss.html#module-paramiko.ssh_gss "(in Paramiko)").) Thus, as usual, you should be looking to modify the `connect_kwargs` configuration tree.

[![Logo](../_static/logo.png)](../index.html)

# [Fabric](../index.html)

[](../index.html)

Pythonic remote execution

### Navigation

*   [Getting started](../getting-started.html)

*   [Authentication](#)
    *   [Private key files](#private-key-files)
    *   [Private key objects](#private-key-objects)
    *   [SSH agents](#ssh-agents)
    *   [Passwords](#passwords)
    *   [GSSAPI](#gssapi)
*   [Configuration](configuration.html)
*   [Networking](networking.html)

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

[**AI-powered ad network for devs.** Get your message in front of the right developers with EthicalAds.](https://server.ethicalads.io/proxy/click/8174/01a1298a-bdfb-7900-8ac7-5497104a41ad/)

[Ads by EthicalAds](https://www.ethicalads.io/advertisers/topics/security-privacy/?ref=ea-text)

Close Ad

![](https://server.ethicalads.io/proxy/view/8174/01a1298a-bdfb-7900-8ac7-5497104a41ad/)

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/concepts/authentication.rst.txt)