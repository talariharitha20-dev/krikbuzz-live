from http.server import BaseHTTPRequestHandler, HTTPServer
import json, random
match = {"team1": "India", "team2": "Australia", "score": 185, "wickets": 4, "overs": 18.5, "commentary": "Kohli hits a four!"}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            with open("index.html","rb") as f:
                self.send_response(200)
                self.send_header("Content-type","text/html")
                self.end_headers()
                self.wfile.write(f.read())
        elif self.path == "/api/match":
            match["score"] += random.choice([0,1,2,4,6])
            match["overs"] = round(match["overs"]+0.1,1)
            self.send_response(200)
            self.send_header("Content-type","application/json")
            self.end_headers()
            self.wfile.write(json.dumps(match).encode())
        else:
            self.send_response(404); self.end_headers()
    def log_message(self, *a): pass
print("Server running on http://localhost:8000")
HTTPServer(("localhost",8000), Handler).serve_forever()