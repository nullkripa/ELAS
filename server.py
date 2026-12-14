from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import sqlite3, json, os, webbrowser, threading
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
seed={'employees':[dict(id='ADMIN',name='System Administrator',email='admin@example.com',department='HR',designation='Administrator',password='admin123',role='admin'),dict(id='EMP001',name='Demo Employee',email='employee@example.com',department='IT',designation='Developer',password='emp123',role='employee')],'attendance':[],'leaves':[]}
with sqlite3.connect('elas.db') as c:
 c.execute('CREATE TABLE IF NOT EXISTS state (id INTEGER PRIMARY KEY, data TEXT NOT NULL)')
 c.execute('INSERT OR IGNORE INTO state VALUES (1,?)',(json.dumps(seed),))
class Handler(SimpleHTTPRequestHandler):
 def reply(self,data,status=200):
  b=json.dumps(data).encode(); self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
 def do_GET(self):
  if self.path=='/api/state':
   with sqlite3.connect('elas.db') as c: self.reply(json.loads(c.execute('SELECT data FROM state WHERE id=1').fetchone()[0]))
  elif self.path in ('/','/index.html'): super().do_GET()
  else: self.send_error(404)
 def do_POST(self):
  if self.path!='/api/state': return self.send_error(404)
  try:
   data=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
   if not all(isinstance(data[k],list) for k in ('employees','attendance','leaves')): raise ValueError()
   with sqlite3.connect('elas.db') as c: c.execute('UPDATE state SET data=? WHERE id=1',(json.dumps(data),))
   self.reply({'ok':True})
  except Exception: self.reply({'error':'Invalid data'},400)
if __name__=='__main__':
 server=ThreadingHTTPServer(('127.0.0.1',8000),Handler)
 print('ELAS running at http://127.0.0.1:8000 — keep this window open')
 threading.Timer(1,lambda:webbrowser.open('http://127.0.0.1:8000')).start()
 server.serve_forever()
