from http.server import BaseHTTPRequestHandler, HTTPServer

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("HTTP method:", self.command)  
        print("Path:", self.path)  
        print("Headers:", self.headers)  

        # Відповідь клієнту
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        message = f"<html><body><h1>You have requested the following: {self.path}</h1></body></html>"
        self.wfile.write(message.encode('utf-8'))

server_address = ('', 8000)
httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
print("Сервер запущено на порту 8000...")
httpd.serve_forever()
