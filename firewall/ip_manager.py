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
            
    def get_subnet_details(self, network):

        try:
            subnet = ipaddress.ip_network(network, strict=False)

            if subnet.version != 4:
                return {
                    "success": False,
                    "output": "IPv4 networks only"
                }

            total = subnet.num_addresses

            if subnet.prefixlen <= 30:
                usable_hosts = total - 2
                first_usable = str(subnet.network_address + 1)
                last_usable = str(subnet.broadcast_address - 1)

            elif subnet.prefixlen == 31:
                usable_hosts = 2
                first_usable = str(subnet.network_address)
                last_usable = str(subnet.broadcast_address)

            else:
                usable_hosts = 1
                first_usable = str(subnet.network_address)
                last_usable = str(subnet.network_address)

            return {
                "success": True,
                "network_address": str(subnet.network_address),
                "broadcast_address": str(subnet.broadcast_address),
                "subnet_mask": str(subnet.netmask),
                "prefix_length": subnet.prefixlen,
                "total_addresses": total,
                "usable_hosts": usable_hosts,
                "first_usable": first_usable,
                "last_usable": last_usable
            }

        except ValueError:
            return {
                "success": False,
                "output": "Invalid network"
            }