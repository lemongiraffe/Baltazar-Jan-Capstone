#This file is for scanning ports on a given IP address
import subprocess
import ipaddress
#This checks if the IP address the user has provided is valid or invalid.
def is_valid_target(target):
    if not target:
        return False
    try: 
        ipaddress.ip_address(target)
        return True 
    except ValueError:
        return False
#This checks if the ports entered by the user are valid
def is_valid_ports(ports):
    if not ports:
        return False
    for part in ports.split(","): #"21,80,443" 
        part = part.strip()
        try:
            if "-" in part:
                pieces = part.split("-")
                if len(pieces) !=2: 
                    return False
                start = int(pieces[0]) 
                end = int(pieces[1]) 
                if start <1 or end > 65535 or start > end:
                    return False
            else:
                num = int(part)
                if num < 1 or num > 65535:
                    return False
        except ValueError:
            return False
    return True

def run_scanner():
    target = input("Enter the target IP address: ").strip()
    if not is_valid_target(target):
        print("Invalid target IP address.")
        return
    choice = input("Enter 1 for TCP or 2 for UDP: ").strip()
    #The -sT flag is for a TCP scan and -sU is for a UDP scan.
    if choice == "1":
        scan_flag = "-sT"
    elif choice == "2":
        scan_flag = "-sU"

    else:
        print("Invalid Option")
        return
    
    ports = input("Enter Ports: ").strip()
    ports = ports.replace(" ", "")
    if not is_valid_ports(ports):
        print("Invalid port(s).")
        return
    filename = input("Enter filename to save output (e.g, scan.txt): ").strip()

    command = ["nmap", scan_flag, "-p", ports, target]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=67)
    except subprocess.TimeoutExpired:
        print("Scan Timed Out.") 
        return
    except FileNotFoundError:
        print("Nmap is not installed or not found.")
        return
    print(result.stdout)

    if result.stderr:
        print("Error:", result.stderr)

    if filename and result.returncode == 0 and result.stdout:
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(result.stdout)
            print(f"Scan saved to {filename}")
        except OSError as err:
            print("Could not save file:", err)
if __name__ == "__main__":
    run_scanner()       