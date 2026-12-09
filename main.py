from firewall import IPManager, UFWManager


firewall = UFWManager()


def show_result(result):
    """Display the result returned by a manager method."""

    if result["success"]:
        print("\n[SUCCESS]")
    else:
        print("\n[ERROR]")

    print(result["output"])


def show_menu():
    print("\n========== PyFirewall ==========")
    print("1.  View Firewall Status")
    print("2.  View Firewall Rules")
    print("3.  Enable Firewall")
    print("4.  Disable Firewall")
    print("5.  Allow Port")
    print("6.  Deny Port")
    print("7.  Delete Port Rule")
    print("8.  Allow IP Address")
    print("9.  Deny IP Address")
    print("10. Allow Network")
    print("11. Deny Network")
    print("12. Delete Rule by Number")
    print("13. Validate IP Address")
    print("14. Validate Network")
    print("15. View Subnet Details")
    print("0.  Exit")
    print("================================")


def confirm_action(message):
    answer = input(f"{message} (yes/no): ").strip().lower()
    return answer == "yes"


def view_status():
    result = firewall.get_status()
    show_result(result)


def view_rules():
    result = firewall.get_parsed_rules()

    if not result["success"]:
        show_result(result)
        return

    rules = result["output"]

    if not rules:
        print("\nNo firewall rules found.")
        return

    print("\n========== Firewall Rules ==========")

    for rule in rules:
        print(
            f"Rule {rule['number']} | "
            f"To: {rule['to']} | "
            f"Action: {rule['action']} | "
            f"From: {rule['from']}"
        )

    print("====================================")


def enable_firewall():
    if confirm_action("Are you sure you want to enable UFW?"):
        show_result(firewall.enable_firewall())
    else:
        print("Operation cancelled.")


def disable_firewall():
    if confirm_action("Are you sure you want to disable UFW?"):
        show_result(firewall.disable_firewall())
    else:
        print("Operation cancelled.")


def allow_port():
    port = input("Enter port number: ").strip()
    protocol = input("Enter protocol (tcp/udp): ").strip().lower()

    show_result(firewall.allow_port(port, protocol))


def deny_port():
    port = input("Enter port number: ").strip()
    protocol = input("Enter protocol (tcp/udp): ").strip().lower()

    show_result(firewall.deny_port(port, protocol))


def delete_port_rule():
    action = input("Enter rule action (allow/deny): ").strip().lower()
    port = input("Enter port number: ").strip()
    protocol = input("Enter protocol (tcp/udp): ").strip().lower()

    if confirm_action("Delete this port rule?"):
        show_result(firewall.delete_rule(action, port, protocol))
    else:
        print("Operation cancelled.")


def allow_ip():
    ip_address = input("Enter IP address: ").strip()
    show_result(firewall.allow_ip(ip_address))


def deny_ip():
    ip_address = input("Enter IP address: ").strip()
    show_result(firewall.deny_ip(ip_address))


def allow_network():
    network = input("Enter network (example: 192.168.1.0/24): ").strip()
    show_result(firewall.allow_network(network))


def deny_network():
    network = input("Enter network (example: 192.168.1.0/24): ").strip()
    show_result(firewall.deny_network(network))


def delete_rule_by_number():
    rule_number = input("Enter rule number: ").strip()

    if confirm_action("Are you sure you want to delete this rule?"):
        show_result(firewall.delete_rule_by_number(rule_number))
    else:
        print("Operation cancelled.")


def validate_ip():
    ip_address = input("Enter IP address: ").strip()
    result = IPManager.validate_ip(ip_address)

    show_result(result)

    if result["success"]:
        print(f"IP Version: IPv{result['version']}")


def validate_network():
    network = input("Enter network address: ").strip()
    result = IPManager.validate_network(network)

    show_result(result)

    if result["success"]:
        print(f"Network: {result['network']}")
        print(f"IP Version: IPv{result['version']}")
        print(f"Total Addresses: {result['total_addresses']}")


def subnet_details():
    network = input("Enter IPv4 network (example: 192.168.1.0/24): ").strip()
    result = IPManager.get_subnet_details(network)

    show_result(result)

    if result["success"]:
        print(f"Network Address: {result['network']}")
        print(f"Broadcast Address: {result['broadcast']}")
        print(f"Subnet Mask: {result['netmask']}")
        print(f"Prefix: /{result['prefix']}")
        print(f"Total Addresses: {result['total_addresses']}")
        print(f"Usable Hosts: {result['usable_hosts']}")
        print(f"First Host: {result['first_host']}")
        print(f"Last Host: {result['last_host']}")


def main():

    while True:

        show_menu()

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            view_status()

        elif choice == "2":
            view_rules()

        elif choice == "3":
            enable_firewall()

        elif choice == "4":
            disable_firewall()

        elif choice == "5":
            allow_port()

        elif choice == "6":
            deny_port()

        elif choice == "7":
            delete_port_rule()

        elif choice == "8":
            allow_ip()

        elif choice == "9":
            deny_ip()

        elif choice == "10":
            allow_network()

        elif choice == "11":
            deny_network()

        elif choice == "12":
            delete_rule_by_number()

        elif choice == "13":
            validate_ip()

        elif choice == "14":
            validate_network()

        elif choice == "15":
            subnet_details()

        elif choice == "0":
            print("\nExiting PyFirewall. Goodbye!")
            break

        else:
            print("\nInvalid option. Please try again.")


if __name__ == "__main__":
    main()