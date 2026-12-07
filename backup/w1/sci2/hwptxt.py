import struct,zlib,sys,re
def cfb(data):
    ss=1<<struct.unpack_from('<H',data,30)[0]; mss=1<<struct.unpack_from('<H',data,32)[0]
    nfat,dirst,_,cut,minist,nmini,difst,ndif=struct.unpack_from('<IIIIIIII',data,44)
    sec=lambda i:data[(i+1)*ss:(i+2)*ss]
    difat=list(struct.unpack_from('<109I',data,76)); d=difst
    while d<0xFFFFFFFA and ndif:
        s=sec(d); v=struct.unpack('<%dI'%(ss//4),s); difat+=v[:-1]; d=v[-1]
    fat=[]
    for f in difat[:nfat]: fat+=struct.unpack('<%dI'%(ss//4),sec(f))
    def chain(st):
        out=[];c=st
        while c<0xFFFFFFFA: out.append(c); c=fat[c]
        return out
    dirb=b''.join(sec(i) for i in chain(dirst))
    ents=[]
    for i in range(len(dirb)//128):
        e=dirb[i*128:(i+1)*128];nl=struct.unpack_from('<H',e,64)[0]
        name=e[:max(nl-2,0)].decode('utf-16le','ignore');typ=e[66]
        l,r,ch=struct.unpack_from('<III',e,68);st,sz=struct.unpack_from('<IQ',e,116)
        ents.append(dict(name=name,typ=typ,l=l,r=r,ch=ch,st=st,sz=sz))
    root=ents[0];ministream=b''.join(sec(i) for i in chain(root['st']))
    mfat=[]
    for i in chain(minist) if nmini else []: mfat+=struct.unpack('<%dI'%(ss//4),sec(i))
    def read(e):
        if e['sz']<cut and e['typ']==2:
            out=[];c=e['st']
            while c<0xFFFFFFFA: out.append(ministream[c*mss:(c+1)*mss]); c=mfat[c]
            return b''.join(out)[:e['sz']]
        return b''.join(sec(i) for i in chain(e['st']))[:e['sz']]
    # build paths
    paths={}
    def walk(i,pref):
        if i==0xFFFFFFFF or i>=len(ents):return
        e=ents[i];walk(e['l'],pref);walk(e['r'],pref)
        p=pref+'/'+e['name'];paths[p]=e
        if e['typ']==1: walk(e['ch'],p)
    walk(root['ch'],'')
    return paths,read
def text(fn):
    data=open(fn,'rb').read();paths,read=cfb(data)
    hdr=read(paths['/FileHeader']);flags=struct.unpack_from('<I',hdr,36)[0];comp=flags&1
    secs=sorted([p for p in paths if p.startswith('/BodyText/Section')],key=lambda p:int(re.sub(r'\D','',p)))
    out=[]
    for p in secs:
        b=read(paths[p])
        if comp: b=zlib.decompress(b,-15)
        i=0
        while i+4<=len(b):
            h=struct.unpack_from('<I',b,i)[0];tag=h&0x3FF;sz=h>>20;i+=4
            if sz==0xFFF: sz=struct.unpack_from('<I',b,i)[0];i+=4
            if tag==67:
                raw=b[i:i+sz];s=[];j=0
                while j+2<=len(raw):
                    c=struct.unpack_from('<H',raw,j)[0]
                    if c in (1,2,3,11,12,14,15,16,17,18,21,22,23): j+=16;
                    elif c in (4,5,6,7,8,9,19,20): j+=16
                    elif c==10 or c==13: s.append('\n');j+=2
                    elif c<32: j+=2
                    else: s.append(chr(c));j+=2
                    continue
                out.append(''.join(s).rstrip())
            i+=sz
    return '\n'.join(x for x in out if x.strip())
if __name__=='__main__':
    for fn in sys.argv[1:]:
        try: t=text(fn)
        except Exception as e: t='ERR '+repr(e)
        print(fn.split('/')[-1][:20],len(t))
        open('hwp/'+fn.split('/')[-1][:8]+'.txt','w',errors='ignore').write(t)
