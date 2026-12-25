from pathlib import Path
from struct import unpack_from
from hashlib import sha256
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
ico=(root/'UQoder.ico').read_bytes()
app=None
for path in sorted((root/'out').glob('*.exe')):
 b=path.read_bytes()
 def n(i):return unpack_from('<I',b,i)[0]
 def h(i):return unpack_from('<H',b,i)[0]
 pe=n(60)
 assert b[pe:pe+6]==b'PE\0\0d\x86' and h(pe+24+68)==2
 start=pe+24+h(pe+20)
 sec={b[i:i+8].rstrip(b'\0'):(n(i+12),n(i+20)) for i in range(start,start+40*h(pe+6),40)}
 r,o=sec[b'.rsrc']
 def tree(pos,keys):
  for j in range(h(pos+14)):
   entry=pos+16+8*j
   a=n(entry+4)
   k=keys+(n(entry),)
   if a>>31:yield from tree(o+(a&0x7fffffff),k)
   else:
    offset=n(o+a)-r+o
    length=n(o+a+4)
    assert o<=offset and offset+length<=len(b)
    yield k,b[offset:offset+length]
 res=dict(tree(o,()))
 for i in range(7):
  size,off=unpack_from('<II',ico,14+i*16)
  assert res[3,i+1,1033]==ico[off:off+size]
 ET.fromstring(res[24,1,1033])
 assert '1.0.0.0'.encode('utf-16le') in res[16,1,1033]
 assert '--app=https://uqoder.vercel.app/'.encode('utf-16le') in b
 if app:assert app==res[10,101,1033]
 else:app=b
 print(sha256(b).hexdigest(),path.name)
assert len(list((root/'out').glob('*.exe')))==2
