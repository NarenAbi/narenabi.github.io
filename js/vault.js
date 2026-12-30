// Revision Vault: questions a student saves (bookmarks) while reviewing solutions.
// Kept in this browser with a copy of the question, so the Vault opens instantly.
// Signed in: a small reference to each saved question is also kept in the student's own
// Firestore profile (users/{uid}.vault), so the Vault follows them to every device.
window.Vault = (function () {
  const uid = () => (window.Auth && Auth.user ? Auth.user.uid : "");
  const cloud = () => !!(window.Auth && Auth.enabled && Auth.user && Auth.db);
  const KEY = () => "ets:vault:" + (uid() || "guest");
  const keyOf = (dataId, qi) => dataId + "__" + qi;
  const listeners = [];

  function read() { try { return JSON.parse(localStorage.getItem(KEY()) || "{}"); } catch (e) { return {}; } }
  function write(m) { try { localStorage.setItem(KEY(), JSON.stringify(m)); } catch (e) { /* storage full or blocked */ } listeners.forEach((f) => f()); }
  const ref = (it) => ({ t: it.testId, d: it.dataId, q: it.qi, at: it.at, s: it.savedAt || it.at, v: it.verdict || "", n: it.note || "", m: !!it.mastered, r: it.reviews || 0 });
  const doc = () => Auth.db.collection("users").doc(uid());

  function push(k, it) {
    if (!cloud()) return;
    const FP = firebase.firestore.FieldPath;
    (it ? doc().update(new FP("vault", k), ref(it)) : doc().update(new FP("vault", k), firebase.firestore.FieldValue.delete()))
      .catch(() => { if (it) doc().set({ vault: { [k]: ref(it) } }, { merge: true }).catch(() => {}); });
  }

  // Bring in questions saved on other devices (references only; the page fills in the question text).
  async function pull() {
    if (!cloud()) return read();
    try {
      const snap = await doc().get();
      const remote = (snap.exists && snap.data().vault) || {};
      const m = read();
      let changed = false;
      Object.keys(remote).forEach((k) => {
        const r = remote[k];
        if (!m[k]) { m[k] = { key: k, testId: r.t, dataId: r.d || r.t, qi: r.q, at: r.at, savedAt: r.s || r.at, verdict: r.v || "", note: r.n, mastered: r.m, reviews: r.r || 0 }; changed = true; }
        else if ((r.at || 0) > (m[k].at || 0)) { Object.assign(m[k], { note: r.n, mastered: r.m, reviews: r.r || 0 }); changed = true; }
      });
      // Saved here while offline: send up now.
      Object.keys(m).forEach((k) => { if (!remote[k]) push(k, m[k]); });
      if (changed) write(m);
      return m;
    } catch (e) { return read(); }
  }

  return {
    keyOf,
    all: read,
    pull,
    count: () => Object.keys(read()).length,
    has: (k) => !!read()[k],
    add(item) {
      const m = read();
      item.key = item.key || keyOf(item.dataId, item.qi);
      item.at = Date.now();
      if (!m[item.key]) item.savedAt = item.at;
      m[item.key] = Object.assign({ reviews: 0, mastered: false, note: "" }, m[item.key] || {}, item);
      write(m); push(item.key, m[item.key]);
      return m[item.key];
    },
    update(k, patch) {
      const m = read(); if (!m[k]) return;
      Object.assign(m[k], patch, { at: Date.now() });
      write(m); push(k, m[k]);
    },
    // Fill in the question copy (from a test file) without touching the student's own fields.
    fill(k, snap) { const m = read(); if (!m[k]) return; m[k].snap = snap; try { localStorage.setItem(KEY(), JSON.stringify(m)); } catch (e) {} },
    remove(k) { const m = read(); delete m[k]; write(m); push(k, null); },
    onChange(f) { listeners.push(f); }
  };
})();
