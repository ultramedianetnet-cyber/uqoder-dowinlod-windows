// UQoder MS Windows x64. Only public Win32 APIs. No background service.
typedef unsigned short W;
typedef unsigned D;
typedef void *P;
typedef long long I;
typedef const W *S;
#define NAME L"UQoder MS"
#define SITE L"https://uqoder.vercel.app/"
#define ARGS L"--app=" SITE L" --window-size=1200,820"
extern void ExitProcess(D);
extern int MessageBoxW(P,S,S,D);
extern int SHGetFolderPathW(P,int,P,D,W*);
extern W* lstrcpyW(W*,S);
extern W* lstrcatW(W*,S);
extern int lstrlenW(S);
extern D GetFileAttributesW(S);
extern I ShellExecuteW(P,S,S,S,S,D);
static W path[600];
static int folder(int id,W *out,S tail){
 if(SHGetFolderPathW(0,id,0,0,out)!=0 || lstrlenW(out)+lstrlenW(tail)>=259)return 0;
 lstrcatW(out,tail);return 1;
}
static int exists(S p){D a=GetFileAttributesW(p);return a!=~0u && !(a&16);}
static int launch(void){
 int ids[]={42,38,28}; // Program Files (x86), Program Files, Local AppData
 for(int j=0;j<3;j++){
 if(folder(ids[j],path,L"\\Microsoft\\Edge\\Application\\msedge.exe") && exists(path)
 && ShellExecuteW(0,L"open",path,ARGS,0,1)>32)return 1;
 }
 if(MessageBoxW(0,L"Microsoft Edge ochilmadi. UQoder MS saytini odatiy brauzerda ochamizmi?",NAME,0x24)==6)
 return ShellExecuteW(0,L"open",SITE,0,0,1)>32;
 return 0;
}
#ifndef SETUP
void entry(void){ExitProcess(launch()?0:1);}
#else
extern P FindResourceW(P,I,I);
extern P LoadResource(P,P);
extern P LockResource(P);
extern D SizeofResource(P,P);
extern int CreateDirectoryW(S,P);
extern int RemoveDirectoryW(S);
extern int DeleteFileW(S);
extern int MoveFileExW(S,S,D);
extern P CreateFileW(S,D,D,P,D,D,P);
extern int WriteFile(P,P,D,D*,P);
extern int CloseHandle(P);
extern int CoInitializeEx(P,D);
extern void CoUninitialize(void);
extern int CoCreateInstance(P,P,D,P,P*);
extern W* GetCommandLineW(void);
extern W** CommandLineToArgvW(S,int*);
extern int lstrcmpiW(S,S);
typedef struct {D a;W b,c;unsigned char d[8];} GUID;
static GUID shell={0x21401,0,0,{192,0,0,0,0,0,0,70}};
static GUID link={0x214f9,0,0,{192,0,0,0,0,0,0,70}};
static GUID persist={0x10b,0,0,{192,0,0,0,0,0,0,70}};
static W dir[600],app[600],desk[600],menu[600],tmp[600];
#define FN(o,i,t) ((t)((*(P**)(o))[i]))
typedef int (*Set)(P,S);
typedef int (*Query)(P,P,P*);
typedef int (*Save)(P,S,int);
typedef int (*Release)(P);
static int shortcut(S name){
 P o=0,f=0;int ok=0;
 if(CoCreateInstance(&shell,0,1,&link,&o)<0)return 0;
 if(FN(o,20,Set)(o,app)>=0 && FN(o,9,Set)(o,dir)>=0 && FN(o,0,Query)(o,&persist,&f)>=0){
 ok=FN(f,6,Save)(f,name,1)>=0;
 FN(f,2,Release)(f);
 }
 FN(o,2,Release)(o);return ok;
}
static int install(void){
 P r=FindResourceW(0,101,10);
 if(!r)return 0;
 D n=SizeofResource(0,r),k=0;
 P data=LockResource(LoadResource(0,r));
 if(!data||!n)return 0;
 CreateDirectoryW(dir,0);
 P h=CreateFileW(tmp,0x40000000,0,0,1,128,0);
 if(h==(P)-1)return 0;
 int ok=WriteFile(h,data,n,&k,0)&&k==n;
 CloseHandle(h);
 if(!ok||!MoveFileExW(tmp,app,9)){DeleteFileW(tmp);return 0;}
 if(CoInitializeEx(0,2)<0)return 0;
 ok=shortcut(menu)&&shortcut(desk);
 CoUninitialize();return ok;
}
void entry(void){
 int count=0;W** v=CommandLineToArgvW(GetCommandLineW(),&count);
 int quiet=0,remove=0;
 for(int i=1;v && i<count;i++){
 if(!lstrcmpiW(v[i],L"/S"))quiet=1;
 if(!lstrcmpiW(v[i],L"/remove"))remove=1;
 }
 if(!folder(28,dir,L"\\UQoderMS.Desktop") || lstrlenW(dir)>225 ||
 !folder(16,desk,L"\\UQoder MS Desktop.lnk")||!folder(2,menu,L"\\UQoder MS Desktop.lnk")){if(!quiet)MessageBoxW(0,L"Windows papkalariga kirib bo'lmadi.",NAME,16);ExitProcess(1);}
 lstrcatW(lstrcpyW(app,dir),L"\\UQoderMS.exe");
 lstrcatW(lstrcpyW(tmp,dir),L"\\UQoderMS.new");
 if(!quiet&&!remove&&exists(app)){
 int c=MessageBoxW(0,L"UQoder MS Desktop allaqachon o'rnatilgan.\n\nYes = qayta o'rnatish\nNo = olib tashlash\nCancel = bekor qilish",NAME,0x23);
 if(c==2)ExitProcess(2);
 remove=(c==7);
 }
 if(remove){
 if(!quiet&&MessageBoxW(0,L"UQoder MS Desktop va uning yorliqlari olib tashlansinmi?",NAME,0x124)!=6)ExitProcess(2);
 DeleteFileW(desk);DeleteFileW(menu);DeleteFileW(app);RemoveDirectoryW(dir);
 int ok=!exists(app)&&!exists(menu)&&!exists(desk);
 if(!quiet)MessageBoxW(0,ok?L"Dastur olib tashlandi.":L"Ayrim fayllarni olib tashlab bo'lmadi.",NAME,ok?64:16);
 ExitProcess(ok?0:1);
 }
 if(!quiet&&MessageBoxW(0,L"UQoder MS Desktop 1.0.0\n\nDastur ish stoli va Start menyusiga qo'shiladi.\nSayt Microsoft Edge oynasida ochiladi. Internet kerak.\n\nO'rnatilsinmi?",NAME,0x24)!=6)ExitProcess(2);
 if(!install()){if(!quiet)MessageBoxW(0,L"O'rnatish yakunlanmadi. Papka va yorliqlar uchun yozish ruxsatini tekshiring.",NAME,16);ExitProcess(1);}
 if(!quiet&&MessageBoxW(0,L"O'rnatildi. UQoder MS ochilsinmi?",NAME,0x24)==6)launch();
 ExitProcess(0);
}
#endif
