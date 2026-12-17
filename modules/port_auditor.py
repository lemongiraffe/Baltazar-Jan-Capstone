from datetime import datetime 
HIGH_RISK_PORTS = {20, 21, 22, 23, 25, 443, 8080, 8443, 3306, 3389}
def run_auditor():
    scan_file = input("Enter the name of an Nmap scan file you would like to audit: ").strip()
    try:
        with open(scan_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("File not Found")
        return
    
    open_ports = []
    for line in lines:
        parts = line.split()
        if len(parts) >= 3 and "/" in parts[0]:
            port_pieces = parts[0].split("/")
            if len(port_pieces) !=2:
                continue
            try:
                port = int(port_pieces[0])
                proto = port_pieces[1]
            except ValueError:
                continue
            state = parts[1]
            service = parts[2]
            if "open" in state:
                open_ports.append((port, proto, service))
    
    if not open_ports:
        print("No open ports found in this scan.")
    else:
        for port, proto, service, in open_ports: 
            print(f"Found open port: {port}/{proto} ({service})")            

    
    allowed_input = input("Enter allowed ports (e.g. 80) or press Enter for none: ").strip()
    
    allowed_ports = set()
    
    if allowed_input:
        for p in allowed_input.split(","):
            try:
                num = int(p.strip())
                if not (1 <= num <= 65535):
                    print("Ports must be between 1 and 65535")
                    return
                allowed_ports.add(num)
            except ValueError:
                print("Invalid allowed port list.")
                return 

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_lines = [f"=== Audit Report ({timestamp}) | File: {scan_file} ==="]

    if not open_ports:
        report_lines.append(f"[OK] No open ports found.")
    else:
        for port, proto, service in open_ports:
            if port in allowed_ports:
                report_lines.append(f"[OK] {port}/{proto} ({service}) matches baseline")
            else:
                msg = f"[ALERT] Unexpected open port: {port}/{proto} ({service})"
                if port in HIGH_RISK_PORTS:
                    msg += " - HIGH RISK"
                report_lines.append(msg)

    for line in report_lines:
        print(line)

    log_file = input("Enter audit log filename (e.g., audit.log): ").strip()
    if log_file:
        try:
            with open(log_file, "a", encoding="utf-8") as f:
                for line in report_lines:
                    f.write(line + "\n")
                f.write("\n")
            print(f"Audit report appended to {log_file}")
        except OSError as err:
            print("Could not save audit log:", err)

if __name__ == "__main__": 
    run_auditor()