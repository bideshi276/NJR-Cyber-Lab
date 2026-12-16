import socket
import platform

print("=" * 40)
print("       NJR CYBER LAB")
print("    NETWORK INFORMATION TOOL")
print("=" * 40)

hostname = socket.gethostname()

try:
    ip_address = socket.gethostbyname(hostname)
except socket.gaierror:
    ip_address = "Unavailable"

print("Hostname:", hostname)
print("Local IP:", ip_address)
print("System:", platform.system())
print("Version:", platform.release())

print("=" * 40)
print("Network information check completed.")
