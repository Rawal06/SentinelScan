from banner import show_banner
from ip_validator import validate_ip
from port_scanner import scan_port
show_banner()

name = input("Enter your name: ")

print(f"\nWelcome {name}!\n")

print("Initializing Scanner...")
print("Loading Modules...")
print("Ready.")
print()

while True:

    ip = input("Enter IP Address: ")

    if validate_ip(ip):
        print("Valid IP Address")

        port = int(input("Enter Port Number: "))
        scan_port(ip, port)

    else:
        print("Invalid IP Address")

    choice = input("\nDo you want to scan another IP? (Y/N): ").upper()

    if choice != "Y":
        print("\nThank you for using SentinelScan!")
        break