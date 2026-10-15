group — Fabric documentation         

# `group`[¶](#module-fabric.group "Permalink to this headline")

_class_ fabric.group.Group(_\*hosts_, _\*\*kwargs_)[¶](#fabric.group.Group "Permalink to this definition")

A collection of [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") objects whose API operates on its contents.

Warning

**This is a partially abstract class**; you need to use one of its concrete subclasses (such as [`SerialGroup`](#fabric.group.SerialGroup "fabric.group.SerialGroup") or [`ThreadingGroup`](#fabric.group.ThreadingGroup "fabric.group.ThreadingGroup")) or you’ll get `NotImplementedError` on most of the methods.

Most methods in this class wrap those of [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") and will accept the same arguments; however their return values and exception-raising behavior differ:

*   Return values are dict-like objects ([`GroupResult`](#fabric.group.GroupResult "fabric.group.GroupResult")) mapping [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") objects to the return value for the respective connections: [`Group.run`](#fabric.group.Group.run "fabric.group.Group.run") returns a map of [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") to [`runners.Result`](runners.html#fabric.runners.Result "fabric.runners.Result"), [`Group.get`](#fabric.group.Group.get "fabric.group.Group.get") returns a map of [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") to [`transfer.Result`](transfer.html#fabric.transfer.Result "fabric.transfer.Result"), etc.
    
*   If any connections encountered exceptions, a [`GroupException`](exceptions.html#fabric.exceptions.GroupException "fabric.exceptions.GroupException") is raised, which is a thin wrapper around what would otherwise have been the [`GroupResult`](#fabric.group.GroupResult "fabric.group.GroupResult") returned; within that wrapped [`GroupResult`](#fabric.group.GroupResult "fabric.group.GroupResult"), the excepting connections map to the exception that was raised, in place of a `Result` (as no `Result` was obtained.) Any non-excepting connections will have a `Result` value, as normal.
    

For example, when no exceptions occur, a session might look like this:

\>>> group \= SerialGroup('host1', 'host2')
\>>> group.run("this is fine")
{
    <Connection host='host1'>: <Result cmd='this is fine' exited=0>,
    <Connection host='host2'>: <Result cmd='this is fine' exited=0>,
}

With exceptions (anywhere from 1 to “all of them”), it looks like so; note the different exception classes, e.g. [`UnexpectedExit`](https://docs.pyinvoke.org/en/latest/api/exceptions.html#invoke.exceptions.UnexpectedExit "(in Invoke)") for a completed session whose command exited poorly, versus [`socket.gaierror`](https://docs.python.org/3/library/socket.html#socket.gaierror "(in Python v3.14)") for a host that had DNS problems:

\>>> group \= SerialGroup('host1', 'host2', 'notahost')
\>>> group.run("will it blend?")
{
    <Connection host='host1'>: <Result cmd='will it blend?' exited=0>,
    <Connection host='host2'>: <UnexpectedExit: cmd='...' exited=1>,
    <Connection host='notahost'>: gaierror(...),
}

As with [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection"), [`Group`](#fabric.group.Group "fabric.group.Group") objects may be used as context managers, which will automatically [`close`](#fabric.group.Group.close "fabric.group.Group.close") the object on block exit.

New in version 2.0.

Changed in version 2.4: Added context manager behavior.

\_\_init\_\_(_\*hosts_, _\*\*kwargs_)[¶](#fabric.group.Group.__init__ "Permalink to this definition")

Create a group of connections from one or more shorthand host strings.

See [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") for details on the format of these strings - they will be used as the first positional argument of [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") constructors.

Any keyword arguments given will be forwarded directly to those [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") constructors as well. For example, to get a serially executing group object that connects to `admin@host1`, `admin@host2` and `admin@host3`, and forwards your SSH agent too:

group \= SerialGroup(
    "host1", "host2", "host3", user\="admin", forward\_agent\=True,
)

Changed in version 2.3: Added `**kwargs` (was previously only `*hosts`).

\_\_weakref\_\_[¶](#fabric.group.Group.__weakref__ "Permalink to this definition")

list of weak references to the object (if defined)

close()[¶](#fabric.group.Group.close "Permalink to this definition")

Executes [`Connection.close`](connection.html#fabric.connection.Connection.close "fabric.connection.Connection.close") on all member [`Connections`](connection.html#fabric.connection.Connection "fabric.connection.Connection").

New in version 2.4.

_classmethod_ from\_connections(_connections_)[¶](#fabric.group.Group.from_connections "Permalink to this definition")

Alternate constructor accepting [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") objects.

New in version 2.0.

get(_\*args_, _\*\*kwargs_)[¶](#fabric.group.Group.get "Permalink to this definition")

Executes [`Connection.get`](connection.html#fabric.connection.Connection.get "fabric.connection.Connection.get") on all member [`Connections`](connection.html#fabric.connection.Connection "fabric.connection.Connection").

Note

This method changes some behaviors over e.g. directly calling [`Connection.get`](connection.html#fabric.connection.Connection.get "fabric.connection.Connection.get") on a `for` loop of connections; the biggest is that the implied default value for the `local` parameter is `"{host}/"`, which triggers use of local path parameterization based on each connection’s target hostname.

Thus, unless you override `local` yourself, a copy of the downloaded file will be stored in (relative) directories named after each host in the group.

Warning

Using file-like objects as the `local` argument is not currently supported, as it would be equivalent to supplying that same object to a series of individual `get()` calls.

Returns

a [`GroupResult`](#fabric.group.GroupResult "fabric.group.GroupResult") whose values are [`transfer.Result`](transfer.html#fabric.transfer.Result "fabric.transfer.Result") instances.

New in version 2.6.

put(_\*args_, _\*\*kwargs_)[¶](#fabric.group.Group.put "Permalink to this definition")

Executes [`Connection.put`](connection.html#fabric.connection.Connection.put "fabric.connection.Connection.put") on all member [`Connections`](connection.html#fabric.connection.Connection "fabric.connection.Connection").

This is a straightforward application: aside from whatever the concrete group subclass does for concurrency or lack thereof, the effective result is like running a loop over the connections and calling their `put` method.

Returns

a [`GroupResult`](#fabric.group.GroupResult "fabric.group.GroupResult") whose values are [`transfer.Result`](transfer.html#fabric.transfer.Result "fabric.transfer.Result") instances.

New in version 2.6.

run(_\*args_, _\*\*kwargs_)[¶](#fabric.group.Group.run "Permalink to this definition")

Executes [`Connection.run`](connection.html#fabric.connection.Connection.run "fabric.connection.Connection.run") on all member [`Connections`](connection.html#fabric.connection.Connection "fabric.connection.Connection").

Returns

a [`GroupResult`](#fabric.group.GroupResult "fabric.group.GroupResult").

New in version 2.0.

sudo(_\*args_, _\*\*kwargs_)[¶](#fabric.group.Group.sudo "Permalink to this definition")

Executes [`Connection.sudo`](connection.html#fabric.connection.Connection.sudo "fabric.connection.Connection.sudo") on all member [`Connections`](connection.html#fabric.connection.Connection "fabric.connection.Connection").

Returns

a [`GroupResult`](#fabric.group.GroupResult "fabric.group.GroupResult").

New in version 2.6.

_class_ fabric.group.GroupResult(_\*args_, _\*\*kwargs_)[¶](#fabric.group.GroupResult "Permalink to this definition")

Collection of results and/or exceptions arising from [`Group`](#fabric.group.Group "fabric.group.Group") methods.

Acts like a dict, but adds a couple convenience methods, to wit:

*   Keys are the individual [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") objects from within the [`Group`](#fabric.group.Group "fabric.group.Group").
    
*   Values are either return values / results from the called method (e.g. [`runners.Result`](runners.html#fabric.runners.Result "fabric.runners.Result") objects), _or_ an exception object, if one prevented the method from returning.
    
*   Subclasses [`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)"), so has all dict methods.
    
*   Has [`succeeded`](#fabric.group.GroupResult.succeeded "fabric.group.GroupResult.succeeded") and [`failed`](#fabric.group.GroupResult.failed "fabric.group.GroupResult.failed") attributes containing sub-dicts limited to just those key/value pairs that succeeded or encountered exceptions, respectively.
    
    *   Of note, these attributes allow high level logic, e.g. `if mygroup.run('command').failed` and so forth.
        

New in version 2.0.

\_\_weakref\_\_[¶](#fabric.group.GroupResult.__weakref__ "Permalink to this definition")

list of weak references to the object (if defined)

_property_ failed[¶](#fabric.group.GroupResult.failed "Permalink to this definition")

A sub-dict containing only failed results.

New in version 2.0.

_property_ succeeded[¶](#fabric.group.GroupResult.succeeded "Permalink to this definition")

A sub-dict containing only successful results.

New in version 2.0.

_class_ fabric.group.SerialGroup(_\*hosts_, _\*\*kwargs_)[¶](#fabric.group.SerialGroup "Permalink to this definition")

Subclass of [`Group`](#fabric.group.Group "fabric.group.Group") which executes in simple, serial fashion.

New in version 2.0.

_class_ fabric.group.ThreadingGroup(_\*hosts_, _\*\*kwargs_)[¶](#fabric.group.ThreadingGroup "Permalink to this definition")

Subclass of [`Group`](#fabric.group.Group "fabric.group.Group") which uses threading to execute concurrently.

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
*   [`group`](#)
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

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/api/group.rst.txt)

[**Monetize your audience:** Fund an OSS project or website with EthicalAds, **a privacy-first ad network**](https://server.ethicalads.io/proxy/click/8175/01a1299e-79b1-7de2-8281-4de87529faea/)

[Ads by EthicalAds](https://www.ethicalads.io/advertisers/?ref=ea-text)

Close Ad

![](https://server.ethicalads.io/proxy/view/8175/01a1299e-79b1-7de2-8281-4de87529faea/)