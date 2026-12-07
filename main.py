from firewall.ufw_manager import UFWManager


firewall = UFWManager()


def display_menu():

    print("\n========== PYFIREWALL ==========")
    print("1. Check Firewall Status")
    print("2. View Firewall Rules")
    print("3. Allow Port")
    print("4. Deny Port")
    print("5. Delete Rule")
    print("6. Enable Firewall")
    print("7. Disable Firewall")
    print("0. Exit")

    print("================================")


while True:

    display_menu()

    choice = input("Select an option: ")

    if choice == "1":

        result = firewall.get_status()

    elif choice == "2":

        result = firewall.get_rules()

    elif choice == "3":

        port = input("Enter port: ")
        protocol = input("Enter protocol (tcp/udp): ").lower()

        result = firewall.allow_port(port, protocol)

    elif choice == "4":

        port = input("Enter port: ")
        protocol = input("Enter protocol (tcp/udp): ").lower()

        result = firewall.deny_port(port, protocol)

    elif choice == "5":

        action = input("Rule action (allow/deny): ").lower()
        port = input("Enter port: ")
        protocol = input("Enter protocol (tcp/udp): ").lower()

        result = firewall.delete_rule(action, port, protocol)

    elif choice == "6":

        confirm = input("Enable firewall? (yes/no): ")

        if confirm.lower() == "yes":
            result = firewall.enable_firewall()
        else:
            continue

    elif choice == "7":

        confirm = input("Disable firewall? (yes/no): ")

        if confirm.lower() == "yes":
            result = firewall.disable_firewall()
        else:
            continue

    elif choice == "0":

        print("Exiting PyFirewall...")
        break

    else:

        print("Invalid selection!")
        continue

    if result["success"]:
        print("\nSUCCESS")
    else:
        print("\nERROR")

    print(result["output"])