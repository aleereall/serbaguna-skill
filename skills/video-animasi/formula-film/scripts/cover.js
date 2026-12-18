// Eval-file for record.mjs to capture a cover still (both labels half-peeled, captions & readout hidden).
// Usage: node scripts/record.mjs --project . --stills 1.8 --dir out --name cover --eval-file scripts/cover.js
(() => {
  const ids = (window.__fr && Array.isArray(window.__fr.names) && window.__fr.names.length)
    ? window.__fr.names
    : [...document.querySelectorAll("[data-rip-back]")].map((el) => el.getAttribute("data-rip-back")).filter(Boolean);
  for (const id of ids) window.__fr.setRip(id, 0.55);
  const cap = document.querySelector("[data-caption]");
  if (cap) cap.style.display = "none";
  const ro = document.querySelector(".film-readout");
  if (ro) ro.style.opacity = "0";
  return ids.length ? `cover ok (${ids.join(", ")})` : "cover ok (no ids found)";
})()
