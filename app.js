// Radici: tutto nel browser. FSRS (ts-fsrs) decide le scadenze, i progressi stanno in localStorage (+ backup esportabile).
import { fsrs, generatorParameters, createEmptyCard } from "https://cdn.jsdelivr.net/npm/ts-fsrs@6.0.0/+esm";
import { load as parseYaml } from "https://cdn.jsdelivr.net/npm/js-yaml@4.1.0/+esm";

const CONTENT = ["meccanica-classica.yaml", "analisi-complessa.yaml", "geometria-differenziale.yaml", "algebra-lineare.yaml", "meccanica-quantistica.yaml", "gruppi.yaml", "probabilita.yaml", "meccanica-statistica.yaml", "equazioni-differenziali.yaml", "elettromagnetismo.yaml", "relativita-generale.yaml", "fibrati-gauge.yaml", "qft.yaml", "topologia.yaml", "materia-condensata.yaml", "informazione.yaml", "machine-learning.yaml", "sistemi-dinamici.yaml", "finanza.yaml", "giochi-economia.yaml", "logica.yaml", "cft-stringhe.yaml", "ricerca-schuller.yaml"];  // un file per campo, in content/<lingua>/
const STORE = "radici-state";

// Lingue: le carte stanno in content/<lingua>/ con gli stessi id (l'italiano è la fonte), i testi dell'interfaccia qui.
// Lingua nuova: copiare content/it/ in content/<xx>/ tradotto e aggiungere qui un blocco <xx> (check.py controlla le carte).
const T = {
  it: {
    name: "Italiano", loading: "Caricamento…", session: "Sessione", catalog: "Catalogo",
    export: "Esporta", exportTitle: "Scarica un file con tutti i progressi", import: "Importa", importTitle: "Ripristina i progressi da un file",
    light: "☀ Chiaro", dark: "☾ Scuro",
    stats: (q, s, n, m) => `oggi: ${q} da fare · viste ${s}/${n} · consolidate ${m}`,
    backup: (d) => ` · backup: ${d === null ? "mai" : d + " giorni fa"}`,
    reviews: "ripassi", last30: "Ultimi 30 giorni", stability: (x) => `stabilità ${x} g`,
    prereq: "Prerequisiti", usedFor: "Serve per",
    hintBig: "Carta e penna: scrivi la derivazione completa prima di guardare.", hintSmall: "Rispondi a voce o per iscritto, poi controlla.",
    reveal: "Mostra risposta (spazio)", skip: "Salta domanda (S)", skipTitle: "Nessun voto: la carta torna domani", answer: "Risposta", solution: "Soluzione", usesFrom: "usa un risultato da", connections: "Connessioni",
    rates: [["Di nuovo", "non lo sapevo"], ["Difficile", "con fatica"], ["Bene", "sì"], ["Facile", "subito"]],
    doneTitle: "Fatto per oggi", doneText: "Nessuna carta in scadenza. Torna domani: la ripetizione funziona perché è distribuita nel tempo.",
    new: "nuova", next: "prossimo ripasso", badFile: "File non valido",
    replace: (a, b) => `Sostituire i progressi attuali (${a} ripassi) con quelli del file (${b} ripassi)?`,
    loadError: "Errore nel caricamento",
    kind: { definizione: "definizione", proposizione: "proposizione", formula: "formula", teorema: "teorema", derivazione: "derivazione", esercizio: "esercizio" },
    structures: "Strutture che servono", applications: "A cosa serve in pratica", source: "Fonte", hintEx: "Carta e penna: fai il conto fino al risultato, poi controlla.",
  },
  en: {
    name: "English", loading: "Loading…", session: "Session", catalog: "Catalog",
    export: "Export", exportTitle: "Download a file with all your progress", import: "Import", importTitle: "Restore progress from a file",
    light: "☀ Light", dark: "☾ Dark",
    stats: (q, s, n, m) => `today: ${q} to do · seen ${s}/${n} · consolidated ${m}`,
    backup: (d) => ` · backup: ${d === null ? "never" : d + " days ago"}`,
    reviews: "reviews", last30: "Last 30 days", stability: (x) => `stability ${x} d`,
    prereq: "Prerequisites", usedFor: "Needed for",
    hintBig: "Pen and paper: write the full derivation before looking.", hintSmall: "Answer aloud or in writing, then check.",
    reveal: "Show answer (space)", skip: "Skip question (S)", skipTitle: "No rating: the card comes back tomorrow", answer: "Answer", solution: "Solution", usesFrom: "uses a result from", connections: "Connections",
    rates: [["Again", "didn't know it"], ["Hard", "with effort"], ["Good", "yes"], ["Easy", "instantly"]],
    doneTitle: "Done for today", doneText: "No cards due. Come back tomorrow: repetition works because it is spread over time.",
    new: "new", next: "next review", badFile: "Invalid file",
    replace: (a, b) => `Replace your current progress (${a} reviews) with the one in the file (${b} reviews)?`,
    loadError: "Loading error",
    kind: { definizione: "definition", proposizione: "proposition", formula: "formula", teorema: "theorem", derivazione: "derivation", esercizio: "exercise" },
    structures: "Structures needed", applications: "What it is for in practice", source: "Source", hintEx: "Pen and paper: carry the computation through, then check.",
  },
};
let lang = null; try { lang = localStorage.getItem("radici-lang"); } catch (e) {}
if (!T[lang]) lang = T[navigator.language?.slice(0, 2)] ? navigator.language.slice(0, 2) : "en";
const t = T[lang];
document.documentElement.lang = lang;
// Testi fissi dell'intestazione, selettore della lingua (cambiare lingua ricarica la pagina) e widget di feedback nella lingua scelta.
for (const [id, k] of [["#tab-session", "session"], ["#tab-catalog", "catalog"], ["#export", "export"], ["#import", "import"]]) document.querySelector(id).textContent = t[k];
document.querySelector("#export").title = t.exportTitle;
document.querySelector("#import").title = t.importTitle;
document.querySelector("#main").innerHTML = `<p class="hint">${t.loading}</p>`;
const langSel = document.querySelector("#lang");
langSel.innerHTML = Object.keys(T).map(k => `<option value="${k}"${k === lang ? " selected" : ""}>${T[k].name}</option>`).join("");
langSel.addEventListener("change", () => { try { localStorage.setItem("radici-lang", langSel.value); } catch (e) {} location.reload(); });
const widget = Object.assign(document.createElement("script"), { src: "js/notes-widget.js?v=7" });
Object.assign(widget.dataset, { site: "radici", lang: lang === "it" ? "it" : "en" });  // il widget conosce solo it/en
document.body.append(widget);
// Niente passi di apprendimento in minuti: una sessione al giorno, intervalli in giorni.
const scheduler = fsrs(generatorParameters({ enable_short_term: false }));
const NEW_ATOMS_PER_DAY = 5;   // carte nuove "piccole" al giorno
const BIG = new Set(["teorema", "derivazione"]);  // al massimo una nuova al giorno, sono le sessioni a carta e penna
const MATURE_DAYS = 21;        // stabilità oltre cui una carta conta come consolidata

let items = [], state = { cards: {}, log: [] }, byId = {}, queue = [], current = null, view = "session";

const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
// Testo dei contenuti: paragrafi separati da riga vuota, elenchi ("1. " o "- " a inizio riga), **grassetto** (non dentro la matematica,
// dove ** può essere f^{**}), matematica $...$ resa da KaTeX. Una formula $$...$$ è un blocco a sé, senza a capo attorno.
const inline = (s) => s.replace(/(\$\$[^$]+\$\$)|(\$[^$]+)\$([.,;]?)/g, (_, d, m, p) => d ?? `${m}${p}$`)  // la punteggiatura dopo una formula entra nella formula: non va a capo da sola
  .replace(/(\$\$[^$]+\$\$|\$[^$]+\$)|`([^`]+)`|\*\*(.+?)\*\*/g, (_, m, c, b) => m ?? (c ? `<code>${c}</code>` : `<strong>${b}</strong>`));
function rich(text) {
  return esc(text).trim().split(/\n\s*\n/).map(par => {
    let html = "", list = null, block = true;  // block: la riga precedente è già un blocco, niente <br>
    const close = () => { if (list) html += `</${list}>`; list = null; };
    par.split("\n").forEach(line => {
      const m = line.match(/^\s*(\d+\.|-)\s+(.*)$/);
      if (m) {
        const tag = m[1] === "-" ? "ul" : "ol";
        if (list !== tag) { close(); html += `<${tag}>`; list = tag; }
        html += `<li>${inline(m[2])}</li>`;
      } else { close(); html += (block || /^\s*\$\$/.test(line) ? "" : "<br>") + inline(line); }
      block = !!m || /\$\$[,.;]?\s*$/.test(line);
    });
    close();
    return `<div class="par">${html}</div>`;
  }).join("");
}
// Figure: img/<id>.svg accanto alla domanda (campo figure), img/<id>-r.svg nella risposta (figure_answer); il valore è la didascalia.
const figure = (it, key, suffix) => it[key] ? `<figure><img src="img/${it.id}${suffix}.svg?v=${VERSION}" alt="${esc(it[key]).replace(/"/g, "&quot;")}"><figcaption>${inline(esc(it[key]))}</figcaption></figure>` : "";
const dayKey = (d) => { const x = new Date(d); return `${x.getFullYear()}-${x.getMonth() + 1}-${x.getDate()}`; };
const today = dayKey(Date.now());
const endOfToday = new Date(new Date().setHours(23, 59, 59, 999));
const isDue = (id) => state.cards[id] && new Date(state.cards[id].due) <= endOfToday;
const unlocked = (it) => (it.prereq || []).every(p => state.cards[p]);

function shuffle(a) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

// Nuove carte alternando i campi (interleaving): prima i campi di cui si è visto meno, a parità nell'ordine dei file.
function interleave(list) {
  const n = {};  // campo -> carte già viste, poi anche quelle già messe in fila
  items.forEach(it => { if (state.cards[it.id]) n[it.field] = (n[it.field] || 0) + 1; });
  return list.map(it => [n[it.field] = (n[it.field] || 0) + 1, it]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
}

function buildQueue() {
  const first = {}, doneToday = new Set();  // first: id -> giorno della prima revisione
  state.log.forEach(l => { first[l.item] ??= dayKey(l.review_datetime); if (dayKey(l.review_datetime) === today) doneToday.add(l.item); });
  const newToday = Object.keys(first).filter(id => first[id] === today);
  const newAtomsLeft = NEW_ATOMS_PER_DAY - newToday.filter(id => !BIG.has(byId[id]?.kind)).length;
  const newBigLeft = newToday.some(id => BIG.has(byId[id]?.kind)) ? 0 : 1;

  const due = items.filter(it => isDue(it.id) && !doneToday.has(it.id));
  const fresh = interleave(items.filter(it => !state.cards[it.id] && unlocked(it)));
  const skipped = new Set(state.skipped?.day === today ? state.skipped.ids : []);  // saltate oggi: tornano domani
  const atoms = [...due.filter(it => !BIG.has(it.kind)), ...fresh.filter(it => !BIG.has(it.kind)).slice(0, Math.max(0, newAtomsLeft))];
  const bigs = [...due.filter(it => BIG.has(it.kind)), ...fresh.filter(it => BIG.has(it.kind)).slice(0, newBigLeft)];
  queue = [...shuffle(atoms), ...shuffle(bigs)].filter(it => !skipped.has(it.id));  // prima i pezzi piccoli, poi la derivazione/teorema
}

function renderStats() {
  const seen = items.filter(it => state.cards[it.id]).length;
  const mature = items.filter(it => (state.cards[it.id]?.stability ?? 0) >= MATURE_DAYS).length;
  const exp = localStorage.getItem(STORE + "-exported");
  const days = exp ? Math.floor((Date.now() - new Date(exp)) / 864e5) : null;
  const warn = state.log.length && (days === null || days >= 7) ? t.backup(days) : "";
  $("#stats").textContent = t.stats(queue.length, seen, items.length, mature) + warn;
}

function calendar() {
  const per = {};
  state.log.forEach(l => { const k = dayKey(l.review_datetime); per[k] = (per[k] || 0) + 1; });
  let html = "";
  for (let i = 29; i >= 0; i--) {
    const n = per[dayKey(Date.now() - i * 864e5)] || 0;
    html += `<span class="${n >= 8 ? "d2" : n ? "d1" : ""}" title="${n} ${t.reviews}"></span>`;
  }
  return `<h3>${t.last30}</h3><div class="cal">${html}</div>`;
}

const link = (id) => `<a data-open="${id}">${esc(byId[id]?.title ?? id)}</a>`;

function itemHtml(it, revealed) {
  const st = state.cards[it.id];
  let h = `<div class="meta"><span class="kind">${esc(t.kind[it.kind])}</span><span>${esc(it.field)}</span>`;
  if (st) h += `<span>${t.stability(st.stability.toFixed(1))}</span>`;
  h += `</div><h2>${esc(it.title)}</h2><div class="prompt">${rich(it.prompt)}${figure(it, "figure", "")}</div>`;
  if (it.prereq?.length) h += `<p class="hint">${t.prereq}: ${it.prereq.map(link).join(", ")}</p>`;
  if (!revealed) {
    h += `<p class="hint">${BIG.has(it.kind) ? t.hintBig : it.kind === "esercizio" ? t.hintEx : t.hintSmall}</p>`;
    return h + `<div class="rate"><button id="reveal">${t.reveal}</button></div>`;
  }
  h += `<section class="reveal"><h3>${t.answer}</h3>${rich(it.answer)}${figure(it, "figure_answer", "-r")}`;
  (it.solutions || []).forEach((s, i) => {
    h += `<details ${i === 0 ? "open" : ""}><summary>${t.solution} ${i + 1}: ${esc(s.label)}</summary>${rich(s.steps)}`;
    (s.uses || []).forEach(u => { h += `<div class="uses"><span class="tag">⇄ ${t.usesFrom} ${esc(u.field)}</span>${rich(u.result)}</div>`; });
    h += `</details>`;
  });
  if (it.structures) h += `<h3>${t.structures}</h3>${rich(it.structures)}`;
  if (it.applications) h += `<h3>${t.applications}</h3>${rich(it.applications)}`;
  if (it.connections?.length) {
    h += `<h3>${t.connections}</h3>`;
    it.connections.forEach(c => { h += `<div class="conn"><span class="tag">⇄ ${esc(c.field)}</span>${rich(c.note)}</div>`; });
  }
  if (it.source) h += `<p class="hint">${t.source}: ${esc(it.source)}</p>`;
  const after = items.filter(x => (x.prereq || []).includes(it.id));
  if (after.length) h += `<p class="hint">${t.usedFor}: ${after.map(x => link(x.id)).join(", ")}</p>`;
  return h + `</section>`;
}

function math(el) { if (window.renderMathInElement) renderMathInElement(el, { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }], throwOnError: false }); }

function renderSession(revealed = false) {
  view = "session";
  renderStats();
  current = queue[0];
  if (!current) {
    $("#main").innerHTML = `<div class="card"><h2>${t.doneTitle}</h2><p>${t.doneText}</p>${calendar()}</div>`;
    return;
  }
  let h = `<div class="card">${itemHtml(current, revealed)}`;
  if (revealed) {
    h += `<div class="rate">${t.rates
      .map(([l, s], i) => `<button data-rate="${i + 1}">${i + 1} · ${l}<small>${s}</small></button>`).join("")}</div>`;
  }
  $("#main").innerHTML = h + `<div class="skip"><button id="skip" type="button" title="${t.skipTitle}">${t.skip}</button></div></div>`;
  math($("#main"));
}

function renderCatalog(openId) {
  view = "catalog";
  const fields = [...new Set(items.map(it => it.field))];
  let h = "";
  if (openId) h += `<div class="card">${itemHtml(byId[openId], true)}</div>`;
  fields.forEach(f => {
    h += `<h3>${esc(f)}</h3><ul class="list">`;
    items.filter(it => it.field === f).forEach(it => {
      const st = state.cards[it.id];
      const s = !st ? t.new : `${t.next} ${new Date(st.due).toLocaleDateString(lang)} · ${t.stability(st.stability.toFixed(1))}`;
      h += `<li>${link(it.id)} <span class="state">${esc(t.kind[it.kind])} · ${s}</span></li>`;
    });
    h += `</ul>`;
  });
  $("#main").innerHTML = h + calendar();
  math($("#main"));
  window.scrollTo(0, 0);
}

const VERSION = 14;  // alzare quando cambia il contenuto (cache-busting)

function save() {
  localStorage.setItem(STORE, JSON.stringify(state));
}

// Backup: i progressi vivono solo in questo browser, quindi si esportano in un file ogni tanto.
function exportState() {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify(state, null, 1)], { type: "application/json" }));
  a.download = `radici-backup-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  localStorage.setItem(STORE + "-exported", new Date().toISOString());
  renderStats();
}
async function importState(file) {
  const data = JSON.parse(await file.text());
  if (!data.cards || !Array.isArray(data.log)) return alert(t.badFile);
  if (!confirm(t.replace(state.log.length, data.log.length))) return;
  state = data; save(); buildQueue(); renderSession();
}

// Salta: la carta esce dalla sessione di oggi senza voto e senza toccare FSRS; torna domani.
function skip() {
  if (state.skipped?.day !== today) state.skipped = { day: today, ids: [] };
  state.skipped.ids.push(current.id);
  save();
  queue = queue.filter(it => it.id !== current.id);
  renderSession();
}

function rate(r) {
  const id = current.id;
  const now = new Date(), old = state.cards[id];
  const card = old ? { ...old, due: new Date(old.due), last_review: old.last_review && new Date(old.last_review) } : createEmptyCard(now);
  state.cards[id] = JSON.parse(JSON.stringify(scheduler.next(card, now, r).card));  // date -> stringhe ISO
  state.log.push({ item: id, rating: r, review_datetime: now.toISOString() });
  save();
  queue.shift();  // mai due volte nella stessa sessione: anche "Di nuovo" torna domani
  renderSession();
}

document.addEventListener("click", (e) => {
  const t = e.target.closest("button, a");
  if (!t) return;
  if (t.id === "reveal") renderSession(true);
  else if (t.id === "skip") skip();
  else if (t.dataset.rate) rate(+t.dataset.rate);
  else if (t.dataset.open) renderCatalog(t.dataset.open);
  else if (t.id === "export") exportState();
  else if (t.id === "import") $("#import-file").click();
  else if (t.id === "tab-session" || t.id === "tab-catalog") {
    $("#tab-session").classList.toggle("on", t.id === "tab-session");
    $("#tab-catalog").classList.toggle("on", t.id === "tab-catalog");
    t.id === "tab-session" ? renderSession() : renderCatalog();
  }
});
document.addEventListener("keydown", (e) => {
  if (view !== "session" || !current || e.target.closest("textarea, input")) return;
  if (e.key === " " && $("#reveal")) { e.preventDefault(); renderSession(true); }
  else if (e.key.toLowerCase() === "s" && !e.ctrlKey && !e.metaKey && !e.altKey) skip();
  else if ("1234".includes(e.key) && $("[data-rate]")) rate(+e.key);
});

// Tema chiaro/scuro (default: segue il sistema), come in conceptual-map-physics-math.
const sysDark = () => matchMedia("(prefers-color-scheme: dark)").matches;
function applyTheme(th) {
  if (th) document.documentElement.dataset.theme = th; else delete document.documentElement.dataset.theme;
  const dark = th ? th === "dark" : sysDark();
  $(".theme-btn").textContent = dark ? t.light : t.dark;
}
let theme = null; try { theme = localStorage.getItem("radici-theme"); } catch (e) {}
applyTheme(theme);
$(".theme-btn").addEventListener("click", () => {
  const dark = document.documentElement.dataset.theme ? document.documentElement.dataset.theme === "dark" : sysDark();
  theme = dark ? "light" : "dark"; applyTheme(theme);
  try { localStorage.setItem("radici-theme", theme); } catch (e) {}
});

$("#import-file").addEventListener("change", (e) => e.target.files[0] && importState(e.target.files[0]));
window.addEventListener("load", async () => {
  window.SiteNotes?.setContext(() => ({ view, lang, item: current?.id ?? null }));
  try {
    items = (await Promise.all(CONTENT.map(async f => parseYaml(await (await fetch(`content/${lang}/${f}?v=${VERSION}`)).text())))).flat();
    byId = Object.fromEntries(items.map(it => [it.id, it]));
    state = JSON.parse(localStorage.getItem(STORE) || '{"cards":{},"log":[]}');
    buildQueue(); renderSession();
  } catch (e) {
    $("#main").innerHTML = `<p class="err">${t.loadError}: ${esc(e.message)}.</p>`;
  }
});
