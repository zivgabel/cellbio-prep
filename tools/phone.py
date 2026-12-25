"""phone view (390px, via iframe) of a docs page, light and dark:  python tools/phone.py page.html out.png [anchor-y]"""
import os, subprocess, sys, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, "docs")
page, out = sys.argv[1], os.path.abspath(sys.argv[2]); y = int(sys.argv[3]) if len(sys.argv) > 3 else 0
t = os.path.join(D, "_phone_" + page)
js = f"""onload=()=>{{let r=[];document.querySelectorAll('iframe').forEach((f,i)=>{{let d=f.contentDocument,e=d.documentElement;if(i>2)e.dataset.theme='dark';
r.push(e.scrollWidth);f.style.marginTop='-'+({y}+(i%3)*1900)+'px'}});document.title=r.join()}}"""
fr = "".join(f'<div style="width:390px;height:1900px;overflow:hidden"><iframe src="{page}" style="width:390px;height:60000px;border:0"></iframe></div>' for i in range(6))
open(t, "w", encoding="utf-8").write(f'<!doctype html><title>x</title><body style="margin:0;display:flex;gap:10px;background:#888">{fr}<script>{js}</script>')
c = [r"C:\Program Files\Google\Chrome\Application\chrome.exe", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--user-data-dir=" + tempfile.mkdtemp(), "--virtual-time-budget=6000", "--window-size=2400,1900"]
u = "file:///" + t.replace(os.sep, "/")
subprocess.run(c + ["--screenshot=" + out, u], capture_output=True)
d = subprocess.run(c + ["--dump-dom", u], capture_output=True).stdout.decode("utf-8", "replace")
print(page, "scrollWidth", d[d.find("<title>") + 7:d.find("</title>")]); os.remove(t)
