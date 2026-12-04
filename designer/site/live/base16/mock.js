// The mock pages: wide frames are scaled to the width of the page; the stage's light/dark and colour pass into the frames; the tabs of page C.
const R = document.documentElement;
function sync() {
  for (const f of document.querySelectorAll('iframe')) {
    try {
      const r = f.contentDocument.documentElement;
      for (const a of ['data-scheme', 'data-theme']) { const v = R.getAttribute(a); v ? r.setAttribute(a, v) : r.removeAttribute(a); }
      const c = R.style.getPropertyValue('--accent-color'); c ? r.style.setProperty('--accent-color', c) : r.style.removeProperty('--accent-color');
    } catch (e) {}
  }
}
function fit() {
  for (const b of document.querySelectorAll('.fb.wide')) {
    if (b.closest('[hidden]')) continue;
    const w = +b.dataset.w, h = +b.dataset.h, box = b.querySelector('.fw'), f = b.querySelector('iframe');
    const s = Math.max(0.4, Math.min(1, b.clientWidth / w));
    f.style.transform = 'scale(' + s + ')';
    box.style.height = Math.round(h * s) + 'px';
    f.style.marginRight = Math.round(w * (s - 1)) + 'px';
  }
}
new MutationObserver(sync).observe(R, { attributes: true });
for (const f of document.querySelectorAll('iframe')) f.addEventListener('load', sync);
addEventListener('resize', fit);
addEventListener('load', () => { fit(); sync(); });
for (const t of document.querySelectorAll('.tabs [data-tab]')) t.addEventListener('click', () => {
  for (const b of document.querySelectorAll('.tabs [data-tab]')) b.setAttribute('aria-selected', String(b === t));
  for (const p of document.querySelectorAll('.tabpane')) p.hidden = p.dataset.pane !== t.dataset.tab;
  fit(); sync();
});
