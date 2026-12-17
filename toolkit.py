from modules.nmap_scanner import run_scanner
from modules.port_auditor import run_auditor
from modules.fernet_crypto import run_crypto

def scan_menu():
    while True:
        print("=== SCAN MENU ===")
        print("1. TCP/UDP Nmap Port Scanner")
        print("2. Back to Main Menu")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            run_scanner()
        elif choice == "2":
            break
        else:
            print("Invalid option. please try again.")


def audit_menu():
    while True:
        print("=== PORT AUDIT MENU ===")
        print("1. Audit an Nmap scan file")
        print("2. Back to Main Menu")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            run_auditor()
        elif choice == "2":
            break
        else:
            print("Invalid option. please try again.")

def crypto_menu():
    while True:
        print("=== CRYPTO MENU ===")
        print("1. Encrypt or Decrypt a file")
        print("2. Back to Main Menu")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            run_crypto()
        elif choice == "2":
            break
        else:
            print("Invalid option. please try again.")
def main():
    try:
        while True:
            print("=" * 20)
            print("JAN'S TOOL KIT")  
            print("Authorized lab use only")    
            print("=" * 20)
            print("1. Scan Menu")
            print("2. Audit Menu")
            print("3. Crypto Menu")
            print("4. Exit")
            choice = input("Choose an option: ").strip()
            if choice == "1":
                scan_menu()
            elif choice == "2":
                audit_menu()
            elif choice == "3":
                crypto_menu()
            elif choice == "4":
                print("Awh, leaving so soon?")
                break
            else:
                print("Invalid option. Choose 1-4.")
    except KeyboardInterrupt:
        print("The opposite of Howdy....")
if __name__ =="__main__":
    main()    
