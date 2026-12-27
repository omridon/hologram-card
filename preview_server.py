# Local preview server for the hologram card. Python's own http.server cannot jump inside a video, so clips froze instead of repeating.
# Run: python preview_server.py  (then open http://localhost:8766)
import http.server, os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def do_GET(s):
        p=s.translate_path(s.path)
        if not os.path.isfile(p): return super().do_GET()
        n=os.path.getsize(p); m=re.match(r'bytes=(\d*)-(\d*)',s.headers.get('Range',''))
        a,b=0,n-1
        if m:
            if m[1]: a=int(m[1]); b=min(int(m[2] or n-1),n-1)
            else: a=max(0,n-int(m[2]))
        s.send_response(206 if m else 200)
        s.send_header('Content-Type',s.guess_type(p)); s.send_header('Accept-Ranges','bytes'); s.send_header('Cache-Control','no-store')
        if m: s.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        s.send_header('Content-Length',str(b-a+1)); s.end_headers()
        with open(p,'rb') as f:
            f.seek(a); left=b-a+1
            try:
                while left>0:
                    d=f.read(min(65536,left)); s.wfile.write(d); left-=len(d)
            except OSError: pass
http.server.ThreadingHTTPServer(('localhost', int(sys.argv[1]) if len(sys.argv) > 1 else 8766), H).serve_forever()
