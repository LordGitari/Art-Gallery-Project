import socket
import threading

def handle_client(client_socket):
    try:
        request = client_socket.recv(1024).decode('utf-8')
        
        # Check if request is empty
        if not request or not request.strip():
            client_socket.close()
            return
        
        # Parse the request
        lines = request.split('\n')
        first_line = lines[0]
        
        # Check if first line has enough parts
        parts = first_line.split()
        if len(parts) < 2:
            client_socket.close()
            return
            
        method = parts[0]
        path = parts[1]
        
        # Route handling
        if path == '/':
            response_body = """
            <html>
            <body>
                <h1>Welcome to Python Web Server!</h1>
                <p><a href="/about">About</a></p>
                <p><a href="/contact">Contact</a></p>
            </body>
            </html>
            """
        elif path == '/about':
            response_body = """
            <html>
            <body>
                <h1>About Page</h1>
                <p>This is a custom Python web server!</p>
                <p><a href="/">Home</a></p>
            </body>
            </html>
            """
        elif path == '/contact':
            response_body = """
            <html>
            <body>
                <h1>Contact Page</h1>
                <p>Email: contact@example.com</p>
                <p><a href="/">Home</a></p>
            </body>
            </html>
            """
        else:
            response_body = """
            <html>
            <body>
                <h1>404 - Page Not Found</h1>
                <p><a href="/">Home</a></p>
            </body>
            </html>
            """
        
        # Create HTTP response
        response = f"""HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: {len(response_body)}

{response_body}"""
        
        client_socket.send(response.encode('utf-8'))
        
    except Exception as e:
        print(f"Error handling client: {e}")
    finally:
        client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server.bind(('localhost', 8000))
        server.listen(5)
        print("Server running on http://localhost:8000")
        print("Press Ctrl+C to stop the server")
        
        while True:
            client_socket, addr = server.accept()
            print(f"Connection from {addr}")
            
            # Handle each client in a separate thread
            client_thread = threading.Thread(target=handle_client, args=(client_socket,))
            client_thread.start()
            
    except KeyboardInterrupt:
        print("\nServer stopped")
    except Exception as e:
        print(f"Server error: {e}")
    finally:
        server.close()

if __name__ == "__main__":
    start_server()