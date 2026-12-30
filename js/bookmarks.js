// Revision Vault page: every question the student saved while reviewing solutions.
// 3D vault ring, topic filters, flip cards (question → answer) and a quick-revision deck.
(function () {
  const { esc, showUser } = NotesKit;
  const $ = (id) => document.getElementById(id);
  const L = "ABCDEFGH";
  let items = [], status = "todo", topic = "", query = "";
  const tests = {};          // dataId -> Promise(test data)
  const reduce = FX.reduce;

  // ---------- Topics ----------
  const TOPICS = [
    [/circuit/i, "Electrical Circuits", "Ω", 350], [/magnetic|electromagnetic/i, "Electric & Magnetic Fields", "🧲", 265],
    [/machine/i, "Electrical Machines", "⚙️", 30], [/power electronics/i, "Power Electronics & Drives", "🔌", 290],
    [/power system/i, "Power Systems", "🗼", 200], [/control/i, "Control Systems", "🎛️", 175],
    [/measure|instrument/i, "Measurements & Instrumentation", "📏", 140], [/renewable/i, "Renewable Energy", "☀️", 45],
    [/analog|digital electronics|^electronics/i, "Analog & Digital Electronics", "🔋", 160],
    [/dsp|communication|microprocessor|processor|signals/i, "Processors & Communication", "📡", 220]
  ];
  const GS_HUE = { "Aptitude": 48, "Reasoning": 280, "Economy": 140, "Polity": 210, "History": 20, "Geography": 120, "Science": 185, "Tamil": 330 };
  function topicOf(it) {
    const meta = (window.TEST_INDEX || []).find((t) => t.id === it.testId);
    const name = meta && (meta.category === "subject" || meta.category === "chapter") ? meta.subject : (it.snap && it.snap.sec) || "Other";
    const gs = name.match(/^(\p{Extended_Pictographic}\uFE0F?)\s*(.+)$/u);
    if (gs) { const k = Object.keys(GS_HUE).find((w) => gs[2].includes(w)); return { name: gs[2], icon: gs[1], hue: k ? GS_HUE[k] : 200, gs: true }; }
    const m = TOPICS.find(([re]) => re.test(name));
    return m ? { name: m[1], icon: m[2], hue: m[3] } : { name, icon: "📘", hue: 210 };
  }
  const testTitle = (it) => { const m = (window.TEST_INDEX || []).find((t) => t.id === it.testId); return (m && m.title) || (it.snap && it.snap.title) || "Test"; };

  // ---------- Test files (for pictures and questions saved on another device) ----------
  function loadTest(id) {
    if (!/^[a-z0-9-]+$/.test(id)) return Promise.resolve(null);
    if (!tests[id]) tests[id] = new Promise((res) => {
      if (window.TEST_DATA && window.TEST_DATA[id]) return res(window.TEST_DATA[id]);
      const s = document.createElement("script"); s.src = `data/${id}.js`;
      s.onload = () => res(window.TEST_DATA && window.TEST_DATA[id]); s.onerror = () => res(null);
      document.body.appendChild(s);
    });
    return tests[id];
  }
  async function questionOf(it) {
    const t = await loadTest(it.dataId || it.testId); if (!t) return null;
    const flat = []; t.sections.forEach((sec) => sec.questions.forEach((q) => flat.push({ q, sec: sec.name, t })));
    let f = flat[it.qi];
    // Questions can move when a test is updated: find it again by its text.
    if (it.snap && f && f.q.text !== it.snap.text) f = flat.find((x) => x.q.text === it.snap.text) || f;
    return f || null;
  }
  async function fillMissing() {
    const miss = items.filter((it) => !it.snap);
    for (const it of miss) {
      const f = await questionOf(it); if (!f) continue;
      const q = f.q;
      it.snap = { title: f.t.title, sec: f.sec, type: q.type, marks: q.marks, text: q.text, options: q.options || [], answer: q.answer,
        explanation: q.explanation || "", ta: q.ta || null, fig: !!(q.figures && q.figures.length) };
      Vault.fill(it.key, it.snap);
    }
    return miss.length;
  }

  // ---------- Helpers ----------
  const bi = (en, ta) => ta ? `<span class="en">${en}</span><span class="ta" lang="ta">${ta}</span>` : en;
  const goodFig = (u) => /^data:image\/(png|jpeg|gif|webp);base64,[A-Za-z0-9+/=]+$/.test(u);
  const ansText = (s) => s.type === "nat" ? (s.answer.min === s.answer.max ? s.answer.min : s.answer.min + " to " + s.answer.max)
    : (Array.isArray(s.answer) ? s.answer : [s.answer]).map((x) => L[x]).join(", ");
  const correctSet = (s) => Array.isArray(s.answer) ? s.answer : [s.answer];
  const ago = (t) => { const d = Math.floor((Date.now() - t) / 86400000); return d <= 0 ? "today" : d === 1 ? "yesterday" : d < 30 ? d + " days ago" : new Date(t).toLocaleDateString(undefined, { day: "numeric", month: "short" }); };
  const VERDICT = { wrong: ["was wrong", "bad"], skipped: ["was skipped", "mid"], correct: ["was correct", "good"] };

  function toast(html) {
    const t = $("vault-toast"); t.innerHTML = html; t.classList.add("show");
    clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove("show"), 3200);
  }

  // ---------- Language (General Studies questions have Tamil too) ----------
  const hasTa = () => items.some((it) => it.snap && it.snap.ta);
  function langMode() { try { return localStorage.getItem("ets:lang") || "both"; } catch (e) { return "both"; } }
  function applyLang(m) {
    document.body.classList.remove("lang-both", "lang-en", "lang-ta");
    if (hasTa()) document.body.classList.add("lang-" + m);
    document.querySelectorAll(".lang-switch button").forEach((b) => b.classList.toggle("on", b.dataset.lang === m));
  }
  function langBar() {
    $("vz-langbar").innerHTML = hasTa() ? `<div class="lang-switch" role="group" aria-label="Question language">${[["both", "English + தமிழ்"], ["en", "English"], ["ta", "தமிழ்"]]
      .map(([k, l]) => `<button type="button" data-lang="${k}">${l}</button>`).join("")}</div>` : "";
    applyLang(langMode());
  }
  document.addEventListener("click", (e) => {
    const b = e.target.closest(".lang-switch button"); if (!b) return;
    try { localStorage.setItem("ets:lang", b.dataset.lang); } catch (x) {}
    applyLang(b.dataset.lang);
  });

  // ---------- 3D vault ring ----------
  let ang = 0, drag = null, spinT = 0;
  function ring() {
    const r = $("vz-ring"), shown = items.filter((it) => it.snap).slice(0, 10);
    const ghosts = shown.length ? [] : [["⚡", "Save a tricky question", 190], ["📘", "Revise it here", 280], ["🏆", "Mark it mastered", 45], ["🔖", "Tap Save in Solutions", 330], ["✨", "Build your own question bank", 160], ["🎯", "Score more marks", 120]];
    const cards = shown.length ? shown.map((it) => { const tp = topicOf(it); return [tp.icon, String(it.snap.text).replace(/<[^>]+>/g, "").replace(/[_^]\{([^}]*)\}/g, "$1").slice(0, 54), tp.hue, it.mastered]; }) : ghosts;
    const n = Math.max(cards.length, 5), W = $("vz-stage").clientWidth || 600, R = Math.round(Math.max(120, Math.min(n * 30, W * (W < 600 ? 0.31 : 0.36), 250)));
    r.style.setProperty("--R", R + "px");
    r.innerHTML = cards.map((c, i) => `<div class="vz-rc ${shown.length ? "" : "ghost"} ${c[3] ? "done" : ""}" style="--h:${c[2]};transform:rotateY(${(360 / cards.length) * i}deg) translateZ(${R}px)">
      <span class="rc-ico">${c[0]}</span><span class="rc-t">${esc(c[1])}${c[1].length >= 54 ? "…" : ""}</span>${c[3] ? `<em>🏆</em>` : ""}</div>`).join("");
    $("vz-core-n").textContent = items.length;
  }
  function spin(t) {
    if (!drag) ang += 0.12;
    $("vz-ring").style.transform = `rotateX(-8deg) rotateY(${ang}deg)`;
    spinT = requestAnimationFrame(spin);
  }
  function bindRing() {
    const st = $("vz-stage");
    st.addEventListener("pointerdown", (e) => { drag = { x: e.clientX, a: ang }; st.setPointerCapture(e.pointerId); st.classList.add("dragging"); });
    st.addEventListener("pointermove", (e) => { if (drag) ang = drag.a + (e.clientX - drag.x) * 0.4; });
    const up = () => { drag = null; st.classList.remove("dragging"); };
    st.addEventListener("pointerup", up); st.addEventListener("pointercancel", up);
    if (reduce) { $("vz-ring").style.transform = "rotateX(-8deg) rotateY(-20deg)"; return; }
    // Spin only while the vault is on screen (saves battery).
    if ("IntersectionObserver" in window) new IntersectionObserver((en) => {
      if (en[0].isIntersecting) { if (!spinT) spinT = requestAnimationFrame(spin); } else { cancelAnimationFrame(spinT); spinT = 0; }
    }).observe(st);
    else spinT = requestAnimationFrame(spin);
  }

  // ---------- Stats, filters ----------
  function stats() {
    const done = items.filter((it) => it.mastered).length, topics = new Set(items.map((it) => topicOf(it).name)).size;
    $("vz-stats").innerHTML = [["🔖", items.length, "Saved"], ["📌", items.length - done, "To revise"], ["🏆", done, "Mastered"], ["🧭", topics, "Topics"]]
      .map(([i, n, l]) => `<div class="vz-stat"><span>${i}</span><b data-count="${n}">${n}</b><small>${l}</small></div>`).join("");
    FX.countUp($("vz-stats").querySelectorAll("[data-count]"), 900);
    $("st-todo").textContent = items.length - done; $("st-done").textContent = done; $("st-all").textContent = items.length;
  }
  function byStatus() { return items.filter((it) => status === "all" || (status === "done" ? it.mastered : !it.mastered)); }
  function topicsBar() {
    const base = byStatus(), counts = {};
    base.forEach((it) => { const tp = topicOf(it); (counts[tp.name] = counts[tp.name] || { tp, n: 0 }).n++; });
    if (topic && !counts[topic]) topic = "";
    const list = Object.values(counts).sort((a, b) => b.n - a.n);
    $("vz-topics").innerHTML = list.length > 1 ? `<button type="button" class="vz-tp ${topic ? "" : "on"}" data-tp="" style="--h:200"><span>✨</span>All topics <em>${base.length}</em></button>` +
      list.map(({ tp, n }) => `<button type="button" class="vz-tp ${topic === tp.name ? "on" : ""}" data-tp="${esc(tp.name)}" style="--h:${tp.hue}"><span>${tp.icon}</span>${esc(tp.name)} <em>${n}</em></button>`).join("") : "";
  }
  function visible() {
    const q = query.trim().toLowerCase();
    return byStatus().filter((it) => (!topic || topicOf(it).name === topic) &&
      (!q || [it.snap && it.snap.text, it.snap && it.snap.explanation, it.note, testTitle(it), it.snap && it.snap.ta && it.snap.ta.text].join(" ").toLowerCase().includes(q)));
  }

  // ---------- Cards ----------
  function front(it) {
    const s = it.snap, tao = (s.ta && s.ta.options) || [];
    return `<div class="q-text">${bi(s.text, s.ta && s.ta.text)}</div>
      <div class="vc-figs" data-figs></div>
      ${s.type === "nat" ? `<p class="muted">Numerical answer type — work it out, then reveal the answer.</p>` :
        `<div class="options">${s.options.map((o, i) => `<div class="option static"><span class="opt-letter">${L[i]}</span><span class="opt-text">${bi(o, tao[i])}</span></div>`).join("")}</div>`}`;
  }
  function back(it) {
    const s = it.snap, tao = (s.ta && s.ta.options) || [], cs = correctSet(s);
    const mine = it.mine === null || it.mine === undefined ? [] : Array.isArray(it.mine) ? it.mine : [it.mine];
    return `<div class="q-text">${bi(s.text, s.ta && s.ta.text)}</div>
      <div class="vc-figs" data-figs></div>
      ${s.type === "nat" ? "" : `<div class="options">${s.options.map((o, i) => `<div class="option static ${cs.includes(i) ? "is-correct" : mine.includes(i) ? "is-wrong" : ""}"><span class="opt-letter">${L[i]}</span><span class="opt-text">${bi(o, tao[i])}</span>${mine.includes(i) ? `<span class="your">Your answer then</span>` : ""}</div>`).join("")}</div>`}
      <p class="vc-ans"><b>Correct answer:</b> ${esc(ansText(s))}</p>
      ${s.explanation ? `<div class="explanation en" data-exp><b>Explanation:</b> ${s.explanation}</div>` : ""}
      ${s.ta && s.ta.explanation ? `<div class="explanation ta" lang="ta"><b>விளக்கம்:</b> ${s.ta.explanation}</div>` : ""}`;
  }
  function card(it, n) {
    const tp = topicOf(it), v = VERDICT[it.verdict];
    return `<article class="vz-card tilt ${it.mastered ? "mastered" : ""}" data-k="${esc(it.key)}" style="--h:${tp.hue};--d:${Math.min(n, 12) * 45}ms">
      <span class="vc-glow" aria-hidden="true"></span>
      <div class="vc-top">
        <span class="vc-topic"><i>${tp.icon}</i>${esc(tp.name)}</span>
        ${v ? `<span class="vc-verdict ${v[1]}">${v[0]}</span>` : ""}
        ${it.mastered ? `<span class="vc-verdict gold">🏆 Mastered</span>` : ""}
        <span class="vc-when">saved ${ago(it.savedAt || it.at)}</span>
      </div>
      <p class="vc-src">From <b>${esc(testTitle(it))}</b> · Q${it.qi + 1}${it.reviews ? ` · revised ${it.reviews}×` : ""}</p>
      <div class="vc-body" data-side="front">${front(it)}</div>
      ${it.note ? `<p class="vc-note">📝 ${esc(it.note)}</p>` : ""}
      <div class="vc-acts">
        <button type="button" class="vc-flip" data-a="flip"><span>👁</span> Show answer</button>
        <button type="button" class="vc-b ${it.mastered ? "on" : ""}" data-a="master">${it.mastered ? "↺ Revise again" : "🏆 Mastered"}</button>
        <button type="button" class="vc-b" data-a="note">📝 Note</button>
        <a class="vc-b" href="test.html?id=${encodeURIComponent(it.testId)}">↗ Test</a>
        <button type="button" class="vc-b vc-del" data-a="del" aria-label="Remove from the Vault">🗑</button>
      </div>
    </article>`;
  }
  function list() {
    const v = visible(), el = $("vz-list");
    $("vz-start-sub").textContent = v.length ? `${v.length} question${v.length === 1 ? "" : "s"} · one at a time, with instant answers` : "Save questions from your tests first";
    $("vz-start").disabled = !v.length;
    if (!items.length) {
      el.innerHTML = `<div class="vz-empty">
        <div class="ve-gem" aria-hidden="true">🔖</div>
        <h2>Your Vault is waiting for its first question</h2>
        <p>After any test, open <b>View Solutions</b> and tap <b>🔖 Save</b> on a question you want to remember — a tricky one, a new fact, or one you got wrong. It comes straight here, ready for quick revision before your exam.</p>
        <div class="ve-steps"><span><b>1</b> Write a test</span><span><b>2</b> View Solutions</span><span><b>3</b> Tap 🔖 Save</span><span><b>4</b> Revise here</span></div>
        <div class="row gap center"><a class="btn primary" href="index.html#tests">⚡ EEE tests</a><a class="btn ghost" href="gs.html">📘 General Studies tests</a></div></div>`;
      return;
    }
    if (!v.length) {
      el.innerHTML = `<div class="vz-empty small"><div class="ve-gem" aria-hidden="true">${status === "done" ? "🏆" : "🎉"}</div><h2>${query ? "No saved question matches your search" : status === "done" ? "No mastered questions yet" : "Everything here is mastered!"}</h2>
        <p>${query ? "Try another word." : status === "done" ? "Revise a question until you know it well, then tap 🏆 Mastered." : "Great work. Write another test and save the questions that teach you something new."}</p></div>`;
      return;
    }
    // Group by topic, newest first inside each group.
    const groups = {};
    v.slice().sort((a, b) => (b.savedAt || b.at) - (a.savedAt || a.at)).forEach((it) => { const tp = topicOf(it); (groups[tp.name] = groups[tp.name] || { tp, list: [] }).list.push(it); });
    let n = 0;
    el.innerHTML = Object.values(groups).map(({ tp, list }) => `<section class="vz-group" style="--h:${tp.hue}">
      <h3 class="vz-gh"><span class="gh-orb">${tp.icon}</span>${esc(tp.name)} <em>${list.length} saved</em></h3>
      <div class="vz-grid">${list.map((it) => card(it, n++)).join("")}</div></section>`).join("");
    FX.bindTilt(el);
    el.querySelectorAll(".vz-card").forEach((c) => { const it = find(c.dataset.k); if (it && it.snap.fig) figs(c, it); });
    applyLang(langMode());
  }
  const find = (k) => items.find((it) => it.key === k);
  async function figs(c, it) {
    const f = await questionOf(it); if (!f) return;
    const urls = (f.q.figures || []).filter(goodFig);
    c.querySelectorAll("[data-figs]").forEach((box) => { box.innerHTML = urls.map((u) => `<div class="q-fig"><img src="${u}" alt="Figure for this question" loading="lazy"></div>`).join(""); });
    // Explanations with pictures: show the full one from the test file.
    if (f.q.explanation && /<img/.test(f.q.explanation)) c.querySelectorAll("[data-exp]").forEach((x) => { x.innerHTML = `<b>Explanation:</b> ${f.q.explanation}`; });
  }

  function flip(c, it) {
    const body = c.querySelector(".vc-body"), btn = c.querySelector(".vc-flip"), toBack = body.dataset.side === "front";
    const swap = () => {
      body.innerHTML = toBack ? back(it) : front(it); body.dataset.side = toBack ? "back" : "front";
      btn.innerHTML = toBack ? "<span>↩</span> Hide answer" : "<span>👁</span> Show answer";
      if (it.snap.fig) figs(c, it); applyLang(langMode());
    };
    if (reduce) return swap();
    c.classList.add("flip-out");
    setTimeout(() => { swap(); c.classList.remove("flip-out"); c.classList.add("flip-in"); setTimeout(() => c.classList.remove("flip-in"), 320); }, 260);
    if (toBack && !it.seenOnce) { it.seenOnce = true; Vault.update(it.key, { reviews: (it.reviews || 0) + 1 }); it.reviews = (it.reviews || 0) + 1; }
  }

  $("vz-list").addEventListener("click", (e) => {
    const b = e.target.closest("[data-a]"); if (!b) return;
    const c = b.closest(".vz-card"), it = find(c.dataset.k); if (!it) return;
    const a = b.dataset.a;
    if (a === "flip") flip(c, it);
    else if (a === "master") {
      it.mastered = !it.mastered; Vault.update(it.key, { mastered: it.mastered });
      if (it.mastered) { toast(`<b>Mastered! 🏆</b><span>One more question you know for sure. Keep going!</span>`); burst(b); }
      else toast(`<b>Back on your revision list 📌</b><span>Revise it once more — it will stick.</span>`);
      c.classList.add("leaving"); setTimeout(refresh, reduce ? 0 : 380);
    } else if (a === "del") {
      c.classList.add("leaving");
      setTimeout(() => { Vault.remove(it.key); items = items.filter((x) => x !== it); refresh(); toast(`<b>Removed from the Vault</b><span>You can save it again from the test's solutions.</span>`); }, reduce ? 0 : 380);
    } else if (a === "note") {
      let box = c.querySelector(".vc-noteedit");
      if (box) { box.remove(); return; }
      box = document.createElement("div"); box.className = "vc-noteedit";
      box.innerHTML = `<textarea maxlength="300" rows="2" placeholder="Your own note: a shortcut, a formula, why it was tricky…">${esc(it.note || "")}</textarea><button type="button" class="btn small primary">Save note</button>`;
      c.querySelector(".vc-acts").before(box); box.querySelector("textarea").focus();
      box.querySelector("button").onclick = () => {
        it.note = box.querySelector("textarea").value.trim().slice(0, 300); Vault.update(it.key, { note: it.note });
        toast(`<b>Note saved 📝</b><span>It shows on this question every time you revise.</span>`); list();
      };
    }
  });
  function burst(el) {
    if (reduce) return;
    const r = el.getBoundingClientRect();
    for (let i = 0; i < 14; i++) {
      const p = document.createElement("span"); p.className = "vz-spark";
      p.style.left = r.left + r.width / 2 + "px"; p.style.top = r.top + r.height / 2 + "px";
      p.style.setProperty("--dx", Math.cos(i / 14 * 6.28) * (40 + Math.random() * 40) + "px");
      p.style.setProperty("--dy", Math.sin(i / 14 * 6.28) * (40 + Math.random() * 40) + "px");
      document.body.appendChild(p); setTimeout(() => p.remove(), 800);
    }
  }

  document.querySelectorAll(".vz-seg button").forEach((b) => b.onclick = () => {
    status = b.dataset.st; document.querySelectorAll(".vz-seg button").forEach((x) => x.classList.toggle("on", x === b)); topicsBar(); list();
  });
  $("vz-topics").addEventListener("click", (e) => { const b = e.target.closest("[data-tp]"); if (!b) return; topic = b.dataset.tp; topicsBar(); list(); });
  let qt = 0;
  $("vz-q").addEventListener("input", (e) => { clearTimeout(qt); qt = setTimeout(() => { query = e.target.value; list(); }, 180); });

  function refresh() {
    const m = Vault.all();
    items = Object.values(m).map((it) => Object.assign(it, { savedAt: it.savedAt || it.at })).filter((it) => it.snap);
    stats(); ring(); topicsBar(); langBar(); list();
  }

  // ---------- Quick revision deck ----------
  let deck = [], di = 0, right = 0, results = [];
  function startDeck() {
    deck = visible().slice();
    for (let i = deck.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [deck[i], deck[j]] = [deck[j], deck[i]]; }
    di = 0; right = 0; results = [];
    $("vz-deck").classList.remove("hidden"); document.body.classList.add("deck-open");
    drawDeck();
  }
  function closeDeck() { $("vz-deck").classList.add("hidden"); document.body.classList.remove("deck-open"); refresh(); }
  function drawDeck() {
    const st = $("vd-stack");
    $("vd-bar").style.width = (di / deck.length) * 100 + "%";
    $("vd-count").textContent = Math.min(di + 1, deck.length) + " / " + deck.length;
    $("vd-score").textContent = "✔ " + right;
    if (di >= deck.length) return finish();
    const it = deck[di], s = it.snap, tp = topicOf(it), tao = (s.ta && s.ta.options) || [];
    const peek = deck.slice(di + 1, di + 3).map((x, k) => `<div class="vd-ghost g${k + 1}" style="--h:${topicOf(x).hue}"></div>`).reverse().join("");
    st.innerHTML = peek + `<article class="vd-card" style="--h:${tp.hue}">
      <div class="vc-top"><span class="vc-topic"><i>${tp.icon}</i>${esc(tp.name)}</span><span class="vc-when">${esc(testTitle(it))} · Q${it.qi + 1}</span></div>
      <div class="q-text">${bi(s.text, s.ta && s.ta.text)}</div>
      <div class="vc-figs" data-figs></div>
      ${s.type === "nat" ? `<div class="vd-nat"><input type="number" step="any" inputmode="decimal" placeholder="Your answer" id="vd-nat"><button class="btn primary" type="button" id="vd-check">Check</button></div>` :
        `<div class="options vd-opts">${s.options.map((o, i) => `<button type="button" class="option" data-o="${i}"><span class="opt-letter">${L[i]}</span><span class="opt-text">${bi(o, tao[i])}</span></button>`).join("")}</div>`}
      ${s.type === "msq" ? `<button class="btn primary" type="button" id="vd-check">Check</button>` : ""}
      ${it.note ? `<p class="vc-note">📝 ${esc(it.note)}</p>` : ""}
      <div class="vd-after" id="vd-after"></div>
    </article>`;
    applyLang(langMode());
    if (s.fig) figs(st.querySelector(".vd-card"), it);
    const card = st.querySelector(".vd-card");
    const picked = new Set();
    card.querySelectorAll("[data-o]").forEach((b) => b.onclick = () => {
      if (card.dataset.done) return;
      const o = +b.dataset.o;
      if (s.type === "msq") { picked.has(o) ? picked.delete(o) : picked.add(o); b.classList.toggle("selected"); return; }
      check([o]);
    });
    const chk = card.querySelector("#vd-check");
    if (chk) chk.onclick = () => {
      if (card.dataset.done) return;
      if (s.type === "nat") { const v = parseFloat(card.querySelector("#vd-nat").value); if (isNaN(v)) return; check(null, v >= s.answer.min - 1e-9 && v <= s.answer.max + 1e-9); }
      else if (picked.size) check([...picked]);
    };
    function check(sel, natOk) {
      card.dataset.done = "1";
      const cs = correctSet(s);
      const ok = s.type === "nat" ? natOk : sel.length === cs.length && sel.every((x) => cs.includes(x));
      card.querySelectorAll("[data-o]").forEach((b) => { const o = +b.dataset.o; b.disabled = true; b.classList.add(cs.includes(o) ? "is-correct" : sel && sel.includes(o) ? "is-wrong" : "dim"); });
      if (ok) right++;
      results.push({ it, ok });
      it.reviews = (it.reviews || 0) + 1; Vault.update(it.key, { reviews: it.reviews });
      $("vd-score").textContent = "✔ " + right;
      card.classList.add(ok ? "got" : "missed");
      $("vd-after").innerHTML = `<div class="vd-verdict ${ok ? "good" : "bad"}">${ok ? "✔ Correct! Well done." : "✘ Not this time — read the explanation and it will stick."} <span>Answer: <b>${esc(ansText(s))}</b></span></div>
        ${s.explanation ? `<div class="explanation en" data-exp><b>Explanation:</b> ${s.explanation}</div>` : ""}
        ${s.ta && s.ta.explanation ? `<div class="explanation ta" lang="ta"><b>விளக்கம்:</b> ${s.ta.explanation}</div>` : ""}
        <div class="vd-next">
          ${ok && !it.mastered ? `<button type="button" class="btn ghost" id="vd-master">🏆 Mark as mastered</button>` : ""}
          <button type="button" class="btn primary" id="vd-go">${di + 1 < deck.length ? "Next question →" : "See my result →"}</button>
        </div>`;
      applyLang(langMode());
      if (s.fig) figs(card, it);
      const m = $("vd-master"); if (m) m.onclick = () => { it.mastered = true; Vault.update(it.key, { mastered: true }); m.textContent = "🏆 Mastered!"; m.disabled = true; burst(m); };
      $("vd-go").onclick = next; $("vd-go").focus({ preventScroll: true });
      $("vd-after").scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "nearest" });
    }
  }
  function next() {
    const c = $("vd-stack").querySelector(".vd-card");
    if (reduce || !c) { di++; return drawDeck(); }
    c.classList.add("away"); setTimeout(() => { di++; drawDeck(); $("vd-stack").scrollTop = 0; }, 380);
  }
  function finish() {
    const pct = deck.length ? Math.round((right / deck.length) * 100) : 0;
    const newOk = results.filter((r) => r.ok && !r.it.mastered);
    $("vd-stack").innerHTML = `<article class="vd-card vd-end" style="--h:${pct >= 70 ? 150 : pct >= 40 ? 45 : 350}">
      <div class="score-ring" style="--p:${pct}"><span><b>${right}</b><small>of ${deck.length}</small></span></div>
      <h2>${pct >= 90 ? "Outstanding revision! 🌟" : pct >= 70 ? "Great revision! 💪" : pct >= 40 ? "Good effort — keep revising 📈" : "Every revision makes you stronger 🌱"}</h2>
      <p class="muted">${right} correct out of ${deck.length}. ${pct >= 70 ? "These questions are turning into sure marks." : "Revise the ones you missed once more, and try the deck again tomorrow."}</p>
      <div class="vd-next center">
        ${newOk.length ? `<button type="button" class="btn ghost" id="vd-all">🏆 Mark the ${newOk.length} I got right as mastered</button>` : ""}
        <button type="button" class="btn primary" id="vd-again">↻ Revise again</button>
        <button type="button" class="btn ghost" id="vd-done">Back to my Vault</button>
      </div></article>`;
    $("vd-bar").style.width = "100%";
    if (pct >= 70) FX.confetti();
    const all = $("vd-all"); if (all) all.onclick = () => { newOk.forEach((r) => { r.it.mastered = true; Vault.update(r.it.key, { mastered: true }); }); all.textContent = "🏆 Done!"; all.disabled = true; burst(all); };
    $("vd-again").onclick = startDeck; $("vd-done").onclick = closeDeck;
  }
  $("vz-start").onclick = startDeck;
  $("vd-close").onclick = closeDeck;
  document.addEventListener("keydown", (e) => {
    if ($("vz-deck").classList.contains("hidden")) return;
    if (e.key === "Escape") closeDeck();
    const n = "1234".indexOf(e.key); if (n >= 0) { const b = $("vd-stack").querySelectorAll("[data-o]")[n]; if (b) b.click(); }
    if (e.key === "Enter" && $("vd-go")) $("vd-go").click();
  });

  // ---------- Start ----------
  bindRing();
  Auth.requireLogin().then(async (u) => {
    if (u) showUser(u);
    refresh();
    await Vault.pull();
    items = Object.values(Vault.all());
    if (await fillMissing()) { /* questions saved on another device are now filled in */ }
    refresh();
    FX.reveal();
  });
})();
