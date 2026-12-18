class LoadBalancer:
    def __init__(self, servers):
        self.servers = servers       # सभी एक्टिव सर्वर्स की लिस्ट
        self.current_index = 0       # अभी किस सर्वर की बारी है

    def get_next_server(self):
        if not self.servers:
            return "No active servers available!"

        # Round Robin: बारी-बारी सर्वर चुनना
        server = self.servers[self.current_index]
        # Modulo (%) का इस्तेमाल ताकि आखिरी सर्वर के बाद फिर से 0 (पहला सर्वर) आए
        self.current_index = (self.current_index + 1) % len(self.servers)
        return server

    def remove_server(self, server):
        if server in self.servers:
            self.servers.remove(server)
            self.current_index = 0  # इंडेक्स को सुरक्षित रीसेट कर दो
            print(f"\n[ALERT] {server} down ho gaya! Traffic ab baki servers par jayega.\n")

# Test: 3 सर्वर्स का सेटअप
lb = LoadBalancer(["Server-1", "Server-2", "Server-3"])

print("--- Normal Traffic (6 Requests) ---")
for i in range(1, 7):
    target = lb.get_next_server()
    print(f"Request {i} -> {target}")

# मान लो Server-2 क्रैश हो गया
lb.remove_server("Server-2")

print("--- Traffic After Server-2 Fails (4 Requests) ---")
for i in range(7, 11):
    target = lb.get_next_server()
    print(f"Request {i} -> {target}")