connection — Fabric documentation         

# `connection`[¶](#module-fabric.connection "Permalink to this headline")

_class_ fabric.connection.Connection(_host_, _user\=None_, _port\=None_, _config\=None_, _gateway\=None_, _forward\_agent\=None_, _connect\_timeout\=None_, _connect\_kwargs\=None_, _inline\_ssh\_env\=None_, _remainder\=None_)[¶](#fabric.connection.Connection "Permalink to this definition")

A connection to an SSH daemon, with methods for commands and file transfer.

**Basics**

This class inherits from Invoke’s [`Context`](https://docs.pyinvoke.org/en/latest/api/context.html#invoke.context.Context "(in Invoke)"), as it is a context within which commands, tasks etc can operate. It also encapsulates a Paramiko [`SSHClient`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient "(in Paramiko)") instance, performing useful high level operations with that [`SSHClient`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient "(in Paramiko)") and [`Channel`](https://docs.paramiko.org/en/latest/api/channel.html#paramiko.channel.Channel "(in Paramiko)") instances generated from it.

Note

Many SSH specific options – such as specifying private keys and passphrases, timeouts, disabling SSH agents, etc – are handled directly by Paramiko and should be specified via the [connect\_kwargs argument](#connect-kwargs-arg) of the constructor.

**Lifecycle**

[`Connection`](#fabric.connection.Connection "fabric.connection.Connection") has a basic “[`create`](#fabric.connection.Connection.__init__ "fabric.connection.Connection.__init__"), [`connect/open`](#fabric.connection.Connection.open "fabric.connection.Connection.open"), [`do work`](#fabric.connection.Connection.run "fabric.connection.Connection.run"), [`disconnect/close`](#fabric.connection.Connection.close "fabric.connection.Connection.close")” lifecycle:

*   [`Instantiation`](#fabric.connection.Connection.__init__ "fabric.connection.Connection.__init__") imprints the object with its connection parameters (but does **not** actually initiate the network connection).
    
    > *   An alternate constructor exists for users [upgrading piecemeal from Fabric 1](https://www.fabfile.org/upgrading.html#from-v1 "(in Fabric)"): [`from_v1`](#fabric.connection.Connection.from_v1 "fabric.connection.Connection.from_v1")
    >     
    
*   Methods like [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run"), [`get`](#fabric.connection.Connection.get "fabric.connection.Connection.get") etc automatically trigger a call to [`open`](#fabric.connection.Connection.open "fabric.connection.Connection.open") if the connection is not active; users may of course call [`open`](#fabric.connection.Connection.open "fabric.connection.Connection.open") manually if desired.
    
*   It’s best to explicitly close your connections when done using them. This can be accomplished by manually calling [`close`](#fabric.connection.Connection.close "fabric.connection.Connection.close"), or by using the object as a contextmanager:
    
    with Connection('host') as c:
       c.run('command')
       c.put('file')
    
    Warning
    
    While Fabric (and Paramiko) attempt to register connections for automatic garbage collection, it’s not currently safe to rely on that feature, as it can lead to end-of-process hangs and similar behavior.
    

Note

This class rebinds [`invoke.context.Context.run`](https://docs.pyinvoke.org/en/latest/api/context.html#invoke.context.Context.run "(in Invoke)") to [`local`](#fabric.connection.Connection.local "fabric.connection.Connection.local") so both remote and local command execution can coexist.

**Configuration**

Most [`Connection`](#fabric.connection.Connection "fabric.connection.Connection") parameters honor [Invoke-style configuration](../concepts/configuration.html) as well as any applicable [SSH config file directives](../concepts/configuration.html#connection-ssh-config). For example, to end up with a connection to `admin@myhost`, one could:

*   Use any built-in config mechanism, such as `/etc/fabric.yml`, `~/.fabric.json`, collection-driven configuration, env vars, etc, stating `user: admin` (or `{"user": "admin"}`, depending on config format.) Then `Connection('myhost')` would implicitly have a `user` of `admin`.
    
*   Use an SSH config file containing `User admin` within any applicable `Host` header (`Host myhost`, `Host *`, etc.) Again, `Connection('myhost')` will default to an `admin` user.
    
*   Leverage host-parameter shorthand (described in [`Config.__init__`](config.html#fabric.config.Config.__init__ "fabric.config.Config.__init__")), i.e. `Connection('admin@myhost')`.
    
*   Give the parameter directly: `Connection('myhost', user='admin')`.
    

The same applies to agent forwarding, gateways, and so forth.

New in version 2.0.

\_\_init\_\_(_host_, _user\=None_, _port\=None_, _config\=None_, _gateway\=None_, _forward\_agent\=None_, _connect\_timeout\=None_, _connect\_kwargs\=None_, _inline\_ssh\_env\=None_, _remainder\=None_)[¶](#fabric.connection.Connection.__init__ "Permalink to this definition")

Set up a new object representing a server connection.

Parameters

*   **host** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) –
    
    the hostname (or IP address) of this connection.
    
    May include shorthand for the `user` and/or `port` parameters, of the form `user@host`, `host:port`, or `user@host:port`.
    
    Note
    
    Due to ambiguity, IPv6 host addresses are incompatible with the `host:port` shorthand (though `user@host` will still work OK). In other words, the presence of >1 `:` character will prevent any attempt to derive a shorthand port number; use the explicit `port` parameter instead.
    
    Note
    
    If `host` matches a `Host` clause in loaded SSH config data, and that `Host` clause contains a `Hostname` directive, the resulting [`Connection`](#fabric.connection.Connection "fabric.connection.Connection") object will behave as if `host` is equal to that `Hostname` value.
    
    In all cases, the original value of `host` is preserved as the `original_host` attribute.
    
    Thus, given SSH config like so:
    
    Host myalias
        Hostname realhostname
    
    a call like `Connection(host='myalias')` will result in an object whose `host` attribute is `realhostname`, and whose `original_host` attribute is `myalias`.
    
*   **user** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – the login user for the remote connection. Defaults to `config.user`.
    
*   **port** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) – the remote port. Defaults to `config.port`.
    
*   **config** –
    
    configuration settings to use when executing methods on this [`Connection`](#fabric.connection.Connection "fabric.connection.Connection") (e.g. default SSH port and so forth).
    
    Should be a [`Config`](config.html#fabric.config.Config "fabric.config.Config") or an [`invoke.config.Config`](https://docs.pyinvoke.org/en/latest/api/config.html#invoke.config.Config "(in Invoke)") (which will be turned into a [`Config`](config.html#fabric.config.Config "fabric.config.Config")).
    
    Default is an anonymous [`Config`](config.html#fabric.config.Config "fabric.config.Config") object.
    
*   **gateway** –
    
    An object to use as a proxy or gateway for this connection.
    
    This parameter accepts one of the following:
    
    *   another [`Connection`](#fabric.connection.Connection "fabric.connection.Connection") (for a `ProxyJump` style gateway);
        
    *   a shell command string (for a `ProxyCommand` style style gateway).
        
    
    Default: `None`, meaning no gatewaying will occur (unless otherwise configured; if one wants to override a configured gateway at runtime, specify `gateway=False`.)
    
    See also
    
    [SSH connection gateways](../concepts/networking.html#ssh-gateways)
    
*   **forward\_agent** ([_bool_](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)")) –
    
    Whether to enable SSH agent forwarding.
    
    Default: `config.forward_agent`.
    
*   **connect\_timeout** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) –
    
    Connection timeout, in seconds.
    
    Default: `config.timeouts.connect`.
    
*   **connect\_kwargs** ([_dict_](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)")) –
    
    Keyword arguments handed verbatim to [`SSHClient.connect`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient.connect "(in Paramiko)") (when [`open`](#fabric.connection.Connection.open "fabric.connection.Connection.open") is called).
    
    [`Connection`](#fabric.connection.Connection "fabric.connection.Connection") tries not to grow additional settings/kwargs of its own unless it is adding value of some kind; thus, `connect_kwargs` is currently the right place to hand in paramiko connection parameters such as `pkey` or `key_filename`. For example:
    
    c \= Connection(
        host\="hostname",
        user\="admin",
        connect\_kwargs\={
            "key\_filename": "/home/myuser/.ssh/private.key",
        },
    )
    
    Default: `config.connect_kwargs`.
    
*   **inline\_ssh\_env** ([_bool_](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)")) –
    
    Whether to send environment variables “inline” as prefixes in front of command strings (`export VARNAME=value && mycommand here`; this is the default behavior), or submit them through the SSH protocol itself.
    
    In Fabric 2.x this defaulted to `False` (try using the protocol behavior), but in 3.x it changed to `True` due to the simple fact that most remote servers are deployed with a restricted `AcceptEnv` setting, making use of the protocol approach non-viable.
    
    The actual default value is the value of the `inline_ssh_env` [configuration value](../concepts/configuration.html#default-values) (which, as above, currently defaults to `True`).
    
    Warning
    
    This functionality does **not** currently perform any shell escaping on your behalf! Be careful when using nontrivial values, and note that you can put in your own quoting, backslashing etc if desired.
    
    Consider using a different approach (such as actual remote shell scripts) if you run into too many issues here.
    
    Note
    
    When serializing into prefixed `FOO=bar` format, we apply the builtin [`sorted`](https://docs.python.org/3/library/functions.html#sorted "(in Python v3.14)") function to the env dictionary’s keys, to remove what would otherwise be ambiguous/arbitrary ordering.
    
    Note
    
    This setting has no bearing on _local_ shell commands; it only affects remote commands, and thus, methods like [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run") and [`sudo`](#fabric.connection.Connection.sudo "fabric.connection.Connection.sudo").
    
*   **remainder** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – Mirrors the same parameter from [`invoke.context.Context`](https://docs.pyinvoke.org/en/latest/api/context.html#invoke.context.Context "(in Invoke)") - is a method of informing called tasks that the CLI parser saw an explicitly marked “don’t parse me” segment of text. See remainder.
    

Raises

[**ValueError**](https://docs.python.org/3/library/exceptions.html#ValueError "(in Python v3.14)") – if user or port values are given via both `host` shorthand _and_ their own arguments. (We [refuse the temptation to guess](http://zen-of-python.info/in-the-face-of-ambiguity-refuse-the-temptation-to-guess.html#12)).

Changed in version 2.3: Added the `inline_ssh_env` parameter.

Changed in version 3.0: `inline_ssh_env` still defaults to the config value, but said config value has now changed and defaults to `True`, not `False`.

close()[¶](#fabric.connection.Connection.close "Permalink to this definition")

Terminate the network connection to the remote end, if open.

If any SFTP sessions are open, they will also be closed.

If no connection or SFTP session is open, this method does nothing.

New in version 2.0.

Changed in version 3.0: Now closes SFTP sessions too (2.x required manually doing so).

connect\_kwargs _\= None_[¶](#fabric.connection.Connection.connect_kwargs "Permalink to this definition")

Keyword arguments given to [`paramiko.client.SSHClient.connect`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient.connect "(in Paramiko)") when [`open`](#fabric.connection.Connection.open "fabric.connection.Connection.open") is called.

connect\_timeout _\= None_[¶](#fabric.connection.Connection.connect_timeout "Permalink to this definition")

Connection timeout

forward\_agent _\= None_[¶](#fabric.connection.Connection.forward_agent "Permalink to this definition")

Whether agent forwarding is enabled.

forward\_local(_local\_port_, _remote\_port\=None_, _remote\_host\='localhost'_, _local\_host\='localhost'_)[¶](#fabric.connection.Connection.forward_local "Permalink to this definition")

Open a tunnel connecting `local_port` to the server’s environment.

For example, say you want to connect to a remote PostgreSQL database which is locked down and only accessible via the system it’s running on. You have SSH access to this server, so you can temporarily make port 5432 on your local system act like port 5432 on the server:

import psycopg2
from fabric import Connection

with Connection('my-db-server').forward\_local(5432):
    db \= psycopg2.connect(
        host\='localhost', port\=5432, database\='mydb'
    )
    \# Do things with 'db' here

This method is analogous to using the `-L` option of OpenSSH’s `ssh` program.

Parameters

*   **local\_port** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) – The local port number on which to listen.
    
*   **remote\_port** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) – The remote port number. Defaults to the same value as `local_port`.
    
*   **local\_host** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – The local hostname/interface on which to listen. Default: `localhost`.
    
*   **remote\_host** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – The remote hostname serving the forwarded remote port. Default: `localhost` (i.e., the host this [`Connection`](#fabric.connection.Connection "fabric.connection.Connection") is connected to.)
    

Returns

Nothing; this method is only useful as a context manager affecting local operating system state.

New in version 2.0.

forward\_remote(_remote\_port_, _local\_port\=None_, _remote\_host\='127.0.0.1'_, _local\_host\='localhost'_)[¶](#fabric.connection.Connection.forward_remote "Permalink to this definition")

Open a tunnel connecting `remote_port` to the local environment.

For example, say you’re running a daemon in development mode on your workstation at port 8080, and want to funnel traffic to it from a production or staging environment.

In most situations this isn’t possible as your office/home network probably blocks inbound traffic. But you have SSH access to this server, so you can temporarily make port 8080 on that server act like port 8080 on your workstation:

from fabric import Connection

c \= Connection('my-remote-server')
with c.forward\_remote(8080):
    c.run("remote-data-writer --port 8080")
    \# Assuming remote-data-writer runs until interrupted, this will
    \# stay open until you Ctrl-C...

This method is analogous to using the `-R` option of OpenSSH’s `ssh` program.

Parameters

*   **remote\_port** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) – The remote port number on which to listen.
    
*   **local\_port** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) – The local port number. Defaults to the same value as `remote_port`.
    
*   **local\_host** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – The local hostname/interface the forwarded connection talks to. Default: `localhost`.
    
*   **remote\_host** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – The remote interface address to listen on when forwarding connections. Default: `127.0.0.1` (i.e. only listen on the remote localhost).
    

Returns

Nothing; this method is only useful as a context manager affecting local operating system state.

New in version 2.0.

_classmethod_ from\_v1(_env_, _\*\*kwargs_)[¶](#fabric.connection.Connection.from_v1 "Permalink to this definition")

Alternate constructor which uses Fabric 1’s `env` dict for settings.

All keyword arguments besides `env` are passed unmolested into the primary constructor.

Warning

Because your own config overrides will win over data from `env`, make sure you only set values you _intend_ to change from your v1 environment!

For details on exactly which `env` vars are imported and what they become in the new API, please see [Mapping of v1 env vars to modern API members](https://www.fabfile.org/upgrading.html#v1-env-var-imports "(in Fabric)").

Parameters

**env** – An explicit Fabric 1 `env` dict (technically, any `fabric.utils._AttributeDict` instance should work) to pull configuration from.

New in version 2.4.

gateway _\= None_[¶](#fabric.connection.Connection.gateway "Permalink to this definition")

The gateway [`Connection`](#fabric.connection.Connection "fabric.connection.Connection") or `ProxyCommand` string to be used, if any.

get(_\*args_, _\*\*kwargs_)[¶](#fabric.connection.Connection.get "Permalink to this definition")

Get a remote file to the local filesystem or file-like object.

Simply a wrapper for [`Transfer.get`](transfer.html#fabric.transfer.Transfer.get "fabric.transfer.Transfer.get"). Please see its documentation for all details.

New in version 2.0.

host _\= None_[¶](#fabric.connection.Connection.host "Permalink to this definition")

The hostname of the target server.

inline\_ssh\_env[¶](#fabric.connection.Connection.inline_ssh_env "Permalink to this definition")

Whether to construct remote command lines with env vars prefixed inline.

_property_ is\_connected[¶](#fabric.connection.Connection.is_connected "Permalink to this definition")

Whether or not this connection is actually open.

New in version 2.0.

local(_\*args_, _\*\*kwargs_)[¶](#fabric.connection.Connection.local "Permalink to this definition")

Execute a shell command on the local system.

This method is effectively a wrapper of [`invoke.run`](https://docs.pyinvoke.org/en/latest/api/__init__.html#invoke.run "(in Invoke)"); see its docs for details and call signature.

New in version 2.0.

open()[¶](#fabric.connection.Connection.open "Permalink to this definition")

Initiate an SSH connection to the host/port this object is bound to.

This may include activating the configured gateway connection, if one is set.

Also saves a handle to the now-set Transport object for easier access.

Various connect-time settings (and/or their corresponding [SSH config options](../concepts/configuration.html#ssh-config)) are utilized here in the call to [`SSHClient.connect`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient.connect "(in Paramiko)"). (For details, see [the configuration docs](../concepts/configuration.html).)

Returns

The result of the internal call to `SSHClient.connect`, if performing an initial connection; `None` otherwise.

New in version 2.0.

Changed in version 3.1: Now returns the inner Paramiko connect call’s return value instead of always returning the implicit `None`.

open\_gateway()[¶](#fabric.connection.Connection.open_gateway "Permalink to this definition")

Obtain a socket-like object from [`gateway`](#fabric.connection.Connection.gateway "fabric.connection.Connection.gateway").

Returns

A `direct-tcpip` [`paramiko.channel.Channel`](https://docs.paramiko.org/en/latest/api/channel.html#paramiko.channel.Channel "(in Paramiko)"), if [`gateway`](#fabric.connection.Connection.gateway "fabric.connection.Connection.gateway") was a [`Connection`](#fabric.connection.Connection "fabric.connection.Connection"); or a [`ProxyCommand`](https://docs.paramiko.org/en/latest/api/proxy.html#paramiko.proxy.ProxyCommand "(in Paramiko)"), if [`gateway`](#fabric.connection.Connection.gateway "fabric.connection.Connection.gateway") was a string.

New in version 2.0.

port _\= None_[¶](#fabric.connection.Connection.port "Permalink to this definition")

The network port to connect on.

put(_\*args_, _\*\*kwargs_)[¶](#fabric.connection.Connection.put "Permalink to this definition")

Put a local file (or file-like object) to the remote filesystem.

Simply a wrapper for [`Transfer.put`](transfer.html#fabric.transfer.Transfer.put "fabric.transfer.Transfer.put"). Please see its documentation for all details.

New in version 2.0.

run(_command_, _\*\*kwargs_)[¶](#fabric.connection.Connection.run "Permalink to this definition")

Execute a shell command on the remote end of this connection.

This method wraps an SSH-capable implementation of [`invoke.runners.Runner.run`](https://docs.pyinvoke.org/en/latest/api/runners.html#invoke.runners.Runner.run "(in Invoke)"); see its documentation for details.

Warning

There are a few spots where Fabric departs from Invoke’s default settings/behaviors; they are documented under [`Config.global_defaults`](config.html#fabric.config.Config.global_defaults "fabric.config.Config.global_defaults").

New in version 2.0.

sftp()[¶](#fabric.connection.Connection.sftp "Permalink to this definition")

Return a [`SFTPClient`](https://docs.paramiko.org/en/latest/api/sftp.html#paramiko.sftp_client.SFTPClient "(in Paramiko)") object.

If called more than one time, memoizes the first result; thus, any given [`Connection`](#fabric.connection.Connection "fabric.connection.Connection") instance will only ever have a single SFTP client, and state (such as that managed by [`chdir`](https://docs.paramiko.org/en/latest/api/sftp.html#paramiko.sftp_client.SFTPClient.chdir "(in Paramiko)")) will be preserved.

New in version 2.0.

shell(_\*\*kwargs_)[¶](#fabric.connection.Connection.shell "Permalink to this definition")

Run an interactive login shell on the remote end, as with `ssh`.

This method is intended strictly for use cases where you can’t know what remote shell to invoke, or are connecting to a non-POSIX-server environment such as a network appliance or other custom SSH server. Nearly every other use case, including interactively-focused ones, will be better served by using [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run") plus an explicit remote shell command (eg `bash`).

[`shell`](#fabric.connection.Connection.shell "fabric.connection.Connection.shell") has the following differences in behavior from [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run"):

*   It still returns a [`Result`](https://docs.pyinvoke.org/en/latest/api/runners.html#invoke.runners.Result "(in Invoke)") instance, but the object will have a less useful set of attributes than with [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run") or [`local`](#fabric.connection.Connection.local "fabric.connection.Connection.local"):
    
    > *   `command` will be `None`, as there is no such input argument.
    >     
    > *   `stdout` will contain a full record of the session, including all interactive input, as that is echoed back to the user. This can be useful for logging but is much less so for doing programmatic things after the method returns.
    >     
    > *   `stderr` will always be empty (same as [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run") when `pty==True`).
    >     
    > *   `pty` will always be True (because one was automatically used).
    >     
    > *   `exited` and similar attributes will only reflect the overall session, which may vary by shell or appliance but often has no useful relationship with the internally executed commands’ exit codes.
    >     
    
*   This method behaves as if `warn` is set to `True`: even if the remote shell exits uncleanly, no exception will be raised.
    
*   A pty is always allocated remotely, as with `pty=True` under [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run").
    
*   The `inline_env` setting is ignored, as there is no default shell command to add the parameters to (and no guarantee the remote end even is a shell!)
    

It supports **only** the following kwargs, which behave identically to their counterparts in [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run") unless otherwise stated:

*   `encoding`
    
*   `env`
    
*   `in_stream` (useful in niche cases, but make sure regular [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run") with this argument isn’t more suitable!)
    
*   `replace_env`
    
*   `watchers` (note that due to pty echoing your stdin back to stdout, a watcher will see your input as well as program stdout!)
    

Those keyword arguments also honor the `run.*` configuration tree, as in [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run")/[`sudo`](#fabric.connection.Connection.sudo "fabric.connection.Connection.sudo").

Returns

[`Result`](https://docs.pyinvoke.org/en/latest/api/runners.html#invoke.runners.Result "(in Invoke)")

Raises

[`ThreadException`](https://docs.pyinvoke.org/en/latest/api/exceptions.html#invoke.exceptions.ThreadException "(in Invoke)") (if the background I/O threads encountered exceptions other than [`WatcherError`](https://docs.pyinvoke.org/en/latest/api/exceptions.html#invoke.exceptions.WatcherError "(in Invoke)")).

New in version 2.7.

ssh\_config _\= None_[¶](#fabric.connection.Connection.ssh_config "Permalink to this definition")

The per-host SSH config data, if any. (See [Loading and using ssh\_config files](../concepts/configuration.html#ssh-config).)

sudo(_command_, _\*\*kwargs_)[¶](#fabric.connection.Connection.sudo "Permalink to this definition")

Execute a shell command, via `sudo`, on the remote end.

This method is identical to [`invoke.context.Context.sudo`](https://docs.pyinvoke.org/en/latest/api/context.html#invoke.context.Context.sudo "(in Invoke)") in every way, except in that – like [`run`](#fabric.connection.Connection.run "fabric.connection.Connection.run") – it honors per-host/per-connection configuration overrides in addition to the generic/global ones. Thus, for example, per-host sudo passwords may be configured.

New in version 2.0.

transport _\= None_[¶](#fabric.connection.Connection.transport "Permalink to this definition")

A convenience handle onto the return value of `self.client.get_transport()` (after connection time).

user _\= None_[¶](#fabric.connection.Connection.user "Permalink to this definition")

The username this connection will use to connect to the remote end.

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
*   [`connection`](#)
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

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/api/connection.rst.txt)

[**AI-powered ad network for devs.** Get your message in front of the right developers with EthicalAds.](https://server.ethicalads.io/proxy/click/8174/01a1299e-7692-7672-baa3-1f9bf08f9029/)

[Ads by EthicalAds](https://www.ethicalads.io/advertisers/topics/backend-web/?ref=ea-text)

Close Ad

![](https://server.ethicalads.io/proxy/view/8174/01a1299e-7692-7672-baa3-1f9bf08f9029/)