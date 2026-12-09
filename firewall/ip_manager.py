import ipaddress


class IPManager:

    @staticmethod
    def validate_ip(ip_address):
        """Validate an IPv4 or IPv6 address."""

        try:
            ip = ipaddress.ip_address(ip_address)

            return {
                "success": True,
                "version": ip.version,
                "output": f"Valid IPv{ip.version} address"
            }

        except (ValueError, TypeError):
            return {
                "success": False,
                "version": None,
                "output": "Invalid IP address"
            }

    @staticmethod
    def validate_network(network):
        """Validate an IPv4 or IPv6 network."""

        try:
            net = ipaddress.ip_network(network, strict=False)

            return {
                "success": True,
                "network": str(net),
                "version": net.version,
                "total_addresses": net.num_addresses,
                "output": "Valid network address"
            }

        except (ValueError, TypeError):
            return {
                "success": False,
                "network": None,
                "version": None,
                "total_addresses": 0,
                "output": "Invalid network address"
            }

    @staticmethod
    def get_subnet_details(network):
        """Calculate subnet details for an IPv4 network."""

        try:
            net = ipaddress.ip_network(network, strict=False)

            if net.version != 4:
                return {
                    "success": False,
                    "output": "IPv4 networks only"
                }

            network_address = str(net.network_address)
            broadcast_address = str(net.broadcast_address)
            subnet_mask = str(net.netmask)

            total_addresses = net.num_addresses
            prefix_length = net.prefixlen

            # Handle /32 networks.
            if prefix_length == 32:
                usable_hosts = 1
                first_host = network_address
                last_host = network_address

            # Handle /31 point-to-point networks.
            elif prefix_length == 31:
                usable_hosts = 2
                first_host = network_address
                last_host = broadcast_address

            # Handle normal IPv4 networks.
            else:
                usable_hosts = total_addresses - 2

                first_host = str(
                    net.network_address + 1
                )

                last_host = str(
                    net.broadcast_address - 1
                )

            return {
                "success": True,

                # Network information
                "network": network_address,
                "network_address": network_address,

                # Broadcast information
                "broadcast": broadcast_address,
                "broadcast_address": broadcast_address,

                # Subnet information
                "netmask": subnet_mask,
                "subnet_mask": subnet_mask,
                "prefix": prefix_length,
                "prefix_length": prefix_length,

                # Address calculations
                "total_addresses": total_addresses,
                "usable_hosts": usable_hosts,

                # Host range
                "first_host": first_host,
                "last_host": last_host,

                "output": "Subnet details calculated successfully"
            }

        except (ValueError, TypeError):
            return {
                "success": False,
                "output": "Invalid network address"
            }