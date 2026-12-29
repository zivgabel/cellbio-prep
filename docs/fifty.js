/* exam-60.html: remember the first answer to every question, count, and show only the mistakes */
(function(){
  const main=document.getElementById("fifty"); if(!main) return;
  const KEY="cellbio_fifty", qs=[...main.querySelectorAll(".pq")], cnt=document.querySelector(".fcount"), only=document.querySelector('[data-f="wrong"]');
  let st={}; try{ st=JSON.parse(localStorage.getItem(KEY)||"{}")||{}; }catch(e){}
  const save=()=>{ try{ localStorage.setItem(KEY,JSON.stringify(st)); }catch(e){} };
  const id=q=>{ let h=0; for(const c of q.querySelector(".xstem").textContent) h=(h*31+c.charCodeAt(0))|0; return "k"+h; };
  const ids=new Map(qs.map(q=>[q,id(q)]));
  function count(){
    const a=qs.map(q=>st[ids.get(q)]).filter(Boolean), ok=a.filter(x=>x.first).length;
    cnt.textContent="נפתרו "+a.filter(x=>x.done).length+" מתוך "+qs.length+". נכון בניסיון ראשון: "+ok+".";
  }
  function filter(){
    const on=only.getAttribute("aria-pressed")==="true"; let n=0;
    qs.forEach(q=>{ const s=st[ids.get(q)], show=!on||(s&&!s.first); q.hidden=!show; n+=show; });
    let m=main.querySelector(".fnone"); if(!m){ m=document.createElement("p"); m.className="fnone"; m.textContent="אין כאן שאלות שטעיתן בהן."; main.prepend(m); }
    m.hidden=n>0;
  }
  qs.forEach(q=>{ const s=st[ids.get(q)]; if(s&&s.done){ q.querySelector('.xo[data-i="'+q.dataset.a+'"]').classList.add("right"); q.classList.add("solved");
    const f=q.querySelector(".pq-fb"); f.className="pq-fb "+(s.first?"ok":"bad"); f.textContent=s.first?"נפתרה נכון בניסיון ראשון ✓":"נפתרה, אחרי טעות. כדאי לחזור עליה."; } });
  main.addEventListener("click",e=>{
    const b=e.target.closest(".xo"); if(!b) return;
    const q=b.closest(".pq"), k=ids.get(q), ok=b.dataset.i===q.dataset.a; if(st[k]&&st[k].done) return;
    if(!st[k]) st[k]={first:ok}; if(ok) st[k].done=true; save(); count();
  });
  document.querySelector(".fbar").addEventListener("click",e=>{
    const f=e.target.dataset.f;
    if(f==="next"){ only.setAttribute("aria-pressed","false"); filter(); const q=qs.find(q=>!(st[ids.get(q)]||{}).done); if(q) q.scrollIntoView({block:"start"}); }
    if(f==="wrong"){ only.setAttribute("aria-pressed",String(only.getAttribute("aria-pressed")!=="true")); filter(); }
    if(f==="reset"){ st={}; save(); only.setAttribute("aria-pressed","false"); filter(); count();
      qs.forEach(q=>{ q.classList.remove("solved"); q.querySelectorAll(".xo").forEach(x=>x.classList.remove("right","wrong")); const m=q.querySelector(".pq-fb"); m.className="pq-fb"; m.textContent=""; q.querySelector("details").open=false; }); }
  });
  count();
})();
