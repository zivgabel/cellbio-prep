/* Terms (.gl): a preview on hover, focus or touch. A click opens the glossary page (new tab). Also the search box of that page. */
(function () {
  var G = window.GLOSS || {}, pop = document.createElement('div'), cur = null, tm, touch = false;
  pop.id = 'gl-pop'; pop.hidden = true; pop.setAttribute('role', 'tooltip'); document.body.appendChild(pop);
  var here = /glossary(\.html)?$/.test(location.pathname);
  function hide() { clearTimeout(tm); if (cur) { cur.classList.remove('on'); cur.removeAttribute('aria-describedby'); } cur = null; pop.hidden = true; }
  function show(a) {
    var g = G[a.getAttribute('data-g')]; if (!g) return;
    if (cur === a && !pop.hidden) return;
    hide(); cur = a; a.classList.add('on'); a.setAttribute('aria-describedby', 'gl-pop');
    var rs = a.getClientRects(); fill(g, a.getAttribute('data-g'), rs[0] || a.getBoundingClientRect());
  }
  function fill(g, id, r) {
    pop.innerHTML = '<h4>' + g.t + '</h4><span class="en" dir="ltr" lang="en">' + g.e + '</span>' + g.f + g.d +
      '<a class="go" href="' + (here ? '' : 'glossary.html') + '#' + id + '"' + (here ? '' : ' target="_blank" rel="noopener"') + '>להסבר המלא ←</a>';
    pop.hidden = false;
    var w = pop.offsetWidth, h = pop.offsetHeight, vw = document.documentElement.clientWidth;
    pop.style.left = (Math.min(Math.max(r.left + r.width / 2 - w / 2, 12), vw - w - 12) + scrollX) + 'px';
    var above = r.top - h - 8, below = r.bottom + 8; // above the word if it fits under the top bar, otherwise on the roomier side
    var top = above >= 56 || (below + h > innerHeight && r.top > innerHeight - r.bottom) ? above : below;
    pop.style.top = (top + scrollY) + 'px';
  }
  window.showTerm = function (id, r) { if (G[id]) { hide(); fill(G[id], id, r); } }; // used by notes.js for a marked word
  function term(e) { return e.target.closest ? e.target.closest('.gl') : null; }
  function selecting() { var s = getSelection(); return s && !s.isCollapsed; }
  document.addEventListener('pointerover', function (e) {
    if (e.pointerType === 'touch') return;
    var a = term(e);
    if (a) { clearTimeout(tm); if (a !== cur && !e.buttons) tm = setTimeout(function () { if (!selecting()) show(a); }, 220); }
    else if (pop.contains(e.target)) clearTimeout(tm);
    else { clearTimeout(tm); if (cur) tm = setTimeout(hide, 260); }
  });
  document.addEventListener('pointerdown', function (e) { touch = e.pointerType === 'touch'; if (!pop.contains(e.target) && !term(e)) hide(); }, true);
  // Browsers do not start a text selection on a link. Without its href, between press and release, a term is ordinary text,
  // so marking text for a personal note can begin on it. The href is back before the click, so a plain click still works.
  var held = null, href, px, py, moved = false;
  function release() { if (held) held.setAttribute('href', href); held = null; }
  document.addEventListener('pointerdown', function (e) {
    release(); moved = false; px = e.clientX; py = e.clientY;
    var a = term(e);
    if (a && a.hasAttribute('href') && e.button === 0 && !e.ctrlKey && !e.metaKey && !e.shiftKey && !a.closest('svg')) { held = a; href = a.getAttribute('href'); a.removeAttribute('href'); }
  }, true);
  document.addEventListener('pointerup', function (e) { moved = Math.abs(e.clientX - px) + Math.abs(e.clientY - py) > 6; release(); }, true);
  document.addEventListener('pointercancel', release, true); addEventListener('blur', release);
  document.addEventListener('focusin', function (e) { var a = term(e); if (a && a.matches(':focus-visible')) show(a); else if (!pop.contains(e.target)) hide(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
  document.addEventListener('click', function (e) {
    var a = term(e);
    if (!a) { if (pop.contains(e.target)) setTimeout(hide, 0); return; }
    if (a.closest('button, summary')) { hide(); return; }                       // the button does its own job
    if (a.closest('.un') || a.querySelector('.un')) { e.preventDefault(); hide(); return; } // a personal note is shown instead
    if (selecting() || (moved && !touch)) { e.preventDefault(); return; }
    if (touch && cur !== a) { e.preventDefault(); show(a); }                    // first touch: preview, second: the page
    else setTimeout(hide, 0);
  });

  var q = document.getElementById('gq'); if (!q) return;
  var n = document.getElementById('gn'), cards = [].slice.call(document.querySelectorAll('.gcard'));
  function find() {
    var v = q.value.trim().toLowerCase(), k = 0;
    cards.forEach(function (c) { var ok = !v || (c.querySelector('h3').textContent + ' ' + c.dataset.al).toLowerCase().indexOf(v) >= 0; c.dataset.ok = ok ? 1 : ''; if (ok) k++; });
    var byName = k; // nothing in the titles: look in the explanations too
    if (v && !k) cards.forEach(function (c) { var ok = c.textContent.toLowerCase().indexOf(v) >= 0; c.dataset.ok = ok ? 1 : ''; if (ok) k++; });
    cards.forEach(function (c) { c.hidden = !c.dataset.ok; });
    document.querySelectorAll('.gsec').forEach(function (s) { s.hidden = !s.querySelector('.gcard:not([hidden])'); });
    n.textContent = !v ? '' : !k ? 'לא נמצא' : (k === 1 ? 'מושג אחד' : k + ' מושגים') + (byName ? '' : ' (בתוך ההסברים)');
  }
  q.addEventListener('input', find);
  addEventListener('hashchange', function () { if (q.value && location.hash.length > 1 && document.querySelector(location.hash + '[hidden]')) { q.value = ''; find(); document.querySelector(location.hash).scrollIntoView(); } });
})();
