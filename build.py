# Build on x86_64 Linux with gcc, GNU binutils (i386pep) and Python 3.
from pathlib import Path
from struct import pack as p,unpack_from as u
import subprocess as sp,os
def run(*args): sp.run(args,check=True)
root=Path(__file__).resolve().parent
out=root/'out'
out.mkdir(exist_ok=True)
os.chdir(out)
libs=[]
for dll,names in {
'kernel32':'CloseHandle CreateDirectoryW CreateFileW DeleteFileW ExitProcess FindResourceW GetCommandLineW GetFileAttributesW LoadResource LockResource MoveFileExW RemoveDirectoryW SizeofResource WriteFile lstrcatW lstrcmpiW lstrcpyW lstrlenW',
'user32':'MessageBoxW','ole32':'CoCreateInstance CoInitializeEx CoUninitialize',
'shell32':'CommandLineToArgvW SHGetFolderPathW ShellExecuteW'}.items():
 Path('api.def').write_text('LIBRARY '+dll+'.dll\nEXPORTS\n'+'\n'.join(names.split())+'\n')
 Path('symbols.s').write_text('.text\n'+''.join('.globl '+n+'\n'+n+': ret\n' for n in names.split()))
 run('as','symbols.s','-o','symbols.o')
 run('ld','-mi386pep','--no-insert-timestamp','--dll','api.def','symbols.o','--out-implib',dll+'.a','-o','discard.tmp')
 Path('discard.tmp').unlink()
 libs.append(dll+'.a')
def pad(b):return b+b'\0'*(-len(b)%4)
def w(s):return (s+'\0').encode('utf-16le')
def node(name,value=b'',kids=(),txt=False):
 b=pad(p('<HHH',0,len(value)//(2 if txt else 1),int(txt))+w(name))+value
 for k in kids:b=pad(b)+k
 return p('<H',len(b))+b[2:]
def resources(name,launcher,rva=0):
 ico=(root/'UQoder.ico').read_bytes()
 group=ico[:6]
 tree={3:{}}
 for i in range(u('<H',ico,4)[0]):
  at=6+i*16
  size,pos=u('<II',ico,at+8)
  tree[3][i+1]={1033:ico[pos:pos+size]}
  group+=ico[at:at+12]+p('<H',i+1)
 tree[14]={1:{1033:group}}
 fields=dict(FileDescription='UQoder MS Desktop'+(' Setup' if launcher else ''),ProductName='UQoder MS',FileVersion='1.0.0.0',ProductVersion='1.0.0.0',OriginalFilename=name)
 strings=node('StringFileInfo',kids=[node('040904B0',kids=[node(k,w(v),txt=True) for k,v in fields.items()],txt=True)],txt=True)
 vs=node('VS_VERSION_INFO',p('<13I',0xfeef04bd,65536,65536,0,65536,0,63,0,0x40004,1,0,0,0),[strings,node('VarFileInfo',kids=[node('Translation',p('<HH',1033,1200))],txt=True)])
 tree[16]={1:{1033:vs}}
 tree[24]={1:{1033:b'<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0"><assemblyIdentity type="win32" name="UQoder.Desktop" version="1.0.0.0" processorArchitecture="amd64"/><trustInfo xmlns="urn:schemas-microsoft-com:asm.v3"><security><requestedPrivileges><requestedExecutionLevel level="asInvoker" uiAccess="false"/></requestedPrivileges></security></trustInfo></assembly>'}}
 if launcher:tree[10]={101:{1033:launcher}}
 buf=bytearray()
 def add(t):
  start=len(buf)
  if isinstance(t,bytes):
   buf.extend(p('<IIII',rva+start+16,len(t),0,0)+pad(t))
   return start
  buf.extend(p('<IIII',0,0,0,len(t)<<16)+bytes(len(t)*8))
  for i,(k,v) in enumerate(sorted(t.items())):
   a=start+16+i*8
   val=add(v)
   buf[a:a+8]=p('<II',k,val)
  return start|0x80000000
 add(tree)
 return buf
launcher=None
for setup in (False,True):
 name='UQoderMS-'+('Setup-' if setup else '')+'1.0.0-x64.exe'
 rva=0
 for attempt in range(2):
  Path('resources.bin').write_bytes(resources(name,launcher,rva))
  run('objcopy','-I','binary','-O','pe-x86-64','-B','i386:x86-64','--rename-section','.data=.rsrc,alloc,load,readonly,data,contents','resources.bin','res.o')
  run('gcc','-c','-Os','-fno-merge-constants','-fno-stack-protector','-mabi=ms','-fshort-wchar','-mno-red-zone','-fno-asynchronous-unwind-tables','-fno-ident','-ffreestanding','-fpie',*(['-DSETUP'] if setup else []),root/'app.c','-o','app.o')
  run('objcopy','--rename-section','.rodata=.rdata','app.o')
  run('ld','-mi386pep','--subsystem','windows','--no-insert-timestamp','-s','-e','entry','app.o','res.o',*libs,'-o',name)
  data=Path(name).read_bytes()
  pe=u('<I',data,60)[0]
  offset=u('<I',data,pe+24+112+16)[0]
  if attempt:assert offset==rva
  rva=offset
 assert (launcher in data if setup else w('--app=https://uqoder.vercel.app/')[:-2] in data)
 launcher=data
 print(name,len(data))
