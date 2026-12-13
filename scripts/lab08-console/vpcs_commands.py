import socket,time,sys
from pathlib import Path
port=int(sys.argv[1]); dest=Path(sys.argv[2]);commands=sys.argv[3:];s=socket.create_connection(('127.0.0.1',port),10);s.settimeout(.4);out=b''
time.sleep(.5)
try:
 while s.recv(65536): pass
except TimeoutError: pass
for cmd in commands:
 s.sendall(cmd.encode()+b'\r\n'); data=b''; end=time.monotonic()+45
 while time.monotonic()<end:
  try:
   b=s.recv(65536)
   if not b:break
   data+=b
   if b'VPCS>' in data:break
  except TimeoutError:pass
 out+=data
s.close();dest.write_bytes(out);print(out.decode('utf-8','replace'))
