from pathlib import Path
import hashlib,subprocess,sys,shutil
pin="37827adc41fd165f9a9234ac40f94dbad353aa69"
root=Path(sys.argv[1]).resolve()
dest=Path(sys.argv[2]).resolve()
if subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()!=pin:
    sys.exit("unexpected craft-fonts revision")
attribution=root/"ATTRIBUTION.md"
credits=attribution.read_text("utf8")
notices=set()
faces=set()
for name in ("manifest.txt","latin-manifest.txt","simplified-chinese-manifest.txt"):
    for line in (root/"fonts"/name).read_text("utf8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        family,style,file,_,lic,notice,sha,_=map(str.strip,line.split("|"))
        for path in (file,notice):
            if not (root/path).resolve().is_relative_to(root):
                sys.exit("invalid manifest path")
        if hashlib.sha256((root/file).read_bytes()).hexdigest()!=sha:
            sys.exit("font hash mismatch: "+file)
        if lic!="OFL-1.1" or file not in credits or notice not in credits:
            sys.exit("check attribution: "+file)
        if "SIL OPEN FONT LICENSE" not in (root/notice).read_text("utf8").upper():
            sys.exit("check licence: "+notice)
        notices.add(notice)
        faces.add((family,style))
for face in [("Inter","Regular"),("Inter","Bold"),("BIZ UDPGothic","Regular"),("BIZ UDPGothic","Bold"),("LXGW WenKai Lite","Regular")]:
    if face not in faces:
        sys.exit("missing face: "+str(face))
for path in sorted(notices|{"ATTRIBUTION.md"}):
    (dest/path).parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(root/path,dest/path)
print(len(faces),"faces,",len(notices),"licences",pin)
