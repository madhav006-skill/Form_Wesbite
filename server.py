from http.server import HTTPServer, SimpleHTTPRequestHandler
import urllib.parse
import json
from datetime import datetime

class FormHandler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/process.php':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            params = urllib.parse.parse_qs(post_data)
            
            # Extract form data
            data = {k: v[0] if v else '' for k, v in params.items()}
            first = data.get('first_name', '').strip()
            last = data.get('last_name', '').strip()
            email = data.get('email', '').strip()
            phone = data.get('phone', '').strip()
            dob = data.get('dob', '').strip()
            gender = data.get('gender', '').strip()
            address = data.get('address', '').strip()
            course = data.get('course', '').strip()
            batch = data.get('batch', '').strip()
            
            # Validation
            errors = []
            if not first:
                errors.append("First name is required.")
            if not email:
                errors.append("Email is required.")
            
            # Generate HTML response
            html = f"""<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <title>Application Submitted</title>
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <main class="container">
"""
            
            if errors:
                html += """    <h2 style='color:red;'>Submission failed</h2>
    <ul>
"""
                for err in errors:
                    html += f"      <li>{err}</li>\n"
                html += """    </ul>
    <a href="index.html">Go back</a>
"""
            else:
                html += f"""    <h2 style='color:#2b7cff;'>Application Submitted Successfully! ✓</h2>
    <p><strong>Name:</strong> {first} {last}</p>
    <p><strong>Email:</strong> {email}</p>
    <p><strong>Phone:</strong> {phone}</p>
    <p><strong>DOB:</strong> {dob}</p>
    <p><strong>Gender:</strong> {gender}</p>
    <p><strong>Course / Batch:</strong> {course} — {batch}</p>
    <p><strong>Address:</strong><br>{address.replace(chr(10), '<br>')}</p>
    <p style='color:#2b7cff;'><em>Submitted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</em></p>
    <button onclick="window.print()">Print</button>
    <br><br>
    <a href="index.html">Submit another</a>
"""
            
            html += """  </main>
</body>
</html>"""
            
            # Send response
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html.encode('utf-8'))
        else:
            super().do_POST()
    
    def do_GET(self):
        # Serve static files normally
        return SimpleHTTPRequestHandler.do_GET(self)

if __name__ == '__main__':
    port = 8000
    server = HTTPServer(('localhost', port), FormHandler)
    print(f'✓ Server running at http://localhost:{port}')
    print(f'✓ Open http://localhost:{port}/index.html in your browser')
    print('Press Ctrl+C to stop the server\n')
    server.serve_forever()
