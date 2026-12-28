from pathlib import Path
import hashlib,json,subprocess,sys,tempfile
exe=Path(sys.argv[1]).resolve(strict=True)
def run(args,requests=()):
    body="".join(json.dumps(message)+"\n" for message in requests)
    return subprocess.run([exe,"mcp",*args],input=body,text=True,encoding="utf8",
        capture_output=True,timeout=45,creationflags=subprocess.CREATE_NO_WINDOW)
def request(i,method,params):
    return {"jsonrpc":"2.0","id":i,"method":method,"params":params}
with tempfile.TemporaryDirectory(prefix="alt-pptx-accept-") as tmp:
    base=Path(tmp)
    src=base/"read"
    dest=base/"write"
    src.mkdir()
    dest.mkdir()
    read=["--automation-read-root",str(src)]
    write=["--automation-write-root",str(dest)]
    for args in [[],read,write,["--headless"],["--sample"]]:
        p=run(args)
        if not p.returncode or p.stdout or "requires both" not in p.stderr:
            sys.exit("expected rejection: "+repr(args))
    (src/"slides.txt").write_text("Slide 1\n日本語 ABC","utf8")
    (base/"outside.txt").write_text("outside","utf8")
    requests=[request(1,"initialize",{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"acceptance","version":"1"}}),
              {"jsonrpc":"2.0","method":"notifications/initialized"},
              request(2,"tools/list",{}),request(3,"resources/list",{})]
    for i,(tool,path) in enumerate([("open_presentation",src/"slides.txt"),("open_presentation",base/"outside.txt"),
                                  ("save_presentation",dest/"saved.deckcraft"),("save_presentation",base/"outside.deckcraft")],4):
        requests.append(request(i,"tools/call",{"name":tool,"arguments":{"path":str(path)}}))
    p=run(read+write,requests)
    if p.returncode:
        sys.exit(p.stderr)
    results={m["id"]:m["result"] for m in map(json.loads,p.stdout.splitlines()) if "id" in m}
    names=sorted(t["name"] for t in results[2]["tools"])
    uris=sorted(r["uri"] for r in results[3]["resources"])
    if results[1]["serverInfo"]["name"]!="deckcraft" or len(set(names))!=26 or not {"deckcraft://document","deckcraft://commands"}.issubset(uris):
        sys.exit("unexpected MCP surface")
    if [results[i]["isError"] for i in range(4,8)]!=[False,True,False,True]:
        sys.exit("unexpected read/write permissions")
    if not (dest/"saved.deckcraft").stat().st_size or (base/"outside.deckcraft").exists():
        sys.exit("unexpected output files")
    print(json.dumps({"sha256":hashlib.sha256(exe.read_bytes()).hexdigest(),"tools":names,"uris":uris,"permissions":"passed"}))
