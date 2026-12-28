from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import parse_qs
from html import escape

LOGIN = '<h1>Login</h1><form method="post" action="/login"><label>Username <input id="username" name="username"></label><label>Password <input id="password" name="password" type="password"></label><button id="login" type="submit">Login</button></form>'

class Handler(BaseHTTPRequestHandler):
    def respond(self, status, body, content_type='text/html', cookie=None):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        if cookie:
            self.send_header('Set-Cookie', cookie)
        self.end_headers()
        self.wfile.write(body.encode())

    def api(self, status, data):
        self.respond(status, json.dumps(data), 'application/json')

    def do_GET(self):
        if self.path == '/':
            self.respond(200, LOGIN)
        elif self.path == '/dashboard':
            if 'demo_session=1' in self.headers.get('Cookie', ''):
                self.respond(200, '<h1 id="welcome">Welcome</h1><form method="post" action="/logout"><button id="logout">Logout</button></form>')
            else:
                self.respond(401, LOGIN)
        elif self.path == '/api/items/1':
            self.api(200, {'id': 1, 'name': 'Notebook'})
        else:
            self.api(404, {'error': 'Not found'})

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        if self.path == '/login':
            data = parse_qs(raw.decode())
            user = data.get('username', [''])[0]
            password = data.get('password', [''])[0]
            if not user or not password:
                self.respond(400, LOGIN + '<p id="error">Required fields</p>')
            elif (user, password) == ('demo', 'demo123'):
                self.respond(200, '<h1 id="welcome">Welcome</h1><form method="post" action="/logout"><button id="logout">Logout</button></form>', cookie='demo_session=1; Path=/; HttpOnly; SameSite=Lax')
            else:
                self.respond(401, LOGIN + '<p id="error">Invalid credentials</p>')
        elif self.path == '/logout':
            self.respond(200, LOGIN, cookie='demo_session=; Path=/; Max-Age=0')
        elif self.path == '/api/items':
            try:
                data = json.loads(raw)
            except (ValueError, UnicodeError):
                data = None
            if not isinstance(data, dict) or not isinstance(data.get('name'), str) or not data['name'].strip():
                self.api(400, {'error': 'Name required'})
            else:
                self.api(201, {'id': 2, 'name': data['name']})
        else:
            self.api(404, {'error': 'Not found'})

if __name__ == '__main__':
    ThreadingHTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
