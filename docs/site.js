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
/* keep the current chapter visible in the top bar */
document.querySelector(".topbar .on")?.scrollIntoView({inline:"center",block:"nearest"});
