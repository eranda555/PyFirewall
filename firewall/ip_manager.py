import ipaddress

class IPManager:
    def validate_ip(self, ip):
        try:
            address = ipaddress.ip_address(ip)
            
            return {
                "success": True,
                "version": address.version,
                "output": f"Valid IPv{address.version} address"
            }
        except ValueError:
            
            return {
                "success": False,
                "version": None,
                "output": "Invalid IP address"
            }
            
    def validate_network(self, network):
        try:
            subnet = ipaddress.ip_network(
                network,
                strict=False
            )
            
            return {
                "success": True,
                "network": str(subnet),
                "total_addresses": subnet.num_addresses,
                "output": "valid network"
            }
        except ValueError:
            
            return {
                "success": False,
                "network": None,
                "total_addresses": 0,
                "output": "Invalid network"
            }