/* 1. theme: remember the choice; the button has id="themeBtn" */
(function(){
  const r=document.documentElement;
  try{ const t=localStorage.getItem("cellbio_theme"); if(t) r.dataset.theme=t; }catch(e){}
  function wire(){
    const b=document.getElementById("themeBtn"); if(!b) return;
    b.addEventListener("click",()=>{
      const dark = r.dataset.theme ? r.dataset.theme==="dark" : matchMedia("(prefers-color-scheme: dark)").matches;
      r.dataset.theme = dark ? "light" : "dark";
      try{ localStorage.setItem("cellbio_theme", r.dataset.theme); }catch(e){}
    });
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",wire); else wire();
})();

/* 4. printing: open all answers, close them again afterwards */
(function(){
  let opened=[];
  addEventListener("beforeprint",()=>{opened=[...document.querySelectorAll("details:not([open])")];opened.forEach(d=>d.open=true);});
  addEventListener("afterprint",()=>{opened.forEach(d=>d.open=false);opened=[];});
})();

/* practice questions inside the guide chapters: pick an option → right / wrong; wrong ones can be retried */
document.addEventListener("click",e=>{
  const b=e.target.closest(".pq .xo"); if(!b) return;
  const q=b.closest(".pq"); if(q.classList.contains("solved")) return;
  const fb=q.querySelector(".pq-fb");
  if(+b.dataset.i===+q.dataset.a){
    b.classList.add("right"); q.classList.add("solved");
    fb.className="pq-fb ok"; fb.textContent="נכון! ✓ כדאי לקרוא את הפתרון גם כשצודקים.";
  }else{
    b.classList.add("wrong");
    fb.className="pq-fb bad"; fb.textContent="לא נכון – נסו שוב, או פתחו את הפתרון.";
  }
});

/* last exam score on the exams page */
document.querySelectorAll(".xcard").forEach(c=>{try{const r=JSON.parse(localStorage.getItem("cellbio_exam_"+c.dataset.exam)||"null");
  if(r&&r.score!=null) c.querySelector(".xlast").textContent="ניסיון אחרון: "+r.score+" מתוך "+r.total;}catch(e){}});
/* arrows at the ends of the top bar when it is wider than the screen */
(function(){
  const bar=document.querySelector(".topbar"), box=bar&&bar.querySelector(".in");
  if(!box) return;
  const mk=(side,label,path)=>{ const b=document.createElement("button"); b.type="button"; b.className="navarr"; b.hidden=true; b.setAttribute("aria-label",label); b.title=label;
    b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+path+'"/></svg>';
    b.onclick=()=>box.scrollBy({left:side*box.clientWidth*.7,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"}); return b; };
  const R=mk(1,"הפריטים הקודמים בתפריט","M9 5l7 7-7 7"), L=mk(-1,"עוד פריטים בתפריט","M15 5l-7 7 7 7");
  box.before(R); box.after(L);
  const ends=()=>{ const x=Math.abs(box.scrollLeft), max=box.scrollWidth-box.clientWidth; R.disabled=x<3; L.disabled=x>max-3; };
  const fit=()=>{ const x=box.scrollLeft; R.hidden=L.hidden=true; const over=box.scrollWidth>box.clientWidth+2; R.hidden=L.hidden=!over; bar.classList.toggle("arrows",over); box.scrollLeft=x; ends(); };
  box.addEventListener("scroll",ends,{passive:true}); addEventListener("resize",fit); addEventListener("load",fit); document.fonts?.ready.then(fit); fit();
})();
/* keep the current chapter visible in the top bar */
document.querySelector(".topbar .on")?.scrollIntoView({inline:"center",block:"nearest"});
/* wide figures on a phone: when the process in the picture starts on the left (label "1."), show that side first */
(function(){
  const go=()=>document.querySelectorAll("figure:not(.xfig)").forEach(f=>{
    if(f.scrollWidth<=f.clientWidth+2) return;
    const s=f.querySelector("svg"), t=[...f.querySelectorAll("text")].find(x=>/^\s*1\./.test(x.textContent)); if(!s||!t) return;
    const a=s.getBoundingClientRect(), b=t.getBoundingClientRect();
    if(b.left+b.width/2<a.left+a.width*.4){ f.classList.add("ltr-first"); f.scrollLeft=-f.scrollWidth; }
  });
  if(document.readyState==="complete") go(); else addEventListener("load",go);
})();
