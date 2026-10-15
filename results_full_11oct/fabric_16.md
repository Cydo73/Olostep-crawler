Getting started — Fabric documentation         

# Getting started[¶](#getting-started "Permalink to this headline")

Welcome! This tutorial highlights Fabric’s core features; for further details, see the links within, or the documentation index which has links to conceptual and API doc sections.

## A note about imports[¶](#a-note-about-imports "Permalink to this headline")

Fabric composes a couple of other libraries as well as providing its own layer on top; user code will most often import from the `fabric` package, but you’ll sometimes import directly from `invoke` or `paramiko` too:

*   [Invoke](https://www.pyinvoke.org) implements CLI parsing, task organization, and shell command execution (a generic framework plus specific implementation for local commands.)
    
    > *   Anything that isn’t specific to remote systems tends to live in Invoke, and it is often used standalone by programmers who don’t need any remote functionality.
    >     
    > *   Fabric users will frequently import Invoke objects, in cases where Fabric itself has no need to subclass or otherwise modify what Invoke provides.
    >     
    
*   [Paramiko](https://www.paramiko.org) implements low/mid level SSH functionality - SSH and SFTP sessions, key management, etc.
    
    > *   Fabric mostly uses this under the hood; users will only rarely import from Paramiko directly.
    >     
    
*   Fabric glues the other libraries together and provides its own high level objects too, e.g.:
    
    > *   Subclassing Invoke’s context and command-runner classes, wrapping them around Paramiko-level primitives;
    >     
    > *   Extending Invoke’s configuration system by using Paramiko’s `ssh_config` parsing machinery;
    >     
    > *   Implementing new high-level primitives of its own, such as port-forwarding context managers. (These may, in time, migrate downwards into Paramiko.)
    >     
    

## Run commands via Connections and `run`[¶](#run-commands-via-connections-and-run "Permalink to this headline")

The most basic use of Fabric is to execute a shell command on a remote system via SSH, then (optionally) interrogate the result. By default, the remote program’s output is printed directly to your terminal, _and_ captured. A basic example:

\>>> from fabric import Connection
\>>> c \= Connection('web1')
\>>> result \= c.run('uname -s')
Linux
\>>> result.stdout.strip() \== 'Linux'
True
\>>> result.exited
0
\>>> result.ok
True
\>>> result.command
'uname -s'
\>>> result.connection
<Connection host=web1>
\>>> result.connection.host
'web1'

Meet [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection"), which represents an SSH connection and provides the core of Fabric’s API, such as [`run`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection.run "fabric.connection.Connection.run"). [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") objects need at least a hostname to be created successfully, and may be further parameterized by username and/or port number. You can give these explicitly via args/kwargs:

Connection(host\='web1', user\='deploy', port\=2202)

Or by stuffing a `[user@]host[:port]` string into the `host` argument (though this is purely convenience; always use kwargs whenever ambiguity appears!):

Connection('deploy@web1:2202')

[`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") objects’ methods (like [`run`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection.run "fabric.connection.Connection.run")) usually return instances of [`invoke.runners.Result`](https://docs.pyinvoke.org/en/latest/api/runners.html#invoke.runners.Result "(in Invoke)") (or subclasses thereof) exposing the sorts of details seen above: what was requested, what happened while the remote action occurred, and what the final result was.

Note

Many lower-level SSH connection arguments (such as private keys and timeouts) can be given directly to the SSH backend by using the [connect\_kwargs argument](https://docs.fabfile.org/en/latest/api/connection.html#connect-kwargs-arg).

## Superuser privileges via auto-response[¶](#superuser-privileges-via-auto-response "Permalink to this headline")

Need to run things as the remote system’s superuser? You could invoke the `sudo` program via [`run`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection.run "fabric.connection.Connection.run"), and (if your remote system isn’t configured with passwordless sudo) respond to the password prompt by hand, as below. (Note how we need to request a remote pseudo-terminal; most `sudo` implementations get grumpy at password-prompt time otherwise.)

\>>> from fabric import Connection
\>>> c \= Connection('db1')
\>>> c.run('sudo useradd mydbuser', pty\=True)
\[sudo\] password:
<Result cmd='sudo useradd mydbuser' exited=0>
\>>> c.run('id -u mydbuser')
1001
<Result cmd='id -u mydbuser' exited=0>

Giving passwords by hand every time can get old; thankfully Invoke’s powerful command-execution functionality includes the ability to [auto-respond](https://docs.pyinvoke.org/en/latest/concepts/watchers.html#autoresponding "(in Invoke)") to program output with pre-defined input. We can use this for `sudo`:

\>>> from invoke import Responder
\>>> from fabric import Connection
\>>> c \= Connection('host')
\>>> sudopass \= Responder(
...     pattern\=r'\\\[sudo\\\] password:',
...     response\='mypassword\\n',
... )
\>>> c.run('sudo whoami', pty\=True, watchers\=\[sudopass\])
\[sudo\] password:
root
<Result cmd='sudo whoami' exited=0>

It’s difficult to show in a snippet, but when the above was executed, the user didn’t need to type anything; `mypassword` was sent to the remote program automatically. Much easier!

### The `sudo` helper[¶](#the-sudo-helper "Permalink to this headline")

Using watchers/responders works well here, but it’s a lot of boilerplate to set up every time - especially as real-world use cases need more work to detect failed/incorrect passwords.

To help with that, Invoke provides a [`Context.sudo`](https://docs.pyinvoke.org/en/latest/api/context.html#invoke.context.Context.sudo "(in Invoke)") method which handles most of the boilerplate for you (as [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") subclasses [`Context`](https://docs.pyinvoke.org/en/latest/api/context.html#invoke.context.Context "(in Invoke)"), it gets this method for free.) [`sudo`](https://docs.pyinvoke.org/en/latest/api/context.html#invoke.context.Context.sudo "(in Invoke)") doesn’t do anything users can’t do themselves - but as always, common problems are best solved with commonly shared solutions.

All the user needs to do is ensure the `sudo.password` [configuration value](https://docs.fabfile.org/en/latest/concepts/configuration.html) is filled in (via config file, environment variable, or [`--prompt-for-sudo-password`](https://docs.pyinvoke.org/en/latest/invoke.html#cmdoption-prompt-for-sudo-password "(in Invoke)")) and [`Connection.sudo`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection.sudo "fabric.connection.Connection.sudo") handles the rest. For the sake of clarity, here’s an example where a library/shell user performs their own [`getpass`](https://docs.python.org/3/library/getpass.html#module-getpass "(in Python v3.14)")\-based password prompt:

\>>> import getpass
\>>> from fabric import Connection, Config
\>>> sudo\_pass \= getpass.getpass("What's your sudo password?")
What's your sudo password?
\>>> config \= Config(overrides\={'sudo': {'password': sudo\_pass}})
\>>> c \= Connection('db1', config\=config)
\>>> c.sudo('whoami', hide\='stderr')
root
<Result cmd="...whoami" exited=0>
\>>> c.sudo('useradd mydbuser')
<Result cmd="...useradd mydbuser" exited=0>
\>>> c.run('id -u mydbuser')
1001
<Result cmd='id -u mydbuser' exited=0>

We filled in the sudo password up-front at runtime in this example; in real-world situations, you might also supply it via the configuration system (perhaps using environment variables, to avoid polluting config files), or ideally, use a secrets management system.

## Transfer files[¶](#transfer-files "Permalink to this headline")

Besides shell command execution, the other common use of SSH connections is file transfer; [`Connection.put`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection.put "fabric.connection.Connection.put") and [`Connection.get`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection.get "fabric.connection.Connection.get") exist to fill this need. For example, say you had an archive file you wanted to upload:

\>>> from fabric import Connection
\>>> result \= Connection('web1').put('myfiles.tgz', remote\='/opt/mydata/')
\>>> print("Uploaded {0.local} to {0.remote}".format(result))
Uploaded /local/myfiles.tgz to /opt/mydata/

These methods typically follow the behavior of `cp` and `scp`/`sftp` in terms of argument evaluation - for example, in the above snippet, we omitted the filename part of the remote path argument.

## Multiple actions[¶](#multiple-actions "Permalink to this headline")

One-liners are good examples but aren’t always realistic use cases - one typically needs multiple steps to do anything interesting. At the most basic level, you could do this by calling [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") methods multiple times:

from fabric import Connection
c \= Connection('web1')
c.put('myfiles.tgz', '/opt/mydata')
c.run('tar -C /opt/mydata -xzvf /opt/mydata/myfiles.tgz')

You could (but don’t have to) turn such blocks of code into functions, parameterized with a [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") object from the caller, to encourage reuse:

def upload\_and\_unpack(c):
    c.put('myfiles.tgz', '/opt/mydata')
    c.run('tar -C /opt/mydata -xzvf /opt/mydata/myfiles.tgz')

As you’ll see below, such functions can be handed to other API methods to enable more complex use cases as well.

## Multiple servers[¶](#multiple-servers "Permalink to this headline")

Most real use cases involve doing things on more than one server. The straightforward approach could be to iterate over a list or tuple of [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") arguments (or [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") objects themselves, perhaps via `map`):

\>>> from fabric import Connection
\>>> for host in ('web1', 'web2', 'mac1'):
...     result \= Connection(host).run('uname -s')
...     print("{}: {}".format(host, result.stdout.strip()))
...
...
web1: Linux
web2: Linux
mac1: Darwin

This approach works, but as use cases get more complex it can be useful to think of a collection of hosts as a single object. Enter [`Group`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.Group "fabric.group.Group"), a class wrapping one-or-more [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") objects and offering a similar API; specifically, you’ll want to use one of its concrete subclasses like [`SerialGroup`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.SerialGroup "fabric.group.SerialGroup") or [`ThreadingGroup`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.ThreadingGroup "fabric.group.ThreadingGroup").

The previous example, using [`Group`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.Group "fabric.group.Group") ([`SerialGroup`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.SerialGroup "fabric.group.SerialGroup") specifically), looks like this:

\>>> from fabric import SerialGroup as Group
\>>> results \= Group('web1', 'web2', 'mac1').run('uname -s')
\>>> print(results)
<GroupResult: {
    <Connection 'web1'>: <CommandResult 'uname -s'>,
    <Connection 'web2'>: <CommandResult 'uname -s'>,
    <Connection 'mac1'>: <CommandResult 'uname -s'>,
}>
\>>> for connection, result in results.items():
...     print("{0.host}: {1.stdout}".format(connection, result))
...
...
web1: Linux
web2: Linux
mac1: Darwin

Where [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") methods return single `Result` objects (e.g. [`fabric.runners.Result`](https://docs.fabfile.org/en/latest/api/runners.html#fabric.runners.Result "fabric.runners.Result")), [`Group`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.Group "fabric.group.Group") methods return [`GroupResult`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.GroupResult "fabric.group.GroupResult") - [`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)")\-like objects offering access to individual per-connection results as well as metadata about the entire run.

When any individual connections within the [`Group`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.Group "fabric.group.Group") encounter errors, the [`GroupResult`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.GroupResult "fabric.group.GroupResult") is lightly wrapped in a [`GroupException`](https://docs.fabfile.org/en/latest/api/exceptions.html#fabric.exceptions.GroupException "fabric.exceptions.GroupException"), which is raised. Thus the aggregate behavior resembles that of individual [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") methods, returning a value on success or raising an exception on failure.

## Bringing it all together[¶](#bringing-it-all-together "Permalink to this headline")

Finally, we arrive at the most realistic use case: you’ve got a bundle of commands and/or file transfers and you want to apply it to multiple servers. You _could_ use multiple [`Group`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.Group "fabric.group.Group") method calls to do this:

from fabric import SerialGroup as Group
pool \= Group('web1', 'web2', 'web3')
pool.put('myfiles.tgz', '/opt/mydata')
pool.run('tar -C /opt/mydata -xzvf /opt/mydata/myfiles.tgz')

That approach falls short as soon as logic becomes necessary - for example, if you only wanted to perform the copy-and-untar above when `/opt/mydata` is empty. Performing that sort of check requires execution on a per-server basis.

You could fill that need by using iterables of [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") objects (though this foregoes some benefits of using [`Groups`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.Group "fabric.group.Group")):

from fabric import Connection
for host in ('web1', 'web2', 'web3'):
    c \= Connection(host)
    if c.run('test -f /opt/mydata/myfile', warn\=True).failed:
        c.put('myfiles.tgz', '/opt/mydata')
        c.run('tar -C /opt/mydata -xzvf /opt/mydata/myfiles.tgz')

Alternatively, remember how we used a function in that earlier example? You can go that route instead:

from fabric import SerialGroup as Group

def upload\_and\_unpack(c):
    if c.run('test -f /opt/mydata/myfile', warn\=True).failed:
        c.put('myfiles.tgz', '/opt/mydata')
        c.run('tar -C /opt/mydata -xzvf /opt/mydata/myfiles.tgz')

for connection in Group('web1', 'web2', 'web3'):
    upload\_and\_unpack(connection)

The only convenience this final approach lacks is a useful analogue to [`Group.run`](https://docs.fabfile.org/en/latest/api/group.html#fabric.group.Group.run "fabric.group.Group.run") - if you want to track the results of all the `upload_and_unpack` call as an aggregate, you have to do that yourself. Look to future feature releases for more in this space!

## Addendum: the `fab` command-line tool[¶](#addendum-the-fab-command-line-tool "Permalink to this headline")

It’s often useful to run Fabric code from a shell, e.g. deploying applications or running sysadmin jobs on arbitrary servers. You could use regular [Invoke tasks](https://docs.pyinvoke.org/en/latest/getting-started.html#defining-and-running-task-functions "(in Invoke)") with Fabric library code in them, but another option is Fabric’s own “network-oriented” tool, `fab`.

`fab` wraps Invoke’s CLI mechanics with features like host selection, letting you quickly run tasks on various servers - without having to define `host` kwargs on all your tasks or similar.

Note

This mode was the primary API of Fabric 1.x; as of 2.0 it’s just a convenience. Whenever your use case falls outside these shortcuts, it should be easy to revert to the library API directly (with or without Invoke’s less opinionated CLI tasks wrapped around it).

For a final code example, let’s adapt the previous example into a `fab` task module called `fabfile.py`:

from fabric import task

@task
def upload\_and\_unpack(c):
    if c.run('test -f /opt/mydata/myfile', warn\=True).failed:
        c.put('myfiles.tgz', '/opt/mydata')
        c.run('tar -C /opt/mydata -xzvf /opt/mydata/myfiles.tgz')

Not hard - all we did was copy our temporary task function into a file and slap a decorator on it. [`task`](https://docs.fabfile.org/en/latest/api/tasks.html#fabric.tasks.task "fabric.tasks.task") tells the CLI machinery to expose the task on the command line:

$ fab --list
Available tasks:

  upload\_and\_unpack

Then, when `fab` actually invokes a task, it knows how to stitch together arguments controlling target servers, and run the task once per server. To run the task once on a single server:

$ fab -H web1 upload\_and\_unpack

When this occurs, `c` inside the task is set, effectively, to `Connection("web1")` - as in earlier examples. Similarly, you can give more than one host, which runs the task multiple times, each time with a different [`Connection`](https://docs.fabfile.org/en/latest/api/connection.html#fabric.connection.Connection "fabric.connection.Connection") instance handed in:

$ fab -H web1,web2,web3 upload\_and\_unpack

[![Logo](https://docs.fabfile.org/en/latest/_static/logo.png)](https://docs.fabfile.org/en/latest/index.html)

# [Fabric](https://docs.fabfile.org/en/latest/index.html)

[](https://docs.fabfile.org/en/latest/index.html)

Pythonic remote execution

### Navigation

*   [Getting started](#)
    *   [A note about imports](#a-note-about-imports)
    *   [Run commands via Connections and `run`](#run-commands-via-connections-and-run)
    *   [Superuser privileges via auto-response](#superuser-privileges-via-auto-response)
    *   [Transfer files](#transfer-files)
    *   [Multiple actions](#multiple-actions)
    *   [Multiple servers](#multiple-servers)
    *   [Bringing it all together](#bringing-it-all-together)
    *   [Addendum: the `fab` command-line tool](#addendum-the-fab-command-line-tool)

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

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](https://docs.fabfile.org/en/latest/_sources/getting-started.rst.txt)