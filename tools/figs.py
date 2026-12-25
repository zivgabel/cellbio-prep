"""Contact sheet of all figures of one page:  figs.py ch03.html out.png [columns width row-height first last]   (for visual checks)"""
import re, sys, io, os, subprocess, tempfile
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"docs").replace("\\","/")
s=io.open(R+"/"+sys.argv[1],encoding="utf-8").read()
part=re.search(r'<body data-part="(\w+)"',s).group(1); defs=re.search(r'<svg width="0".*?</svg>',s,re.S).group(0)
f=re.findall(r'<figure[^>]*>(<svg (?:class="r3" )?viewBox.*?</svg>)',s,re.S)
C,W,RH,A,B=[int(x) for x in sys.argv[3:8]] if len(sys.argv)>7 else (2,1500,345,0,999); f=f[A:B]
h=f'<!doctype html><html lang=he dir=rtl><meta charset=utf-8><base href="file:///{R}/"><link rel=stylesheet href="file:///{R}/site.css"><link rel=stylesheet href="file:///{R}/exam.css"><link rel=stylesheet href="file:///{R}/bio.css"><link rel=stylesheet href="file:///{R}/glossary.css"><body data-part={part} style="display:grid;grid-template-columns:repeat({C},minmax(0,1fr));gap:6px;align-content:start">{defs}'+"".join(f'<figure style="margin:0;padding:2px;overflow:hidden" class=xfig>{x}</figure>' for x in f)
t=os.path.join(tempfile.gettempdir(),"cbfigs_"+sys.argv[1][:-5]); os.makedirs(t,exist_ok=True); io.open(t+"/f.html","w",encoding="utf-8").write(h)
subprocess.run([r"C:\Program Files\Google\Chrome\Application\chrome.exe","--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files","--user-data-dir="+t+"\\prof",f"--window-size={W},{(len(f)+C-1)//C*RH+20}","--screenshot="+os.path.abspath(sys.argv[2]),"file:///"+t.replace("\\","/")+"/f.html"],capture_output=True)
print(len(f),"figures")
