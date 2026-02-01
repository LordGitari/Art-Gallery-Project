import socket

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 8080))
    server.listen(5)
    print("Server running on http://localhost:8080")
    
    while True:
        client, address = server.accept()
        request = client.recv(1024).decode()
        
        # Simple HTTP response
        response = """HTTP/1.1 200 OK
Content-Type: text/html

<html>
<body>
    <h1>Hello from Python Server!</h1>
    <p>This is a basic web server built from scratch.</p>
     <h1>Brayo.</h1>
</body>
</html>"""
        
        client.send(response.encode())
        client.close()

if __name__ == "__main__":
    start_server()