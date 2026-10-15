Configuration — Fabric documentation         

# Configuration[¶](#configuration "Permalink to this headline")

## Basics[¶](#basics "Permalink to this headline")

The heart of Fabric’s configuration system (as with much of the rest of Fabric) relies on Invoke functionality, namely [`invoke.config.Config`](https://docs.pyinvoke.org/en/latest/api/config.html#invoke.config.Config "(in Invoke)") (technically, a lightweight subclass, [`fabric.config.Config`](https://docs.fabfile.org/en/latest/api/config.html#fabric.config.Config "fabric.config.Config")). For practical details on what this means re: configuring Fabric’s behavior, please see [Invoke’s configuration documentation](https://docs.pyinvoke.org/en/latest/concepts/configuration.html#configuration "(in Invoke)").

The primary differences from that document are as follows:

*   The configuration file paths sought are all named `fabric.*` instead of `invoke.*` - e.g. `/etc/fabric.yml` instead of `/etc/invoke.yml`, `~/.fabric.py` instead of `~/.invoke.py`, etc.
    
*   In addition to [Invoke’s own default configuration values](https://docs.pyinvoke.org/en/latest/concepts/configuration.html#default-values "(in Invoke)"), Fabric merges in some of its own, such as the fact that SSH’s default port number is 22. See [Default configuration values](#default-values) for details.
    
*   Fabric has facilities for loading SSH config files, and will automatically create (or update) a configuration subtree on a per [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") basis, loaded with the interpreted SSH configuration for that specific host (since an SSH config file is only ever useful via such a lens). See [Loading and using ssh\_config files](#ssh-config).
    
*   Fabric plans to offer a framework for managing per-host and per-host-collection configuration details and overrides, though this is not yet implemented (it will be analogous to, but improved upon, the `env.hosts` and `env.roles` structures from Fabric 1.x).
    
    > *   This functionality will supplement that of the SSH config loading described earlier; we expect most users will prefer to configure as much as possible via an SSH config file, but not all Fabric settings have `ssh_config` analogues, nor do all use cases fit neatly into such files.
    >     
    

## Default configuration values[¶](#default-configuration-values "Permalink to this headline")

### Overrides of Invoke-level defaults[¶](#overrides-of-invoke-level-defaults "Permalink to this headline")

*   `run.replace_env`: defaults to `True`, instead of `False`, so that remote commands run with a ‘clean’, empty environment instead of inheriting a copy of the current process’ environment.
    
    This is for security purposes: leaking local environment data remotely by default would be unsanitary. It’s also compatible with the behavior of OpenSSH.
    
    See also
    
    The warning under [`paramiko.channel.Channel.set_environment_variable`](https://docs.paramiko.org/en/latest/api/channel.html#paramiko.channel.Channel.set_environment_variable "(in Paramiko)").
    
    Note
    
    This is currently accomplished with a keyword argument override, as the config setting itself was applying to both `run` and `local`. Future updates will ensure the two methods use separate config values.
    

### Extensions to Invoke-level defaults[¶](#extensions-to-invoke-level-defaults "Permalink to this headline")

*   `runners.remote`: In Invoke, the `runners` tree has a single subkey, `local` (mapping to [`Local`](https://docs.pyinvoke.org/en/latest/api/runners.html#invoke.runners.Local "(in Invoke)")). Fabric adds this new subkey, `remote`, which is mapped to [`Remote`](https://docs.fabfile.org/en/latest/api/runners.html#fabric.runners.Remote "fabric.runners.Remote").
    

### New default values defined by Fabric[¶](#new-default-values-defined-by-fabric "Permalink to this headline")

Note

Most of these settings are also available in the constructor of [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection"), if they only need modification on a per-connection basis.

Warning

Many of these are also configurable via [ssh\_config files](#ssh-config). **Such values take precedence over those defined via the core configuration**, so make sure you’re aware of whether you’re loading such files (or [disable them to be sure](#disabling-ssh-config)).

*   `authentication`: Authentication-related options.
    
    > *   `identities`: A list of private key paths ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") or [`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.14)")) to use for authentication. This is filled in by [`fab -i`](https://docs.fabfile.org/en/latest/cli.html#cmdoption-i) as well.
    >     
    > *   `strategy_class`: If given (defaults to `None`), must be a subclass of [`AuthStrategy`](https://docs.paramiko.org/en/latest/api/auth.html#paramiko.auth_strategy.AuthStrategy "(in Paramiko)"); when not `None`, triggers use of this new Paramiko authentication framework. Fabric 3.1 ships with [`OpenSSHAuthStrategy`](https://docs.fabfile.org/en/latest/api/auth.html#fabric.auth.OpenSSHAuthStrategy "fabric.auth.OpenSSHAuthStrategy"); see its API doc entry for how this interacts with things like `connect_kwargs`.
    >     
    
*   `connect_kwargs`: Keyword arguments ([`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)")) given to [`SSHClient.connect`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient.connect "(in Paramiko)") when [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") performs that method call. This is often a way of supplying options Fabric has no native setting for. Default: `{}`.
    
*   `forward_agent`: Whether to attempt forwarding of your local SSH authentication agent to the remote end. Default: `False` (same as in OpenSSH.)
    
*   `gateway`: Used as the default value of the `gateway` kwarg for [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection"). May be any value accepted by that argument. Default: `None`.
    
*   `load_ssh_configs`: Whether to automatically seek out [SSH config files](#ssh-config). When `False`, no automatic loading occurs. Default: `True`.
    
*   `port`: TCP port number used by [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") objects when not otherwise specified. Default: `22`.
    
*   `inline_ssh_env`: Boolean serving as global default for the value of [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection")’s `inline_ssh_env` parameter; see its docs for details. Default: `True`.
    
*   `ssh_config_path`: Runtime SSH config path; see [Loading and using ssh\_config files](#ssh-config). Default: `None`.
    
*   `timeouts`: Various timeouts, specifically:
    
    > *   `connect`: Connection timeout, in seconds; defaults to `None`, meaning no timeout / block forever.
    >     
    
*   `user`: Username given to the remote `sshd` when connecting. Default: your local system username.
    

## Loading and using `ssh_config` files[¶](#loading-and-using-ssh-config-files "Permalink to this headline")

### How files are loaded[¶](#how-files-are-loaded "Permalink to this headline")

Fabric uses Paramiko’s SSH config file machinery to load and parse `ssh_config`\-format files (following OpenSSH’s behavior re: which files to load, when possible):

*   An already-parsed [`SSHConfig`](https://docs.paramiko.org/en/latest/api/config.html#paramiko.config.SSHConfig "(in Paramiko)") object may be given to [`Config.__init__`](https://docs.fabfile.org/en/latest/api/config.html#fabric.config.Config.__init__ "fabric.config.Config.__init__") via its `ssh_config` keyword argument; if this value is given, no files are loaded, even if they exist.
    
*   A runtime file path may be specified via configuration itself, as the `ssh_config_path` key; such a path will be loaded into a new [`SSHConfig`](https://docs.paramiko.org/en/latest/api/config.html#paramiko.config.SSHConfig "(in Paramiko)") object at the end of [`Config.__init__`](https://docs.fabfile.org/en/latest/api/config.html#fabric.config.Config.__init__ "fabric.config.Config.__init__") and no other files will be sought out.
    
    > *   It will be filled in by the `fab` CLI tool if the [`--ssh-config`](https://docs.fabfile.org/en/latest/cli.html#cmdoption-S) flag is given.
    >     
    
*   If no runtime config (object or path) was given to [`Config.__init__`](https://docs.fabfile.org/en/latest/api/config.html#fabric.config.Config.__init__ "fabric.config.Config.__init__"), it will automatically seek out and load `~/.ssh/config` and/or `/etc/ssh/ssh_config`, if they exist (and in that order.)
    
    Note
    
    Rules present in both files will result in the user-level file ‘winning’, as the first rule found during lookup is always used.
    
*   If none of the above vectors yielded SSH config data, a blank/empty [`SSHConfig`](https://docs.paramiko.org/en/latest/api/config.html#paramiko.config.SSHConfig "(in Paramiko)") is the final result.
    
*   Regardless of how the object was generated, it is exposed as `Config.base_ssh_config`.
    

### `Connection`’s use of `ssh_config` values[¶](#connection-s-use-of-ssh-config-values "Permalink to this headline")

[`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") objects expose a per-host ‘view’ of their config’s SSH data (obtained via [`lookup`](https://docs.paramiko.org/en/latest/api/config.html#paramiko.config.SSHConfig.lookup "(in Paramiko)")) as [`Connection.ssh_config`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection.ssh_config "fabric.connection.Connection.ssh_config"). [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") itself references these values as described in the following subsections, usually as simple defaults for the appropriate config key or parameter (`port`, `forward_agent`, etc.)

Unless otherwise specified, these values override regular configuration values for the same keys, but may themselves be overridden by [`Connection.__init__`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection.__init__ "fabric.connection.Connection.__init__") parameters.

Take for example a `~/.fabric.yaml`:

user: foo

Absent any other configuration, `Connection('myhost')` connects as the `foo` user.

If we also have an `~/.ssh/config`:

Host \*
    User bar

then `Connection('myhost')` connects as `bar` (the SSH config wins over the Fabric config.)

_However_, in both cases, `Connection('myhost', user='biz')` will connect as `biz`.

Note

The below sections use capitalized versions of `ssh_config` keys for easier correlation with `man ssh_config`, **but** the actual [`SSHConfig`](https://docs.paramiko.org/en/latest/api/config.html#paramiko.config.SSHConfig "(in Paramiko)") data structure is normalized to lowercase keys, since SSH config files are technically case-insensitive.

#### Connection parameters[¶](#connection-parameters "Permalink to this headline")

*   `Hostname`: replaces the original value of `host` (which is preserved as `.original_host`.)
    
*   `Port`: supplies the default value for the `port` config option / parameter.
    
*   `User`: supplies the default value for the `user` config option / parameter.
    
*   `ConnectTimeout`: sets the default value for the `timeouts.connect` config option / `timeout` parameter.
    

#### Proxying[¶](#proxying "Permalink to this headline")

*   `ProxyCommand`: supplies default (string) value for `gateway`.
    
*   `ProxyJump`: supplies default ([`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection")) value for `gateway`.
    
    *   Nested-style `ProxyJump`, i.e. `user1@hop1.host,user2@hop2.host,...`, will result in an appropriate series of nested `gateway` values under the hood - as if the user had manually specified `Connecton(..., gateway=Connection('user1@hop1.host', gateway=Connection('user2@hop2.host', gateway=...)))`.
        

Note

If both are specified for a given host, `ProxyJump` will override `ProxyCommand`. This is slightly different from OpenSSH, where the order the directives are loaded determines which one wins. Doing so on our end (where we view the config as a dictionary structure) requires additional work.

#### Authentication[¶](#authentication "Permalink to this headline")

*   `ForwardAgent`: controls default behavior of `forward_agent`.
    
*   `IdentityFile`: appends to the `key_filename` key within `connect_kwargs` (similar to [`--identity`](https://docs.fabfile.org/en/latest/cli.html#cmdoption-i).)
    

### Disabling (most) `ssh_config` loading[¶](#disabling-most-ssh-config-loading "Permalink to this headline")

Users who need tighter control over how their environment gets configured may want to disable the automatic loading of system/user level SSH config files; this can prevent hard-to-expect errors such as a new user’s `~/.ssh/config` overriding values that are being set in the regular config hierarchy.

To do so, simply set the top level config option `load_ssh_configs` to `False`.

Note

Changing this setting does _not_ disable loading of runtime-level config files (e.g. via [`-F`](https://docs.pyinvoke.org/en/latest/invoke.html#cmdoption-F "(in Invoke)")). If a user is explicitly telling us to load such a file, we assume they know what they’re doing.

[![Logo](https://docs.fabfile.org/en/latest/_static/logo.png)](https://docs.fabfile.org/en/latest/index.html)

# [Fabric](https://docs.fabfile.org/en/latest/index.html)

[](https://docs.fabfile.org/en/latest/index.html)

Pythonic remote execution

### Navigation

*   [Getting started](https://docs.fabfile.org/en/latest/getting-started.html)

*   [Authentication](https://docs.fabfile.org/en/latest/concepts/authentication.html)
*   [Configuration](#)
    *   [Basics](#basics)
    *   [Default configuration values](#default-configuration-values)
    *   [Loading and using `ssh_config` files](#loading-and-using-ssh-config-files)
*   [Networking](https://docs.fabfile.org/en/latest/concepts/networking.html)

*   [Command-line interface](https://docs.fabfile.org/en/latest/cli.html)

*   [`auth`](https://docs.fabfile.org/en/latest/api/auth.html)
*   [`config`](https://docs.fabfile.org/en/latest/api/config.html)
*   [`connection`](https://docs.fabfile.org/en/latest/api/connection.html)
*   [`exceptions`](https://docs.fabfile.org/en/latest/api/exceptions.html)
*   [`executor`](https://docs.fabfile.org/en/latest/api/executor.html)
*   [`group`](https://docs.fabfile.org/en/latest/api/group.html)
*   [`runners`](https://docs.fabfile.org/en/latest/api/runners.html)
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

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](https://docs.fabfile.org/en/latest/_sources/concepts/configuration.rst.txt)