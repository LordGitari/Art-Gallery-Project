import socket
import os

def get_content_type(file_path):
    if file_path.endswith('.html'):
        return 'text/html'
    elif file_path.endswith('.css'):
        return 'text/css'
    elif file_path.endswith('.js'):
        return 'application/javascript'
    elif file_path.endswith('.jpg') or file_path.endswith('.jpeg'):
        return 'image/jpeg'
    else:
        return 'text/plain'

def handle_request(request):
    lines = request.split('\n')
    if lines:
        method, path, _ = lines[0].split()
        
        if path == '/':
            path = '/Index.html'
        
        file_path = '.' + path
        
        try:
            with open(file_path, 'rb') as file:
                content = file.read()
            
            content_type = get_content_type(file_path)
            response = f"""HTTP/1.1 200 OK
Content-Type: {content_type}
Content-Length: {len(content)}

""".encode() + content
            
        except FileNotFoundError:
            response = """HTTP/1.1 404 Not Found
Content-Type: text/html

<html><body><h1>404 - File Not Found</h1></body></html>""".encode()
    
    return response

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('localhost', 8000))
    server.listen(5)
    print("File server running on http://localhost:8000")
    
    try:
        while True:
            client, address = server.accept()
            request = client.recv(1024).decode()
            response = handle_request(request)
            client.send(response)
            client.close()
    except KeyboardInterrupt:
        server.close()

if __name__ == "__main__":
    start_server()