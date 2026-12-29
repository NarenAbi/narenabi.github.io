// Notebook download: builds a PDF of a notebook in the browser (no extra files stored on the site).
// Every page is stamped with the authors' names, a faint watermark and a copyright line, and the PDF is
// locked so that its content cannot be copied or edited (printing for personal study stays allowed).
(function () {
  var Y = 2026;
  var AUTH = "RK Sir · Electrical Nest (RK Electrical Grid) with Kumudhini Ma’am (Asst. Prof.)";
  var SITE = "narenabi.github.io";
  var JSPDF = "vendor/jspdf/jspdf.umd.min.js?v=1";

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function loadLib() {
    if (window.jspdf) return Promise.resolve(window.jspdf);
    return new Promise(function (ok, no) {
      var s = document.createElement("script"); s.src = JSPDF;
      s.onload = function () { window.jspdf ? ok(window.jspdf) : no(new Error("PDF library missing")); };
      s.onerror = function () { no(new Error("Could not load the PDF maker. Please check your internet and try again.")); };
      document.head.appendChild(s);
    });
  }
  function loadImg(url) {
    return new Promise(function (ok, no) {
      var im = new Image(); im.decoding = "async";
      im.onload = function () { ok(im); }; im.onerror = function () { no(new Error("A page could not be loaded. Please check your internet and try again.")); };
      im.src = url;
    });
  }
  function today() { return new Date().toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }); }

  // Faint diagonal watermark + a copyright band under the page.
  function stamp(ctx, W, H, band, n, total, who) {
    ctx.save();
    ctx.translate(W / 2, H / 2); ctx.rotate(-Math.PI / 5.2);
    ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.font = "700 50px 'Segoe UI', Roboto, Arial, sans-serif";
    ctx.fillStyle = "rgba(42, 52, 140, 0.055)";
    [-520, 0, 520].forEach(function (dy) { ctx.fillText("Electrical Nest · RK Sir & Kumudhini Ma’am", 0, dy); });
    ctx.restore();
    var g = ctx.createLinearGradient(0, H, W, H);
    g.addColorStop(0, "#14204a"); g.addColorStop(1, "#2a1458");
    ctx.fillStyle = g; ctx.fillRect(0, H, W, band);
    ctx.fillStyle = "#ffd76a"; ctx.fillRect(0, H, W, 3);
    ctx.textBaseline = "middle"; ctx.textAlign = "left";
    ctx.fillStyle = "#ffffff"; ctx.font = "700 17px 'Segoe UI', Roboto, Arial, sans-serif";
    ctx.fillText("© " + Y + " " + AUTH + " · All rights reserved", 22, H + 20);
    ctx.fillStyle = "#c9d2ff"; ctx.font = "500 14.5px 'Segoe UI', Roboto, Arial, sans-serif";
    ctx.fillText("Free study copy" + (who ? " for " + who : "") + " · Not for sale, editing or re-uploading · Share the link: " + SITE, 22, H + 42);
    ctx.textAlign = "right"; ctx.fillStyle = "#ffd76a"; ctx.font = "700 15px 'Segoe UI', Roboto, Arial, sans-serif";
    ctx.fillText(n + " / " + total, W - 22, H + 42);
  }

  function wrapText(ctx, text, x, y, maxW, lh) {
    var words = text.split(" "), line = "";
    for (var i = 0; i < words.length; i++) {
      var t = line ? line + " " + words[i] : words[i];
      if (ctx.measureText(t).width > maxW && line) { ctx.fillText(line, x, y); y += lh; line = words[i]; } else line = t;
    }
    if (line) { ctx.fillText(line, x, y); y += lh; }
    return y;
  }

  // Front page: title, authors, copyright and the terms of use.
  function cover(W, H, subject, pages, who) {
    var c = document.createElement("canvas"); c.width = W; c.height = H;
    var x = c.getContext("2d");
    var g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, "#0d1640"); g.addColorStop(0.55, "#1d1257"); g.addColorStop(1, "#0b2c4a");
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    for (var i = 0; i < 60; i++) { x.fillStyle = "rgba(255,255,255," + (0.04 + (i % 5) * 0.02) + ")"; x.beginPath(); x.arc((i * 197) % W, (i * 331) % (H * 0.45), 1.5 + (i % 3), 0, 7); x.fill(); }
    x.textAlign = "center"; x.textBaseline = "alphabetic";
    x.fillStyle = "#ffd76a"; x.font = "700 28px 'Segoe UI', Roboto, Arial, sans-serif"; x.fillText("⚡ ELECTRICAL NEST", W / 2, 190);
    x.fillStyle = "#ffffff"; x.font = "800 66px 'Segoe UI', Roboto, Arial, sans-serif";
    var y = wrapText(x, subject, W / 2, 300, W - 160, 78);
    x.fillStyle = "#a9f0e2"; x.font = "500 30px 'Segoe UI', Roboto, Arial, sans-serif"; x.fillText("Handwritten-style revision notes · " + pages + " pages", W / 2, y + 20);
    x.fillStyle = "#ffffff"; x.font = "700 34px 'Segoe UI', Roboto, Arial, sans-serif"; x.fillText("RK Sir", W / 2, y + 120);
    x.fillStyle = "#c9d2ff"; x.font = "500 25px 'Segoe UI', Roboto, Arial, sans-serif"; x.fillText("Electrical Nest (RK Electrical Grid)", W / 2, y + 158);
    x.fillStyle = "#ffffff"; x.font = "700 34px 'Segoe UI', Roboto, Arial, sans-serif"; x.fillText("with Kumudhini Ma’am", W / 2, y + 218);
    x.fillStyle = "#c9d2ff"; x.font = "500 25px 'Segoe UI', Roboto, Arial, sans-serif"; x.fillText("(Asst. Prof.)", W / 2, y + 256);
    // copyright box
    var bx = 80, by = Math.max(y + 320, 820), bw = W - 160, bh = 640;
    x.fillStyle = "rgba(255,255,255,0.08)"; x.strokeStyle = "rgba(255,215,106,0.7)"; x.lineWidth = 3;
    if (x.roundRect) { x.beginPath(); x.roundRect(bx, by, bw, bh, 26); x.fill(); x.stroke(); } else { x.fillRect(bx, by, bw, bh); x.strokeRect(bx, by, bw, bh); }
    x.textAlign = "left"; x.fillStyle = "#ffd76a"; x.font = "800 30px 'Segoe UI', Roboto, Arial, sans-serif";
    x.fillText("© " + Y + " · All rights reserved · Free for personal study", bx + 34, by + 62);
    x.fillStyle = "#eef1ff"; x.font = "500 23px 'Segoe UI', Roboto, Arial, sans-serif";
    var ty = wrapText(x, "These notes are the original work of " + AUTH + ". They are given free of cost, as a service, so that every aspirant can study well.", bx + 34, by + 112, bw - 68, 34);
    ty += 14;
    ["✔ Read, revise and print them for your own study.",
     "✔ Share the website link " + SITE + " with your friends.",
     "✘ Do not sell, edit, copy text from, re-upload or re-publish these notes.",
     "✘ Do not remove or change the authors’ names, marks or copyright lines."].forEach(function (t) {
      x.fillStyle = t.charAt(0) === "✔" ? "#a9f0e2" : "#ffb4b4"; ty = wrapText(x, t, bx + 34, ty, bw - 68, 34) + 6;
    });
    x.fillStyle = "#c9d2ff"; x.font = "500 21px 'Segoe UI', Roboto, Arial, sans-serif";
    wrapText(x, "Every page carries the authors’ names. Copying or reproducing them in any form without written permission is prohibited.", bx + 34, ty + 12, bw - 68, 30);
    x.textAlign = "center"; x.fillStyle = "#ffd76a"; x.font = "700 24px 'Segoe UI', Roboto, Arial, sans-serif";
    x.fillText("Free study copy" + (who ? " for " + who : "") + " · downloaded " + today(), W / 2, H - 120);
    x.fillStyle = "#ffffff"; x.font = "600 26px 'Segoe UI', Roboto, Arial, sans-serif"; x.fillText(SITE, W / 2, H - 76);
    return c;
  }

  function safeName(s) { return String(s).replace(/&/g, "and").replace(/[^A-Za-z0-9]+/g, "-").replace(/^-|-$/g, ""); }

  var busy = false;
  function open(opts) {
    if (busy) return;
    var book = opts.book, subject = opts.subject, who = (opts.who || "").slice(0, 40);
    var box = document.createElement("div");
    box.className = "dl-modal"; box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", "Download notes");
    box.innerHTML =
      '<div class="dl-card">' +
        '<div class="dl-ico" aria-hidden="true">⬇</div>' +
        '<h3>Download “' + esc(subject) + '” notes</h3>' +
        '<p class="dl-sub">PDF · ' + book.pages + ' pages + a front page · free for your personal study</p>' +
        '<div class="dl-names">© ' + Y + ' <b>RK Sir</b> · Electrical Nest (RK Electrical Grid) with <b>Kumudhini Ma’am</b> (Asst. Prof.)</div>' +
        '<ul class="dl-terms">' +
          '<li class="ok">Every page carries the authors’ names and a copyright line.</li>' +
          '<li class="ok">You may read, revise and print it for your own study.</li>' +
          '<li class="no">Please do not sell, edit, copy, re-upload or re-publish it, or remove the names.</li>' +
          '<li class="ok">Want to help a friend? Share the website link, not the file. 💛</li>' +
        '</ul>' +
        '<label class="dl-agree"><input type="checkbox" id="dl-ok"> I agree to use these notes only for my own study</label>' +
        '<div class="dl-prog hidden"><div class="dl-bar"><i></i></div><span class="dl-msg">Preparing…</span></div>' +
        '<div class="dl-foot"><button type="button" class="dl-cancel">Cancel</button><button type="button" class="dl-go" disabled>⬇ Download PDF</button></div>' +
      '</div>';
    document.body.appendChild(box);
    var go = box.querySelector(".dl-go"), cancel = box.querySelector(".dl-cancel"), chk = box.querySelector("#dl-ok");
    var prog = box.querySelector(".dl-prog"), bar = box.querySelector(".dl-bar i"), msg = box.querySelector(".dl-msg");
    var stop = false;
    function close() { stop = true; busy = false; box.remove(); document.removeEventListener("keydown", onKey); }
    function onKey(e) { if (e.key === "Escape" && !busy) close(); }
    document.addEventListener("keydown", onKey);
    chk.addEventListener("change", function () { go.disabled = !chk.checked; });
    cancel.addEventListener("click", close);
    box.addEventListener("click", function (e) { if (e.target === box && !busy) close(); });
    go.addEventListener("click", function () {
      busy = true; go.disabled = true; chk.disabled = true; prog.classList.remove("hidden"); cancel.textContent = "Stop";
      cancel.onclick = function () { stop = true; };
      build(book, subject, who, function (i, n) { bar.style.width = (i / n * 100) + "%"; msg.textContent = i < n ? "Preparing page " + i + " of " + n + "…" : "Saving your PDF…"; }, function () { return stop; })
        .then(function (ok) {
          if (!ok) { close(); return; }
          msg.innerHTML = "<b>Done! 🎉</b> Check your downloads. Happy revising!";
          bar.style.width = "100%"; busy = false; cancel.textContent = "Close"; cancel.onclick = close;
        })
        .catch(function (err) {
          busy = false; go.disabled = false; chk.disabled = false; cancel.textContent = "Cancel"; cancel.onclick = close;
          msg.textContent = (err && err.message) || "Something went wrong. Please try again.";
        });
    });
  }

  function build(book, subject, who, onStep, stopped) {
    var W = book.w, H = book.h, BAND = 58, PH = H + BAND, S = 0.5; // 1 canvas px = 0.5 pt (about A4 width)
    return loadLib().then(function (lib) {
      var opt = { unit: "pt", format: [W * S, PH * S], orientation: "portrait", compress: true };
      var pw = "en-" + Math.random().toString(36).slice(2) + Date.now().toString(36);
      var doc;
      try { doc = new lib.jsPDF(Object.assign({ encryption: { userPassword: "", ownerPassword: pw, userPermissions: ["print"] } }, opt)); }
      catch (e) { doc = new lib.jsPDF(opt); }
      doc.setProperties({
        // Plain ASCII here: jsPDF garbles other characters in these fields when the PDF is locked.
        title: (subject + " - Revision Notes (Electrical Nest)").replace(/[^\x20-\x7e]/g, ""),
        subject: "Free revision notes for TNPSC / TNEB AE (Electrical) aspirants. (c) " + Y + " All rights reserved.",
        author: "RK Sir - Electrical Nest (RK Electrical Grid) with Kumudhini Ma'am (Asst. Prof.)",
        keywords: "Electrical Nest, RK Sir, Kumudhini Ma'am, " + subject + ", copyright " + Y,
        creator: "Electrical Nest - " + SITE
      });
      var cv = cover(W, PH, subject, book.pages, who);
      doc.addImage(cv.toDataURL("image/jpeg", 0.86), "JPEG", 0, 0, W * S, PH * S, undefined, "FAST");
      cv.width = cv.height = 1;
      var c = document.createElement("canvas"); c.width = W; c.height = PH;
      var ctx = c.getContext("2d");
      var i = 0;
      function next() {
        if (stopped()) return Promise.resolve(false);
        if (i >= book.pages) {
          onStep(book.pages, book.pages);
          return new Promise(function (ok) { setTimeout(function () {
            doc.save("Electrical-Nest_" + safeName(subject) + "_Notes_RK-Sir_Kumudhini-Maam.pdf");
            c.width = c.height = 1; ok(true);
          }, 30); });
        }
        var url = book.dir + "pages/" + String(i + 1).padStart(3, "0") + ".webp";
        return loadImg(url).then(function (im) {
          ctx.fillStyle = "#fffdf5"; ctx.fillRect(0, 0, W, PH);
          ctx.drawImage(im, 0, 0, W, H);
          stamp(ctx, W, H, BAND, i + 1, book.pages, who);
          doc.addPage([W * S, PH * S], "portrait");
          doc.addImage(c.toDataURL("image/jpeg", 0.8), "JPEG", 0, 0, W * S, PH * S, undefined, "FAST");
          i++; onStep(i, book.pages);
          return new Promise(function (ok) { setTimeout(ok, 0); }).then(next);
        });
      }
      return next();
    });
  }

  window.NotesDownload = { open: open };
})();
