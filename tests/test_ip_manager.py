from firewall.ip_manager import IPManager

def test_valid_ipv4():
    
    manager = IPManager()
    result = manager.validate_ip("192.168.1.1")
    
    assert result["success"] is True
    assert result["version"] == 4
    
def test_invalid_ipv4():
    
    manager = IPManager()
    result = manager.validate_ip("256.168.1.1")
    
    assert result["success"] is False
    
def test_valid_ipv6():
    
    manager = IPManager()
    result = manager.validate_ip("2001:0db8:85a3:0000:0000:8a2e:0370:7334")
    
    assert result["success"] is True
    assert result["version"] == 6
    
def test_valid_network():
    
    manager = IPManager()
    result = manager.validate_network("192.168.1.0/24")
    
    assert result["success"] is True
    assert result["total_addresses"] == 256
    
def test_invalid_network():
    
    manager = IPManager()
    result = manager.validate_network("192.168.1.0/33")
    
    assert result["success"] is False
    
def test_subnet_details():

    manager = IPManager()

    result = manager.get_subnet_details("192.168.1.0/24")

    assert result["success"] is True
    assert result["network_address"] == "192.168.1.0"
    assert result["broadcast_address"] == "192.168.1.255"
    assert result["usable_hosts"] == 254


def test_invalid_subnet():

    manager = IPManager()

    result = manager.get_subnet_details("192.168.1.0/33")

    assert result["success"] is False