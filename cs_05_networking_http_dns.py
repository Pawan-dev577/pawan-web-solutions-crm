import socket
import urllib.request

domain = "google.com"

# 1. DNS Lookup: नाम (Domain) को IP Address में बदलना
try:
    ip_address = socket.gethostbyname(domain)
    print(f"DNS Lookup -> {domain} ka IP Address hai: {ip_address}")
except socket.gaierror as e:
    print("DNS Lookup failed:", e)

# 2. HTTP GET Request: सर्वर से जवाब और Status Code लेना
url = f"https://{domain}"
try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=5) as response:
        print(f"HTTP Status Code: {response.status} ({response.reason})")
        print("Server Header:   ", response.headers.get("Server"))
        print("Content-Type:    ", response.headers.get("Content-Type"))
except Exception as e:
    print("HTTP Request failed:", e)