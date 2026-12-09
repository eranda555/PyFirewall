import subprocess
from unittest.mock import patch

from firewall.ufw_manager import UFWManager


# ==========================================
# 1. FIREWALL STATUS TESTS
# ==========================================

def test_get_status():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Status: active",
            stderr=""
        )

        firewall = UFWManager()
        result = firewall.get_status()

        assert result["success"] is True
        assert result["output"] == "Status: active"

        command = mock_run.call_args[0][0]

        assert command == [
            "sudo", "-n", "ufw",
            "status", "verbose"
        ]


def test_command_failure():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=1,
            stdout="",
            stderr="Permission denied"
        )

        firewall = UFWManager()
        result = firewall.get_status()

        assert result["success"] is False
        assert "Permission denied" in result["output"]


# ==========================================
# 2. PORT VALIDATION TESTS
# ==========================================

def test_invalid_port():

    firewall = UFWManager()

    result = firewall.allow_port(70000, "tcp")

    assert result["success"] is False
    assert result["output"] == "Invalid port number"


def test_invalid_protocol():

    firewall = UFWManager()

    result = firewall.allow_port(8080, "http")

    assert result["success"] is False
    assert result["output"] == "Invalid protocol"


# ==========================================
# 3. IP-BASED FIREWALL RULE TESTS
# ==========================================

def test_allow_valid_ip():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Rule added",
            stderr=""
        )

        firewall = UFWManager()
        result = firewall.allow_ip("192.168.1.10")

        assert result["success"] is True

        command = mock_run.call_args[0][0]

        assert command == [
            "sudo", "-n", "ufw",
            "allow", "from", "192.168.1.10"
        ]


def test_deny_valid_ip():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Rule added",
            stderr=""
        )

        firewall = UFWManager()
        result = firewall.deny_ip("192.168.1.50")

        assert result["success"] is True

        command = mock_run.call_args[0][0]

        assert command == [
            "sudo", "-n", "ufw",
            "deny", "from", "192.168.1.50"
        ]


def test_invalid_ip():

    firewall = UFWManager()

    result = firewall.allow_ip("192.168.1.999")

    assert result["success"] is False
    assert result["output"] == "Invalid IP address"


# ==========================================
# 4. NETWORK-BASED FIREWALL RULE TESTS
# ==========================================

def test_allow_network():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Rule added",
            stderr=""
        )

        firewall = UFWManager()
        result = firewall.allow_network("192.168.1.0/24")

        assert result["success"] is True

        command = mock_run.call_args[0][0]

        assert command == [
            "sudo", "-n", "ufw",
            "allow", "from", "192.168.1.0/24"
        ]


def test_deny_network():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Rule added",
            stderr=""
        )

        firewall = UFWManager()
        result = firewall.deny_network("192.168.2.0/24")

        assert result["success"] is True

        command = mock_run.call_args[0][0]

        assert command == [
            "sudo", "-n", "ufw",
            "deny", "from", "192.168.2.0/24"
        ]


def test_invalid_network():

    firewall = UFWManager()

    result = firewall.allow_network("192.168.1.999/24")

    assert result["success"] is False
    assert result["output"] == "Invalid network address"


# ==========================================
# 5. DELETE IP RULE TESTS
# ==========================================

def test_delete_ip_rule():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Rule deleted",
            stderr=""
        )

        firewall = UFWManager()

        result = firewall.delete_ip_rule(
            "allow",
            "192.168.1.10"
        )

        assert result["success"] is True

        command = mock_run.call_args[0][0]

        assert command == [
            "sudo", "-n", "ufw",
            "delete", "allow", "from", "192.168.1.10"
        ]


def test_delete_ip_rule_invalid_action():

    firewall = UFWManager()

    result = firewall.delete_ip_rule(
        "block",
        "192.168.1.10"
    )

    assert result["success"] is False
    assert result["output"] == "Invalid action"


# ==========================================
# 6. DELETE NETWORK RULE TESTS
# ==========================================

def test_delete_network_rule():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Rule deleted",
            stderr=""
        )

        firewall = UFWManager()

        result = firewall.delete_network_rule(
            "deny",
            "192.168.1.0/24"
        )

        assert result["success"] is True

        command = mock_run.call_args[0][0]

        assert command == [
            "sudo", "-n", "ufw",
            "delete", "deny", "from", "192.168.1.0/24"
        ]


# ==========================================
# 7. FIREWALL RULE PARSING TEST
# ==========================================

def test_parse_rules():

    output = """
    Status: active

    To                         Action      From
    --                         ------      ----
    [ 1] 22/tcp                 ALLOW IN    Anywhere
    [ 2] 80/tcp                 ALLOW IN    Anywhere
    [ 3] 8080/tcp               DENY IN     192.168.1.50
    """

    result = UFWManager.parse_rules(output)

    assert len(result) == 3

    assert result[0]["number"] == 1
    assert result[0]["to"] == "22/tcp"
    assert result[0]["action"] == "ALLOW"
    assert result[0]["direction"] == "IN"
    assert result[0]["from"] == "Anywhere"

    assert result[2]["number"] == 3
    assert result[2]["to"] == "8080/tcp"
    assert result[2]["action"] == "DENY"
    assert result[2]["from"] == "192.168.1.50"
    
    
def test_delete_rule_by_number():

    with patch("firewall.ufw_manager.subprocess.run") as mock_run:

        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Rule deleted",
            stderr=""
        )

        firewall = UFWManager()
        result = firewall.delete_rule_by_number(2)

        assert result["success"] is True

        command = mock_run.call_args[0][0]

        assert command == [
            "sudo", "-n", "ufw",
            "--force", "delete", "2"
        ]


def test_delete_rule_by_number_invalid():

    firewall = UFWManager()

    result = firewall.delete_rule_by_number(0)

    assert result["success"] is False
    assert result["output"] == "Invalid rule number"


def test_delete_rule_by_number_invalid_string():

    firewall = UFWManager()

    result = firewall.delete_rule_by_number("abc")

    assert result["success"] is False
    assert result["output"] == "Invalid rule number"