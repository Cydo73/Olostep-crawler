testing — Fabric documentation         

# `testing`[¶](#testing "Permalink to this headline")

The `fabric.testing` subpackage contains a handful of test helper modules:

*   [`fabric.testing.base`](#module-fabric.testing.base "fabric.testing.base") which only depends on things like `mock` and is appropriate in just about any test paradigm;
    
*   [`fabric.testing.fixtures`](#module-fabric.testing.fixtures "fabric.testing.fixtures"), containing `pytest` fixtures and thus only of interest for users of `pytest`.
    

All are documented below. Please note the module-level documentation which contains install instructions!

## `testing.base`[¶](#module-fabric.testing.base "Permalink to this headline")

This module contains helpers/fixtures to assist in testing Fabric-driven code.

It is not intended for production use, and pulls in some test-oriented dependencies as needed. You can install an ‘extra’ variant of Fabric to get these dependencies if you aren’t already using them for your own testing purposes: `pip install fabric[testing]`.

Note

If you’re using pytest for your test suite, you may be interested in grabbing `fabric[pytest]` instead, which encompasses the dependencies of both this module and the [`fabric.testing.fixtures`](#module-fabric.testing.fixtures "fabric.testing.fixtures") module, which contains pytest fixtures.

New in version 2.1.

_class_ fabric.testing.base.Command(_cmd\=None_, _out\=b''_, _err\=b''_, _in\_\=None_, _exit\=0_, _waits\=0_)[¶](#fabric.testing.base.Command "Permalink to this definition")

Data record specifying params of a command execution to mock/expect.

Parameters

*   **cmd** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – Command string to expect. If not given, no expectations about the command executed will be set up. Default: `None`.
    
*   **out** ([_bytes_](https://docs.python.org/3/library/stdtypes.html#bytes "(in Python v3.14)")) – Data yielded as remote stdout. Default: `b""`.
    
*   **err** ([_bytes_](https://docs.python.org/3/library/stdtypes.html#bytes "(in Python v3.14)")) – Data yielded as remote stderr. Default: `b""`.
    
*   **exit** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) – Remote exit code. Default: `0`.
    
*   **waits** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) – Number of calls to the channel’s `exit_status_ready` that should return `False` before it then returns `True`. Default: `0` (`exit_status_ready` will return `True` immediately).
    

New in version 2.1.

\_\_weakref\_\_[¶](#fabric.testing.base.Command.__weakref__ "Permalink to this definition")

list of weak references to the object (if defined)

expect\_execution(_channel_)[¶](#fabric.testing.base.Command.expect_execution "Permalink to this definition")

Assert that the `channel` was used to run this command.

New in version 2.7.

_class_ fabric.testing.base.MockChannel(_\*args_, _\*\*kw_)[¶](#fabric.testing.base.MockChannel "Permalink to this definition")

Mock subclass that tracks state for its `recv(_stderr)?` methods.

Turns out abusing function closures inside MockRemote to track this state only worked for 1 command per session!

New in version 2.1.

_class_ fabric.testing.base.MockRemote(_enable\_sftp\=False_)[¶](#fabric.testing.base.MockRemote "Permalink to this definition")

Class representing mocked remote SSH/SFTP state.

It supports stop/start style patching (useful for doctests) but then wraps that in a more convenient/common contextmanager pattern (useful in most other situations). The latter is also leveraged by the [`fabric.testing.fixtures`](#module-fabric.testing.fixtures "fabric.testing.fixtures") module, recommended if you’re using pytest.

Note that the [`expect`](#fabric.testing.base.MockRemote.expect "fabric.testing.base.MockRemote.expect") and [`expect_sessions`](#fabric.testing.base.MockRemote.expect_sessions "fabric.testing.base.MockRemote.expect_sessions") methods automatically call [`start`](#fabric.testing.base.MockRemote.start "fabric.testing.base.MockRemote.start"), so you won’t normally need to do so by hand.

By default, a single anonymous/internal [`Session`](#fabric.testing.base.Session "fabric.testing.base.Session") is created, for convenience (eg mocking out SSH functionality as a safety measure). Users requiring detailed remote session expectations can call methods like [`expect`](#fabric.testing.base.MockRemote.expect "fabric.testing.base.MockRemote.expect") or [`expect_sessions`](#fabric.testing.base.MockRemote.expect_sessions "fabric.testing.base.MockRemote.expect_sessions"), which wipe that anonymous Session & set up a new one instead.

New in version 2.1.

Changed in version 3.2: Added the `enable_sftp` init kwarg to enable mocking both SSH and SFTP at the same time.

Changed in version 3.2: Added contextmanager semantics to the class, so you don’t have to remember to call [`safety`](#fabric.testing.base.MockRemote.safety "fabric.testing.base.MockRemote.safety")/[`stop`](#fabric.testing.base.MockRemote.stop "fabric.testing.base.MockRemote.stop").

\_\_weakref\_\_[¶](#fabric.testing.base.MockRemote.__weakref__ "Permalink to this definition")

list of weak references to the object (if defined)

expect(_\*args_, _\*\*kwargs_)[¶](#fabric.testing.base.MockRemote.expect "Permalink to this definition")

Convenience method for creating & ‘expect’ing a single [`Session`](#fabric.testing.base.Session "fabric.testing.base.Session").

Returns the single [`MockChannel`](#fabric.testing.base.MockChannel "fabric.testing.base.MockChannel") yielded by that Session.

New in version 2.1.

expect\_sessions(_\*sessions_)[¶](#fabric.testing.base.MockRemote.expect_sessions "Permalink to this definition")

Sets the mocked remote environment to expect the given `sessions`.

Returns a list of [`MockChannel`](#fabric.testing.base.MockChannel "fabric.testing.base.MockChannel") objects, one per input [`Session`](#fabric.testing.base.Session "fabric.testing.base.Session").

New in version 2.1.

safety()[¶](#fabric.testing.base.MockRemote.safety "Permalink to this definition")

Run post-execution safety checks (eg ensuring expected calls happened).

New in version 3.2.

sanity()[¶](#fabric.testing.base.MockRemote.sanity "Permalink to this definition")

Run post-execution sanity checks (usually ‘was X called’ tests.)

New in version 2.1.

Deprecated since version 3.2: This method has been renamed to [`safety`](#fabric.testing.base.MockRemote.safety "fabric.testing.base.MockRemote.safety") & will be removed in 4.0

start()[¶](#fabric.testing.base.MockRemote.start "Permalink to this definition")

Start patching SSHClient with the stored sessions, returning channels.

New in version 2.1.

stop()[¶](#fabric.testing.base.MockRemote.stop "Permalink to this definition")

Stop patching SSHClient.

New in version 2.1.

_class_ fabric.testing.base.MockSFTP(_\*args_, _\*\*kwargs_)[¶](#fabric.testing.base.MockSFTP "Permalink to this definition")

Class managing mocked SFTP remote state.

Used in start/stop fashion in eg doctests; wrapped in the SFTP fixtures in conftest.py for main use.

New in version 2.1.

Deprecated since version 3.2: This class has been merged with [`MockRemote`](#fabric.testing.base.MockRemote "fabric.testing.base.MockRemote") which can now handle SFTP mocking too. Please switch to it!

\_\_weakref\_\_[¶](#fabric.testing.base.MockSFTP.__weakref__ "Permalink to this definition")

list of weak references to the object (if defined)

_class_ fabric.testing.base.Session(_host\=None_, _user\=None_, _port\=None_, _commands\=None_, _cmd\=None_, _out\=None_, _in\_\=None_, _err\=None_, _exit\=None_, _waits\=None_, _enable\_sftp\=False_, _transfers\=None_)[¶](#fabric.testing.base.Session "Permalink to this definition")

A mock remote session of a single connection and 1 or more command execs.

Allows quick configuration of expected remote state, and also helps generate the necessary test mocks used by [`MockRemote`](#fabric.testing.base.MockRemote "fabric.testing.base.MockRemote") itself. Only useful when handed into [`MockRemote`](#fabric.testing.base.MockRemote "fabric.testing.base.MockRemote").

The parameters `cmd`, `out`, `err`, `exit` and `waits` are all shorthand for the same constructor arguments for a single anonymous [`Command`](#fabric.testing.base.Command "fabric.testing.base.Command"); see [`Command`](#fabric.testing.base.Command "fabric.testing.base.Command") for details.

To give fully explicit [`Command`](#fabric.testing.base.Command "fabric.testing.base.Command") objects, use the `commands` parameter.

Parameters

*   **user** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) –
    
*   **host** ([_str_](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) –
    
*   **port** ([_int_](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")) – Sets up expectations that a connection will be generated to the given user, host and/or port. If `None` (default), no expectations are generated / any value is accepted.
    
*   **commands** –
    
    Iterable of [`Command`](#fabric.testing.base.Command "fabric.testing.base.Command") objects, used when mocking nontrivial sessions involving >1 command execution per host. Default: `None`.
    
    Note
    
    Giving `cmd`, `out` etc alongside explicit `commands` is not allowed and will result in an error.
    
*   **enable\_sftp** ([_bool_](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)")) – Whether to enable basic SFTP mocking support.
    
*   **transfers** – None if no transfers to expect; otherwise, should be a list of dicts of the form `{"method": "get|put", **kwargs}` where `**kwargs` are the kwargs expected in the relevant [`SFTPClient`](https://docs.paramiko.org/en/latest/api/sftp.html#paramiko.sftp_client.SFTPClient "(in Paramiko)") method. (eg: `{"method": "put", "localpath": "/some/path"}`)
    

New in version 2.1.

Changed in version 3.2: Added the `enable_sftp` and `transfers` parameters.

\_\_weakref\_\_[¶](#fabric.testing.base.Session.__weakref__ "Permalink to this definition")

list of weak references to the object (if defined)

generate\_mocks()[¶](#fabric.testing.base.Session.generate_mocks "Permalink to this definition")

Mocks [`SSHClient`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient "(in Paramiko)") and [`Channel`](https://docs.paramiko.org/en/latest/api/channel.html#paramiko.channel.Channel "(in Paramiko)").

Specifically, the client will expect itself to be connected to `self.host` (if given), the channels will be associated with the client’s [`Transport`](https://docs.paramiko.org/en/latest/api/transport.html#paramiko.transport.Transport "(in Paramiko)"), and the channels will expect/provide command-execution behavior as specified on the [`Command`](#fabric.testing.base.Command "fabric.testing.base.Command") objects supplied to this [`Session`](#fabric.testing.base.Session "fabric.testing.base.Session").

The client is then attached as `self.client` and the channels as `self.channels`.

Returns

`None` - this is mostly a “deferred setup” method and callers will just reference the above attributes (and call more methods) as needed.

New in version 2.1.

stop()[¶](#fabric.testing.base.Session.stop "Permalink to this definition")

Stop any internal per-session mocks.

New in version 3.2.

_class_ fabric.testing.base.ShellCommand(_cmd\=None_, _out\=b''_, _err\=b''_, _in\_\=None_, _exit\=0_, _waits\=0_)[¶](#fabric.testing.base.ShellCommand "Permalink to this definition")

A pseudo-command that expects an interactive shell to be executed.

New in version 2.7.

## `testing.fixtures`[¶](#module-fabric.testing.fixtures "Permalink to this headline")

[pytest](https://pytest.org) fixtures for easy use of Fabric test helpers.

To get Fabric plus this module’s dependencies (as well as those of the main [`fabric.testing.base`](#module-fabric.testing.base "fabric.testing.base") module which these fixtures wrap), `pip install fabric[pytest]`.

The simplest way to get these fixtures loaded into your test suite so Pytest notices them is to import them into a `conftest.py` ([docs](http://pytest.readthedocs.io/en/latest/fixture.html#conftest-py-sharing-fixture-functions)). For example, if you intend to use the [`remote`](#fabric.testing.fixtures.remote "fabric.testing.fixtures.remote") and [`client`](#fabric.testing.fixtures.client "fabric.testing.fixtures.client") fixtures:

from fabric.testing.fixtures import client, remote

New in version 2.1.

fabric.testing.fixtures.client()[¶](#fabric.testing.fixtures.client "Permalink to this definition")

Mocks [`SSHClient`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient "(in Paramiko)") for testing calls to `connect()`.

Yields a mocked `SSHClient` instance.

This fixture updates [`get_transport`](https://docs.paramiko.org/en/latest/api/client.html#paramiko.client.SSHClient.get_transport "(in Paramiko)") to return a mock that appears active on first check, then inactive after, matching most tests’ needs by default:

*   [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") instantiates, with a None `.transport`.
    
*   Calls to `.open()` test `.is_connected`, which returns `False` when `.transport` is falsey, and so the first open will call `SSHClient.connect` regardless.
    
*   `.open()` then sets `.transport` to `SSHClient.get_transport()`, so `Connection.transport` is effectively `client.get_transport.return_value`.
    
*   Subsequent activity will want to think the mocked SSHClient is “connected”, meaning we want the mocked transport’s `.active` to be `True`.
    
*   This includes [`Connection.close`](connection.html#fabric.connection.Connection.close "fabric.connection.Connection.close"), which short-circuits if `.is_connected`; having a statically `True` active flag means a full open -> close cycle will run without error. (Only tests that double-close or double-open should have issues here.)
    

End result is that:

*   `.is_connected` behaves False after instantiation and before `.open`, then True after `.open`
    
*   `.close` will work normally on 1st call
    
*   `.close` will behave “incorrectly” on subsequent calls (since it’ll think connection is still live.) Tests that check the idempotency of `.close` will need to tweak their mock mid-test.
    

For ‘full’ fake remote session interaction (i.e. stdout/err reading/writing, channel opens, etc) see [`remote`](#fabric.testing.fixtures.remote "fabric.testing.fixtures.remote").

New in version 2.1.

fabric.testing.fixtures.connection()[¶](#fabric.testing.fixtures.connection "Permalink to this definition")

Yields a [`Connection`](connection.html#fabric.connection.Connection "fabric.connection.Connection") object with mocked methods.

Specifically:

*   the hostname is set to `"host"` and the username to `"user"`;
    
*   the primary API members ([`Connection.run`](connection.html#fabric.connection.Connection.run "fabric.connection.Connection.run"), [`Connection.local`](connection.html#fabric.connection.Connection.local "fabric.connection.Connection.local"), etc) are replaced with `mock.Mock` instances;
    
*   the `run.in_stream` config option is set to `False` to avoid attempts to read from stdin (which typically plays poorly with pytest and other capturing test runners);
    

New in version 2.1.

fabric.testing.fixtures.cxn()[¶](#fabric.testing.fixtures.cxn "Permalink to this definition")

A convenience rebinding of [`connection`](#fabric.testing.fixtures.connection "fabric.testing.fixtures.connection").

New in version 2.1.

fabric.testing.fixtures.remote()[¶](#fabric.testing.fixtures.remote "Permalink to this definition")

Fixture allowing setup of a mocked remote session & access to sub-mocks.

Yields a [`MockRemote`](#fabric.testing.base.MockRemote "fabric.testing.base.MockRemote") object (which may need to be updated via [`MockRemote.expect`](#fabric.testing.base.MockRemote.expect "fabric.testing.base.MockRemote.expect"), [`MockRemote.expect_sessions`](#fabric.testing.base.MockRemote.expect_sessions "fabric.testing.base.MockRemote.expect_sessions"), etc; otherwise a default session will be used) & calls [`MockRemote.safety`](#fabric.testing.base.MockRemote.safety "fabric.testing.base.MockRemote.safety") and [`MockRemote.stop`](#fabric.testing.base.MockRemote.stop "fabric.testing.base.MockRemote.stop") on teardown.

New in version 2.1.

fabric.testing.fixtures.remote\_with\_sftp()[¶](#fabric.testing.fixtures.remote_with_sftp "Permalink to this definition")

Like [`remote`](#fabric.testing.fixtures.remote "fabric.testing.fixtures.remote"), but with `enable_sftp=True`.

To access the internal mocked SFTP client (eg for asserting SFTP functionality was called), note that the returned `MockRemote` object has a `.sftp` attribute when created in this mode.

fabric.testing.fixtures.sftp()[¶](#fabric.testing.fixtures.sftp "Permalink to this definition")

Fixture allowing setup of a mocked remote SFTP session.

Yields a 3-tuple of: Transfer() object, SFTPClient object, and mocked OS module.

For many/most tests which only want the Transfer and/or SFTPClient objects, see [`sftp_objs`](#fabric.testing.fixtures.sftp_objs "fabric.testing.fixtures.sftp_objs") and [`transfer`](#fabric.testing.fixtures.transfer "fabric.testing.fixtures.transfer") which wrap this fixture.

New in version 2.1.

fabric.testing.fixtures.sftp\_objs(_sftp_)[¶](#fabric.testing.fixtures.sftp_objs "Permalink to this definition")

Wrapper for [`sftp`](#fabric.testing.fixtures.sftp "fabric.testing.fixtures.sftp") which only yields the Transfer and SFTPClient.

New in version 2.1.

fabric.testing.fixtures.transfer(_sftp_)[¶](#fabric.testing.fixtures.transfer "Permalink to this definition")

Wrapper for [`sftp`](#fabric.testing.fixtures.sftp "fabric.testing.fixtures.sftp") which only yields the Transfer object.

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
*   [`tasks`](tasks.html)
*   [`testing`](#)
*   [`transfer`](transfer.html)
*   [`tunnels`](tunnels.html)
*   [`util`](util.html)

* * *

*   [Main website](https://www.fabfile.org)

### Quick search

 

### Donate/support

Professionally-supported Fabric is available with the [Tidelift Subscription](https://tidelift.com/subscription/pkg/pypi-fabric?utm_source=pypi-fabric&utm_medium=referral&utm_campaign=docs).

©2026 Jeff Forcier. | Powered by [Sphinx 4.3.2](http://sphinx-doc.org/) & [Alabaster 0.7.13](https://github.com/bitprophet/alabaster) | [Page source](../_sources/api/testing.rst.txt)

[**Reach the right audience** on a privacy-first ad network only for software devs: **EthicalAds**](https://server.ethicalads.io/proxy/click/8176/01a13ea8-5cf3-7023-b9db-67459abff834/)

[Ads by EthicalAds](https://www.ethicalads.io/advertisers/?ref=ea-text)

Close Ad

![](https://server.ethicalads.io/proxy/view/8176/01a13ea8-5cf3-7023-b9db-67459abff834/)