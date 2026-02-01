import socket
import json
from urllib.parse import parse_qs

class WebServer:
    def __init__(self, host='localhost', port=8000):
        self.host = host
        self.port = port
        self.routes = {}
    
    def route(self, path):
        def decorator(func):
            self.routes[path] = func
            return func
        return decorator
    
    def handle_request(self, request):
        if not request or not request.strip():
            return self.error_response(400)
            
        lines = request.split('\n')
        if not lines or not lines[0].strip():
            return self.error_response(400)
        
        parts = lines[0].strip().split()
        if len(parts) < 2:
            return self.error_response(400)
            
        method, path = parts[0], parts[1]
        
        if path in self.routes:
            return self.routes[path](method, path, request)
        else:
            return self.error_response(404)
    
    def error_response(self, code):
        messages = {404: "Not Found", 400: "Bad Request"}
        return f"""HTTP/1.1 {code} {messages.get(code, 'Error')}
Content-Type: text/html

<html><body><h1>{code} - {messages.get(code, 'Error')}</h1></body></html>""".encode()
    
    def start(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((self.host, self.port))
        server.listen(5)
        print(f"Advanced server running on http://{self.host}:{self.port}")
        
        try:
            while True:
                client, address = server.accept()
                try:
                    request = client.recv(1024).decode()
                    if request:
                        response = self.handle_request(request)
                        client.send(response)
                except Exception as e:
                    print(f"Error handling request: {e}")
                finally:
                    client.close()
        except KeyboardInterrupt:
            print("\nServer stopped")
        finally:
            server.close()

# Create server instance
app = WebServer()

@app.route('/')
def home(method, path, request):
    return """HTTP/1.1 200 OK
Content-Type: text/html

<html>
<body>
    <h1>Advanced Python Web Server</h1>
    <p><a href="/about">About</a></p>
    <p><a href="/api/data">API Data</a></p>
</body>
</html>""".encode()

@app.route('/about')
def about(method, path, request):
    return """HTTP/1.1 200 OK
Content-Type: text/html

<html>
<body>
    <h1>About Page</h1>
    <p>This is a custom web server built with Python sockets!</p>
    <p><a href="/">Home</a></p>
</body>
</html>""".encode()

@app.route('/api/data')
def api_data(method, path, request):
    data = {"message": "Hello from API", "server": "Python Custom Server"}
    return f"""HTTP/1.1 200 OK
Content-Type: application/json

{json.dumps(data)}""".encode()

if __name__ == "__main__":
    app.start()