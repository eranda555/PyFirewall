import subprocess
import ipaddress


class UFWManager:

    def __init__(self):
        self.command = ["sudo", "-n", "ufw"]

    # ==========================================
    # 1. EXECUTE UFW COMMANDS
    # ==========================================

    def _run(self, arguments):

        command = self.command + arguments

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=15
            )

            if result.returncode != 0:
                return {
                    "success": False,
                    "output": result.stderr.strip()
                }

            return {
                "success": True,
                "output": result.stdout.strip()
            }

        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "output": "Command timed out"
            }

        except FileNotFoundError:
            return {
                "success": False,
                "output": "UFW command not found"
            }

    # ==========================================
    # 2. FIREWALL STATUS AND RULES
    # ==========================================

    def get_status(self):

        return self._run(["status", "verbose"])

    def get_rules(self):

        return self._run(["status", "numbered"])

    def get_parsed_rules(self):

        result = self.get_rules()

        if not result["success"]:
            return result

        return {
            "success": True,
            "output": self.parse_rules(result["output"])
        }

    # ==========================================
    # 3. ENABLE / DISABLE FIREWALL
    # ==========================================

    def enable_firewall(self):

        return self._run(["--force", "enable"])

    def disable_firewall(self):

        return self._run(["--force", "disable"])

    # ==========================================
    # 4. PORT-BASED FIREWALL RULES
    # ==========================================

    def allow_port(self, port, protocol="tcp"):

        if not self._validate_port(port):
            return {
                "success": False,
                "output": "Invalid port number"
            }

        if protocol not in ("tcp", "udp"):
            return {
                "success": False,
                "output": "Invalid protocol"
            }

        return self._run([
            "allow",
            f"{int(port)}/{protocol}"
        ])

    def deny_port(self, port, protocol="tcp"):

        if not self._validate_port(port):
            return {
                "success": False,
                "output": "Invalid port number"
            }

        if protocol not in ("tcp", "udp"):
            return {
                "success": False,
                "output": "Invalid protocol"
            }

        return self._run([
            "deny",
            f"{int(port)}/{protocol}"
        ])

    def delete_rule(self, action, port, protocol="tcp"):

        if action not in ("allow", "deny"):
            return {
                "success": False,
                "output": "Invalid action"
            }

        if not self._validate_port(port):
            return {
                "success": False,
                "output": "Invalid port number"
            }

        if protocol not in ("tcp", "udp"):
            return {
                "success": False,
                "output": "Invalid protocol"
            }

        return self._run([
            "delete",
            action,
            f"{int(port)}/{protocol}"
        ])

    # ==========================================
    # 5. IP-BASED FIREWALL RULES
    # ==========================================

    def allow_ip(self, ip_address):

        if not self._validate_ip(ip_address):
            return {
                "success": False,
                "output": "Invalid IP address"
            }

        return self._run([
            "allow",
            "from",
            str(ipaddress.ip_address(ip_address))
        ])

    def deny_ip(self, ip_address):

        if not self._validate_ip(ip_address):
            return {
                "success": False,
                "output": "Invalid IP address"
            }

        return self._run([
            "deny",
            "from",
            str(ipaddress.ip_address(ip_address))
        ])

    # ==========================================
    # 6. SUBNET-BASED FIREWALL RULES
    # ==========================================

    def allow_network(self, network):

        if not self._validate_network(network):
            return {
                "success": False,
                "output": "Invalid network address"
            }

        normalized_network = str(
            ipaddress.ip_network(network, strict=False)
        )

        return self._run([
            "allow",
            "from",
            normalized_network
        ])

    def deny_network(self, network):

        if not self._validate_network(network):
            return {
                "success": False,
                "output": "Invalid network address"
            }

        normalized_network = str(
            ipaddress.ip_network(network, strict=False)
        )

        return self._run([
            "deny",
            "from",
            normalized_network
        ])

    # ==========================================
    # 7. DELETE IP RULES
    # ==========================================

    def delete_ip_rule(self, action, ip_address):

        if action not in ("allow", "deny"):
            return {
                "success": False,
                "output": "Invalid action"
            }

        if not self._validate_ip(ip_address):
            return {
                "success": False,
                "output": "Invalid IP address"
            }

        return self._run([
            "delete",
            action,
            "from",
            str(ipaddress.ip_address(ip_address))
        ])

    # ==========================================
    # 8. DELETE NETWORK RULES
    # ==========================================

    def delete_network_rule(self, action, network):

        if action not in ("allow", "deny"):
            return {
                "success": False,
                "output": "Invalid action"
            }

        if not self._validate_network(network):
            return {
                "success": False,
                "output": "Invalid network address"
            }

        normalized_network = str(
            ipaddress.ip_network(network, strict=False)
        )

        return self._run([
            "delete",
            action,
            "from",
            normalized_network
        ])

    # ==========================================
    # 9. DELETE RULE BY NUMBER
    # ==========================================

    def delete_rule_by_number(self, rule_number):

        try:
            rule_number = int(rule_number)

            if rule_number < 1:
                return {
                    "success": False,
                    "output": "Invalid rule number"
                }

        except (ValueError, TypeError):
            return {
                "success": False,
                "output": "Invalid rule number"
            }

        return self._run([
            "--force",
            "delete",
            str(rule_number)
        ])

    # ==========================================
    # 10. PARSE NUMBERED FIREWALL RULES
    # ==========================================

    @staticmethod
    def parse_rules(output):

        rules = []

        for line in output.splitlines():

            line = line.strip()

            if not line.startswith("["):
                continue

            try:
                number_part, separator, remaining = line.partition("]")

                if not separator:
                    continue

                number = int(number_part.strip(" ["))
                parts = remaining.split()

                action_index = next(
                    i for i, part in enumerate(parts)
                    if part.upper() in (
                        "ALLOW",
                        "DENY",
                        "REJECT",
                        "LIMIT"
                    )
                )

                direction = (
                    parts[action_index + 1].upper()
                    if action_index + 1 < len(parts)
                    else ""
                )

                rules.append({
                    "number": number,
                    "to": " ".join(parts[:action_index]),
                    "action": parts[action_index].upper(),
                    "direction": direction,
                    "from": " ".join(parts[action_index + 2:])
                })

            except (ValueError, IndexError, StopIteration):
                continue

        return rules

    # ==========================================
    # 11. VALIDATION METHODS
    # ==========================================

    @staticmethod
    def _validate_port(port):

        try:
            if isinstance(port, bool):
                return False

            port = int(port)

            return 1 <= port <= 65535

        except (ValueError, TypeError):
            return False

    @staticmethod
    def _validate_ip(ip_address):

        try:
            ipaddress.ip_address(ip_address)
            return True

        except (ValueError, TypeError):
            return False

    @staticmethod
    def _validate_network(network):

        try:
            ipaddress.ip_network(network, strict=False)
            return True

        except (ValueError, TypeError):
            return False