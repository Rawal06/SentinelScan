def save_report(ip, port, status):
    with open("report.txt", "w") as file:
        file.write("==============================\n")
        file.write("SentinelScan Report\n")
        file.write("==============================\n\n")
        file.write(f"Target IP : {ip}\n")
        file.write(f"Port      : {port}\n")
        file.write(f"Status    : {status}\n")
        file.write("\nScan Completed Successfully")