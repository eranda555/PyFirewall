import subprocess
from unittest.mock import patch

from firewall.ufw_manager import UFWManager

def test_get_status():
    
    with patch('subprocess.run') as mock_run:
        
        mock_run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Status: active",
            stderr=""
        )
        
        firewall = UFWManager()
        result = firewall.get_status()
        
        assert result["success"] is True
        
        command = mock_run.call_args[0][0]
        
        assert command == [
            "sudo", "-n", "ufw",
            "status", "verbose"
        ]
        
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
    
def test_command_failure():
    
    with patch("subprocess.run") as mock_run:
        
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