import socket
import termcolor

def scan(ip, ports):
    print("\n" + "Start Scanning..." + str(ip) + "\n")

    for ports in range(1,ports + 1):
        connection(ip,ports)
        
    print("\n" + "---compeleted--- " + str(ip))


def connection(ip, port):
    try:
        sock = socket.socket()
        sock.connect((ip, port))
        print("[+] Port Opened -- " + "Port: " + str(port))
        sock.close()
    except:
        pass


target_ip = input("[*] Enter Target IP To Scan (or split them with ʼ,ʼ): ")
ports  = int(input("[*] Enter How Many Port To Scan: "))


if "," in target_ip:
    print("\n" + "[+] Scan multiple Targets... ")
    for addr in target_ip.split(","):
        scan(addr, ports)
else:
    scan(target_ip, ports)




