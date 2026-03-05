import http.server
import socketserver
import webbrowser
import os

PORT = 8080
HTML_FILE = "penguin_apology.html"

# Make sure the HTML file exists next to this script
if not os.path.exists(HTML_FILE):
    print(f"❌  '{HTML_FILE}' not found. Make sure it's in the same folder as server.py")
    exit(1)

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "":
            self.path = f"/{HTML_FILE}"
        return super().do_GET()

    def log_message(self, format, *args):
        # Suppress noisy request logs; only show startup message
        pass

print(f"🐧  Penguin Apology Server starting...")
print(f"🌐  Opening http://localhost:{PORT} in your browser...")
print(f"⛔  Press Ctrl+C to stop the server\n")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    webbrowser.open(f"http://localhost:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n👋  Server stopped. Goodbye!")