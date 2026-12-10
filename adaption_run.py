import subprocess, json, os, csv, datetime, sys
os.environ.pop("NO_PROXY",None); os.environ.pop("no_proxy",None)
out=subprocess.check_output(["python3",os.path.expanduser("~/workspace/custom-connectors/custom.doppler/bin/doppler.py"),"get","ADAPTION_API_KEY","--project","muse","--config","dev"],text=True)
d=json.loads(out); key=d["value"]["computed"] if isinstance(d.get("value"),dict) else d["value"]
log=open("docs/adaption-log.md","a")
def L(s): print(s); log.write(s+"\n"); log.flush()
L(f"\n## Attempt {datetime.datetime.now(datetime.timezone.utc).isoformat()}")
# build instruction csv (subset 1000)
rows=list(csv.DictReader(open("data/dataset.csv")))[:1000]
with open("data/adaption_instruction.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["prompt","completion"])
    for r in rows: w.writerow(["Classify this text as HUMAN or AI-GENERATED. Reply with one label only.\n\n"+r["text"][:1500], "AI-GENERATED" if r["label"]=="1" else "HUMAN"])
from adaption import Adaption
c=Adaption(api_key=key)
try:
    ds=c.datasets.list(limit=5)
    L(f"- Auth OK, datasets list returned: {str(ds)[:300]}")
except Exception as e:
    L(f"- BLOCKER list: {type(e).__name__}: {str(e)[:400]}"); sys.exit(0)
try:
    r=c.datasets.create(source={"name":"truthlens_instruction.csv","file_format":"csv"})
    L(f"- create (upload instructions): {str(r)[:800]}")
    # try upload if presigned url present
    s=str(r)
    import re, requests
    urls=re.findall(r"https://[^\s'\"]+",s)
    L(f"- urls found: {[u[:80] for u in urls]}")
    if urls:
        data=open("data/adaption_instruction.csv","rb").read()
        resp=requests.put(urls[0],data=data,headers={"Content-Type":"text/csv"},timeout=60)
        L(f"- presigned PUT status {resp.status_code}")
        # dataset id extraction
        m=re.search(r"dataset[_ ]?id[^a-zA-Z0-9_-]*([a-zA-Z0-9_-]{8,})",s,re.I)
        L(f"- dataset id candidate: {m.group(1) if m else 'unknown'}")
        if m:
            did=m.group(1)
            import time
            for i in range(12):
                st=c.datasets.get_status(did); L(f"- status poll {i}: {str(st)[:300]}")
                if "succeed" in str(st).lower() or "ready" in str(st).lower() or "complete" in str(st).lower(): break
                time.sleep(10)
            ad=c.datasets.adapt(did, column_mapping={"prompt":"prompt","completion":"completion"}, estimate=True)
            L(f"- adapt estimate: {str(ad)[:600]}")
except Exception as e:
    L(f"- BLOCKER create/upload: {type(e).__name__}: {str(e)[:600]}")
