from unittest.mock import MagicMock, patch

from scanner import COMMON_PORTS
from scanner import host_is_alive, scan_ports

def test_common_ports_has_expected_services():
    assert COMMON_PORTS[22] == "SSH"
    assert COMMON_PORTS[80] == "HTTP"

def test_common_ports_all_ints():
    assert all(isinstance(p, int) for p in COMMON_PORTS)

def test_host_is_alive_when_connection_is_refused():
    with patch("scanner.socket.create_connection") as create_connection:
        create_connection.side_effect = ConnectionRefusedError

        assert host_is_alive("192.168.1.10")

    create_connection.assert_called_once_with(("192.168.1.10", 80), timeout=0.5)

def test_host_is_not_alive_when_all_connections_fail():
    with patch("scanner.socket.create_connection", side_effect=OSError):
        assert not host_is_alive("192.168.1.10")

def test_scan_ports_returns_only_ports_that_connect():
    with patch("scanner.socket.create_connection") as create_connection:
        create_connection.side_effect = [MagicMock(), ConnectionRefusedError]

        assert scan_ports("192.168.1.10", ports=[22, 80]) == [22]