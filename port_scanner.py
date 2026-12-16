import socket

target = "127.0.0.1"

ports = [21, 22, 53, 80, 443, 8080, 8000, 5000]

print("=" * 40)
print("       NJR CYBER LAB")
print("       LOCAL PORT SCANNER")
print("=" * 40)

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN] Port {port}")
    else:
        print(f"[CLOSED] Port {port}")

    sock.close()

print("=" * 40)
print("Local scan completed.")
