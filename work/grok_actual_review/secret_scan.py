import re,os,sys,zipfile,gzip,io
pat=re.compile(rb'(?i)(salt|passw(or)?d|passwd|secret|api[_-]?key|token|private key|BEGIN [A-Z ]*KEY|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|github_pat_|sk-[A-Za-z0-9]{20,}|xox[bap]-|username\s*[:=]|bearer\s+[A-Za-z0-9._-]{20,})')
benign=re.compile(rb'(?i)(secret[ _-]?scan|SECRET_SCAN|secret-scanned|secrets? I withheld|no secret)')
hits=[];n=0
def scan(name,data):
    global n; n+=1
    if name.endswith('.zip'):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for i in z.namelist():
                if os.path.basename(i) in ('SECRET_SCAN.txt','secret_scan.py'): continue
                scan(name+'!'+i,z.read(i))
        return
    if name.endswith('.gz'): scan(name[:-3],gzip.decompress(data)); return
    for m in pat.finditer(data):
        ctx=data[max(0,m.start()-20):m.end()+20]
        b=bool(benign.search(ctx)); hits.append((name,"(scan-word)" if b else "[WITHHELD sha256 "+__import__("hashlib").sha256(m.group(0)).hexdigest()[:16]+"]","benign-word" if b else "REVIEW"))
root=sys.argv[1]
for r,_,fs in os.walk(root):
    if '.git' in r.split(os.sep): continue
    for f in fs:
        if f in ('SECRET_SCAN.txt','secret_scan.py'): continue  # self-referential: the pattern list and its own log
        p=os.path.join(r,f); scan(os.path.relpath(p,root),open(p,'rb').read())
print("files scanned (incl. nested archive members):",n)
for h in hits: print("HIT",h)
print("hits needing review:",sum(1 for h in hits if h[2]=='REVIEW'),"| benign scan-word hits:",sum(1 for h in hits if h[2]!='REVIEW'))
