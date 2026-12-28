/* memory games: pairs, flash cards, sorting, ordering. Content: memory-data.js (built from src/memory.txt). Progress: localStorage only. */
(function(){
  const D=window.MEMORY, $=i=>document.getElementById(i), play=$("mPlay"); if(!D||!play) return;
  const KEY="cellbio_mem", KNOWN=2, isCh=d=>d.id.startsWith("ch");
  let S={k:{},n:{}}; try{ const o=JSON.parse(localStorage.getItem(KEY)||"null"); if(o&&o.k) S={k:o.k,n:o.n||{},deck:o.deck,mode:o.mode,open:o.open,rev:o.rev}; }catch(e){}
  const save=()=>{ try{ localStorage.setItem(KEY,JSON.stringify(S)); }catch(e){} };
  D.forEach(d=>d.pairs=d.pairs.map(p=>({a:p[0],b:p[1],h:p[2],k:d.id+":"+p[3]})));
  /* "everything" = the chapters only; the three cross-course decks repeat facts from them */
  const ALL={id:"all",name:"כל הפרקים",sub:"הכול מעורבב",pairs:[],sort:[],order:[]};
  D.filter(isCh).forEach(d=>["pairs","sort","order"].forEach(x=>ALL[x].push(...d[x])));
  const DECKS=[...D.filter(isCh),...D.filter(d=>!isCh(d)),ALL];
  const MODES=[["pairs","זוגות","משחק זיכרון"],["cards","כרטיסיות","ידעתי או לא"],["sort","מיון","מה שייך לאן"],["order","סדר","שלבים לפי הסדר"]];
  if(!DECKS.some(d=>d.id===S.deck)) S.deck=DECKS[0].id;
  if(!MODES.some(m=>m[0]===S.mode)) S.mode="pairs";
  const want=new URLSearchParams(location.search).get("deck"); if(DECKS.some(d=>d.id===want)) S.deck=want;
  const deck=()=>DECKS.find(d=>d.id===S.deck), lvl=p=>S.k[p.k]||0, known=d=>d.pairs.filter(p=>lvl(p)>=KNOWN).length;
  const mix=a=>{ a=[...a]; for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; };
  const weakest=(d,n)=>mix(d.pairs).sort((x,y)=>lvl(x)-lvl(y)).slice(0,n);
  const mark=(p,ok)=>{ S.k[p.k]=ok?Math.min(3,lvl(p)+1):0; save(); };
  const el=(t,c,h)=>{ const e=document.createElement(t); if(c) e.className=c; if(h!=null) e.innerHTML=h; if(t==="button") e.type="button"; return e; };
  const btn=(c,h,f)=>{ const b=el("button",c,h); b.onclick=f; return b; };
  let run=0;   /* a new round cancels the timers of the previous one */
  const later=(f,ms)=>{ const r=run; setTimeout(()=>{ if(r===run) f(); },ms); };

  function menus(){
    const a=$("mDecks"), b=$("mModes"); a.textContent=b.textContent="";
    DECKS.forEach(d=>{ const k=known(d), n=d.pairs.length, x=btn("mdeck",`<b>${d.name}</b><small>${k} מתוך ${n} יושבים</small><span class="mbar"><i style="width:${100*k/n}%"></i></span>`,()=>{ S.deck=d.id; start(true); });
      x.dataset.id=d.id; x.setAttribute("aria-pressed",d.id===S.deck); a.append(x); });
    MODES.forEach(m=>{ const x=btn("mmode",`<b>${m[1]}</b><small>${m[2]}</small>`,()=>{ S.mode=m[0]; start(true); });
      x.dataset.id=m[0]; x.setAttribute("aria-pressed",m[0]===S.mode); x.disabled=!has(m[0]); b.append(x); });
  }
  const has=m=>m==="sort"||m==="order"?deck()[m].length>0:true;
  function start(go){
    run++; if(!has(S.mode)) S.mode="pairs"; save();
    const f=document.activeElement, inMenu=f&&f.closest&&f.closest("#mDecks,#mModes"), fid=inMenu&&[inMenu.id,f.dataset.id];
    menus(); play.textContent="";
    play.append(el("p","mfrom",isCh(deck())?`קודם קוראים, ואז משחקים: כל מה שנשאל כאן כתוב ב<a href="${S.deck}.html">פרק "${deck().name}"</a>.`:"כאן מעורבבים כל הפרקים. כדאי לשחק אחרי שקראתם את כולם."));
    ({pairs,cards,sort,order})[S.mode]();
    if(fid){ const b=[...$(fid[0]).children].find(x=>x.dataset.id===fid[1]); if(b) b.focus({preventScroll:true}); }
    if(go) play.scrollIntoView({block:"start",behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"});
  }
  function head(title,extra){ const h=el("div","mhead"), c=el("span","mcount"); h.append(el("h2","",title),c); if(extra) h.append(extra); play.append(h); return c; }
  function sayBox(t){ const s=el("div","msay",t||""); s.setAttribute("role","status"); play.append(s); return (h,c)=>{ s.className="msay "+(c||""); s.innerHTML=h; }; }
  const fact=p=>`<b>${p.a}</b>: ${p.b}${p.h?`<span class="hook">💡 ${p.h}</span>`:""}`;
  function end(title,text,list,again){
    menus(); const e=el("div","mend",`<h3>${title}</h3><p>${text}</p>`), r=el("div","mrow");
    const nx=btn("mbtn main",again||"סיבוב נוסף",()=>start(true)); r.append(nx); e.append(r);
    if(list&&list.length){ e.append(el("p","","<b>לחזור על אלה:</b>")); const u=el("ul","mrev"); list.forEach(p=>u.append(el("li","",fact(p)))); e.append(u); }
    play.append(e); nx.focus({preventScroll:true});
  }

  function pairs(){
    /* two pairs with the same term or fact never meet in one round */
    const d=deck(), ps=[]; for(const p of weakest(d,d.pairs.length)){ if(ps.length===6) break; if(!ps.some(q=>q.a===p.a||q.b===p.b)) ps.push(p); }
    const open=!!S.open, tg=btn("mbtn small",open?"להפוך את הקלפים":"לגלות את הקלפים",()=>{ S.open=!open; start(); });
    const c=head(`${d.name}: מצאו את הזוגות`,tg), g=el("div","mgrid"); play.append(g);
    const say=sayBox(open?"לחצו על מושג, ואז על ההסבר שמתאים לו.":"הופכים מושג אחד והסבר אחד. קשה מדי? אפשר לגלות את כל הקלפים.");
    let sel=null, left=ps.length, tries=0, lock=false; const missed=new Set(), cnt=()=>c.textContent=`${ps.length-left} מתוך ${ps.length} · ${tries} ניסיונות`; cnt();
    const cards=mix(ps.flatMap(p=>[{p,t:1},{p,t:0}]));
    const show=(x,up)=>{ x.e.className="mcard "+(x.t?"term":"fact")+(open?"":up?" up":" down"); if(up||open){ x.e.innerHTML=`<span>${x.t?x.p.a:x.p.b}</span>`; x.e.removeAttribute("aria-label"); } else { x.e.textContent=x.t?"מושג":"הסבר"; x.e.setAttribute("aria-label",(x.t?"מושג":"הסבר")+", קלף הפוך "+(cards.indexOf(x)+1)); } };
    cards.forEach(x=>{ x.e=btn("mcard","",()=>tap(x)); show(x,false); g.append(x.e); });
    function tap(x){
      if(lock||x.done||x===sel) return;
      if(sel&&sel.t===x.t){ if(!open) show(sel,false); sel.e.classList.remove("pick"); sel=null; }
      if(!open) show(x,true); x.e.classList.add("pick");
      if(!sel){ sel=x; return; }
      const y=sel; sel=null; tries++;
      if(x.p===y.p){
        [x,y].forEach(z=>{ z.done=true; z.e.classList.remove("pick"); z.e.classList.add("ok"); z.e.setAttribute("aria-disabled","true"); }); left--; if(!missed.has(x.p)) mark(x.p,true);
        say("✓ "+fact(x.p),"ok"); cnt(); if(!left) later(()=>end("כל הזוגות נמצאו!",`${tries} ניסיונות ל-${ps.length} זוגות.`,[...missed]),500);
      }else{
        cnt(); lock=true; [x,y].forEach(z=>{ z.e.classList.remove("pick"); z.e.classList.add("no"); });
        /* with hidden cards a miss is usually luck, not a gap in knowledge, so only open cards count it */
        if(open){ [x.p,y.p].forEach(p=>{ missed.add(p); mark(p,false); }); }
        say("לא זוג. נסו שוב.","bad");
        later(()=>{ [x,y].forEach(z=>{ z.e.classList.remove("no"); if(!open) show(z,false); }); lock=false; },open?500:1300);
      }
    }
  }

  function cards(){
    const d=deck(), q=weakest(d,12), n=q.length, missed=new Set(); let done=0;
    const tg=btn("mbtn small",S.rev?"להתחיל מהמושג":"להתחיל מההסבר",()=>{ S.rev=!S.rev; start(); });
    const c=head(`${d.name}: כרטיסיות`,tg), box=el("div"); play.append(box);
    (function next(){
      c.textContent=`${done} מתוך ${n}`; box.textContent="";
      if(!q.length){ box.remove(); return end("סיימתן את החבילה!",`${n-missed.size} מתוך ${n} ידעתן מיד.`,[...missed]); }
      const p=q[0], [f,b]=S.rev?[p.b,p.a]:[p.a,p.b], r=el("div","mrow");
      const card=btn("mflash",`<span>${f}</span><span class="tap">אומרים את התשובה בלב, ואז לוחצים</span>`,()=>{
        if(r.childElementCount) return;
        card.innerHTML=`<span>${f}</span><span class="bk">${b}</span>${p.h?`<span class="hook">💡 ${p.h}</span>`:""}`;
        const y=btn("mbtn yes","ידעתי ✓",()=>{ q.shift(); done++; if(!missed.has(p)) mark(p,true); next(); });
        r.append(y,btn("mbtn nay","עוד לא",()=>{ q.shift(); missed.add(p); mark(p,false); q.splice(Math.min(3,q.length),0,p); next(); })); y.focus({preventScroll:true});
      });
      box.append(card,r); if(done||missed.size) card.focus({preventScroll:true});
    })();
  }

  /* next sort / order exercise of the deck: they take turns, the turn is remembered */
  function turn(m){ const l=deck()[m], k=S.deck+":"+m, i=(S.n[k]||0)%l.length; S.n[k]=i+1; save(); return l[i]; }
  const more=m=>deck()[m].length>1?"לתרגיל הבא":"עוד פעם";

  function sort(){
    const x=turn("sort"), q=mix(x.i), n=q.length; let done=0, first=0; const seen=new Set();
    const c=head(x.t), big=el("div","mbig"), r=el("div","mrow"); play.append(big,r); const say=sayBox("לחצו על הקבוצה המתאימה."); big.setAttribute("aria-live","polite");
    x.b.forEach((b,i)=>r.append(btn("mbtn",b,()=>{
      const it=q.shift(); if(!it) return;
      if(i===it[1]){ done++; if(!seen.has(it)) first++; say(`✓ ${it[0]} ← <b>${b}</b>`,"ok"); }
      else{ seen.add(it); q.splice(Math.min(3,q.length),0,it); say(`${it[0]} שייך ל: <b>${x.b[it[1]]}</b>. זה יחזור עוד מעט.`,"bad"); }
      next();
    })));
    function next(){ c.textContent=`${done} מתוך ${n}`; if(q.length) big.innerHTML=q[0][0]; else{ big.remove(); r.remove(); end("הכול במקום!",`${first} מתוך ${n} נכון בניסיון הראשון.`,null,more("sort")); } }
    next();
  }

  function order(){
    const x=turn("order"), n=x.s.length; let at=0, slips=0; const c=head(x.t), ol=el("ol","mdone"), box=el("div","mlist"); play.append(ol,box); const say=sayBox("לחצו על השלב הראשון, ואז על הבא אחריו.");
    const cnt=()=>c.textContent=`${at} מתוך ${n}`; cnt();
    let m=mix(x.s.map((s,i)=>[s,i])); if(m.every((s,i)=>s[1]===i)) m.reverse();
    m.forEach(([s,i])=>{ const b=btn("mitem",s,()=>{
      if(i===at){ at++; ol.append(el("li","",s)); const nx=b.nextElementSibling||b.previousElementSibling; b.remove(); if(nx) nx.focus({preventScroll:true}); say("✓ נכון. מה עכשיו?","ok"); cnt();
        if(at===n){ say("✓ זה הסדר המלא.","ok"); end("מסודר!",slips?`${slips} טעויות בדרך. כדאי לעבור שוב על הסדר שלמעלה.`:"בלי אף טעות.",null,more("order")); } }
      else{ slips++; b.classList.remove("no"); void b.offsetWidth; b.classList.add("no"); later(()=>b.classList.remove("no"),600); say("עוד לא. יש שלב שבא לפניו.","bad"); }
    }); box.append(b); });
  }

  /* two taps, no dialog */
  let armed=0; const rb=$("mReset"); rb.onclick=()=>{ if(!armed){ armed=setTimeout(()=>{ armed=0; rb.textContent="איפוס ההתקדמות"; },4000); rb.textContent="למחוק הכול? לחיצה נוספת מאשרת"; return; }
    clearTimeout(armed); armed=0; rb.textContent="איפוס ההתקדמות"; S.k={}; S.n={}; start(); };
  start();
})();
