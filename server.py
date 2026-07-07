import http.server, os, socketserver, functools

PORT = int(os.environ.get("PORT", "4192"))
DIR = os.path.dirname(os.path.abspath(__file__))
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIR)
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"SEA portal serving {DIR} on port {PORT}")
    httpd.serve_forever()
