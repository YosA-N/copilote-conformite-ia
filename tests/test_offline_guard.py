"""The guard of tests/conftest.py itself: no test reaches the network, not even this computer."""

import socket

import pytest


@pytest.mark.parametrize("address", [("example.org", 443), ("127.0.0.1", 11434), ("::1", 11434)])
def test_every_connection_is_refused(address):
    with socket.socket(socket.AF_INET6 if ":" in address[0] else socket.AF_INET) as client:
        with pytest.raises(AssertionError, match="tests must stay offline"):
            client.connect(address)
        with pytest.raises(AssertionError, match="tests must stay offline"):
            client.connect_ex(address)


def test_the_internal_pair_of_sockets_of_python_still_works():
    first, second = socket.socketpair()
    with first, second:
        first.sendall(b"ok")
        assert second.recv(2) == b"ok"
