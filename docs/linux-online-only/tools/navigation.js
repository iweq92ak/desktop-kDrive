"use strict";
const byId = id => document.getElementById(id);
const sidebar = byId("sidebar");
const menuButton = byId("menu");
const search = sidebar.querySelector("input");
const pairs = Array.from(sidebar.querySelectorAll("a[data-page]"), a => {
  const page = byId(a.dataset.page);
  return {a, page, words: (a.textContent + " " + page.textContent).toLowerCase()};
});
const groups = Array.from(sidebar.querySelectorAll(".group"));
function toggle(open) {
  sidebar.classList.toggle("open", open);
  menuButton.setAttribute("aria-expanded", String(open));
}
function filter() {
  const terms = search.value.toLowerCase().trim().split(/\s+/);
  for (const {a, words} of pairs) a.hidden = !terms.every(t => words.includes(t));
  for (const group of groups) {
    let next = group.nextElementSibling;
    while (next && next.matches("a") && next.hidden) next = next.nextElementSibling;
    group.hidden = !next || !next.matches("a");
  }
  byId("noresults").hidden = pairs.some(({a}) => !a.hidden);
}
search.addEventListener("input", filter);
search.addEventListener("keydown", event => {
  if (event.key !== "Enter") return;
  const code = search.value.trim().toUpperCase();
  const hit = pairs.find(({a}) => !a.hidden);
  if (/^(?:[FQT]\d{2}|E\d|ADR-\d{3})$/.test(code) && byId(code)) {
    location.hash = code;
    toggle(false);
  } else if (hit) hit.a.click();
});
menuButton.onclick = () => toggle(!sidebar.classList.contains("open"));
sidebar.addEventListener("click", event => { if (event.target.closest("a")) toggle(false); });
byId("print").onclick = () => window.print();
const zoom = byId("zoom");
byId("close").onclick = () => zoom.close();
zoom.addEventListener("click", event => { if (event.target === zoom) zoom.close(); });
document.addEventListener("keydown", event => {
  if (zoom.open) return;
  if (event.key === "Escape") { search.value = ""; filter(); toggle(false); }
  if (event.key === "/" && document.activeElement !== search && !event.ctrlKey && !event.metaKey) {
    event.preventDefault();
    toggle(true);
    search.focus();
  }
});
for (const image of document.querySelectorAll("figure img")) {
  image.tabIndex = 0;
  image.setAttribute("role", "button");
  image.setAttribute("aria-haspopup", "dialog");
  image.onclick = () => {
    const target = zoom.querySelector("img");
    target.src = image.src;
    target.alt = image.alt;
    zoom.setAttribute("aria-label", image.alt);
    zoom.showModal();
  };
  image.onkeydown = event => {
    if (event.key === "Enter" || event.key === " ") { event.preventDefault(); image.click(); }
  };
}
let current = null, scheduled = false;
function update() {
  scheduled = false;
  const active = pairs.filter(p => p.page.getBoundingClientRect().top < 135).pop() || pairs[0];
  if (current === active.a) return;
  if (current) current.removeAttribute("aria-current");
  current = active.a;
  current.setAttribute("aria-current", "location");
  if (search.value || !sidebar.clientHeight) return;
  const delta = current.getBoundingClientRect().top - sidebar.getBoundingClientRect().top;
  if (delta < 60 || delta > sidebar.clientHeight - 42) sidebar.scrollTop += delta - sidebar.clientHeight * 0.4;
}
window.addEventListener("scroll", () => {
  if (!scheduled) { scheduled = true; requestAnimationFrame(update); }
}, {passive: true});
update();

// Present the same Markdown example as a selectable sequence. Print uses the source table.
for (const original of document.querySelectorAll("[data-steps]")) {
  const names = Array.from(original.querySelectorAll("th"), cell => cell.textContent);
  const items = Array.from(original.querySelectorAll("tbody tr"),
    row => Array.from(row.cells, cell => cell.textContent));
  if (!items.length || items.some(row => row.length !== names.length)) continue;
  const panel = document.createElement("section");
  panel.className = "steps";
  const controls = panel.appendChild(document.createElement("div"));
  const details = panel.appendChild(document.createElement("dl"));
  details.setAttribute("aria-live", "polite");
  const buttons = items.map((row, i) => {
    const button = controls.appendChild(document.createElement("button"));
    button.textContent = (i + 1) + " · " + row[0];
    button.onclick = () => {
      buttons.forEach(b => b.setAttribute("aria-pressed", String(b === button)));
      details.replaceChildren();
      row.slice(1).forEach((value, j) => {
        const pair = details.appendChild(document.createElement("div"));
        pair.appendChild(document.createElement("dt")).textContent = names[j + 1];
        pair.appendChild(document.createElement("dd")).textContent = value;
      });
    };
    return button;
  });
  buttons[Math.min(2, buttons.length - 1)].click();
  original.before(panel);
  original.classList.add("enhanced");
}
