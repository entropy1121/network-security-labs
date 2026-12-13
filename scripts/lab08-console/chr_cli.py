import socket,time,re,sys
from pathlib import Path
port=int(sys.argv[1]); commands=sys.argv[2:]
s=socket.create_connection(('127.0.0.1',port),10); s.settimeout(.3)
def drain():
 data=b''; end=time.monotonic()+2
 while time.monotonic()<end:
  try:
   b=s.recv(65536)
   if not b: break
   data+=b; end=time.monotonic()+.5
  except TimeoutError: pass
 return data
out=drain()
for command in commands:
 s.sendall(command.encode()+b'\r\n'); time.sleep(.3); out+=drain()
s.close()
print(out.decode('utf-8','replace'))
