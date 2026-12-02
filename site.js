(function () {
  var root = document.documentElement, btn = document.getElementById("theme");
  function current() {
    return root.dataset.theme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  }
  function label() { if (btn) btn.textContent = current() === "dark" ? "Light" : "Dark"; }
  label();
  if (btn) btn.addEventListener("click", function () {
    var n = current() === "dark" ? "light" : "dark";
    root.dataset.theme = n;
    try { localStorage.setItem("theme", n); } catch (e) {}
    label();
  });

  // Typeset display equations (KaTeX). The TeX stays as plain text if KaTeX does not load.
  if (window.katex) {
    [].forEach.call(document.querySelectorAll(".math"), function (el) {
      try { katex.render(el.textContent, el, { displayMode: true, throwOnError: false }); } catch (e) {}
    });
    [].forEach.call(document.querySelectorAll(".imath"), function (el) {
      try { katex.render(el.textContent, el, { displayMode: false, throwOnError: false }); } catch (e) {}
    });
  }

  var bar = document.getElementById("progress");
  if (bar) {
    var upd = function () {
      var h = document.documentElement.scrollHeight - innerHeight;
      bar.style.width = (h > 0 ? Math.min(100, scrollY / h * 100) : 0) + "%";
    };
    addEventListener("scroll", upd, { passive: true });
    addEventListener("resize", upd);
    upd();
  }

  var side = document.querySelector(".post-wrap > .toc");
  if (side) {
    var links = [].slice.call(side.querySelectorAll("a")).map(function (a) {
      return { a: a, el: document.getElementById(a.getAttribute("href").slice(1)) };
    }).filter(function (x) { return x.el; });
    var spy = function () {
      var cur = null;
      links.forEach(function (x) { if (x.el.getBoundingClientRect().top <= 140) cur = x; });
      links.forEach(function (x) { x.a.classList.toggle("active", x === cur); });
      [].forEach.call(side.querySelectorAll(".grp"), function (g) {
        g.classList.toggle("open", !!cur && g.contains(cur.a));
      });
    };
    addEventListener("scroll", spy, { passive: true });
    addEventListener("resize", spy);
    spy();
  }

  // View counts from GoatCounter. Numbers stay hidden unless the request succeeds.
  var code = root.dataset.gc;
  if (code) {
    [].forEach.call(document.querySelectorAll("[data-views]"), function (el) {
      var path = el.dataset.views === "TOTAL" ? "TOTAL" : location.pathname;
      fetch("https://" + code + ".goatcounter.com/counter/" + encodeURIComponent(path) + ".json")
        .then(function (r) { return r.ok ? r.json() : Promise.reject(); })
        .then(function (d) {
          if (d && d.count) { el.querySelector("b").textContent = d.count; el.hidden = false; }
        })
        .catch(function () {});
    });
  }

  // Search, category chips and (on the aphorisms page) an author menu. All three combine.
  var q = document.getElementById("q"), grid = document.getElementById("grid");
  if (q && grid) {
    var tag = "", cards = [].slice.call(grid.querySelectorAll("[data-text]")), none = document.getElementById("none");
    var author = document.getElementById("author"), count = document.getElementById("count");
    var rand = document.getElementById("rand"), pick = document.getElementById("pick");
    var apply = function () {
      // Changing any filter leaves "random" mode: the single quote goes away and the list returns.
      if (pick) { pick.hidden = true; grid.hidden = false; }
      var s = q.value.trim().toLowerCase(), who = author ? author.value : "", shown = 0;
      cards.forEach(function (c) {
        var okTag = !tag || c.dataset.tags.split("|").indexOf(tag) > -1;
        var okQ = !s || c.dataset.text.indexOf(s) > -1;
        var okWho = !who || c.dataset.who === who;
        c.hidden = !(okTag && okQ && okWho);
        if (!c.hidden) shown++;
      });
      // The "no results" message exists only while a search or filter returns nothing.
      if (none) {
        var empty = shown === 0 && cards.length > 0;
        none.textContent = empty ? "Nothing matches. Clear the search or choose All." : "";
        none.hidden = !empty;
      }
      if (count) count.textContent = shown === cards.length ? cards.length + " quotes" : shown + " of " + cards.length;
    };
    q.addEventListener("input", apply);
    if (author) author.addEventListener("change", apply);
    [].forEach.call(document.querySelectorAll(".chip[data-tag]"), function (b) {
      b.addEventListener("click", function () {
        tag = b.dataset.tag;
        [].forEach.call(document.querySelectorAll(".chip[data-tag]"), function (x) { x.classList.toggle("on", x === b); });
        apply();
      });
    });
    apply();

    // Random aphorism: picks from whatever the filters currently show.
    if (rand && pick) {
      var body = document.getElementById("pick-body"), last = null;
      var show = function () {
        var pool = cards.filter(function (c) { return !c.hidden; });
        if (!pool.length) return;
        var c = pool[Math.floor(Math.random() * pool.length)];
        if (pool.length > 1) while (c === last) c = pool[Math.floor(Math.random() * pool.length)];
        last = c;
        var copy = c.cloneNode(true);
        copy.hidden = false;
        body.replaceChildren(copy);
        pick.hidden = false;
        grid.hidden = true;          // only the random quote is shown
        if (none) none.hidden = true;
        pick.scrollIntoView({ block: "nearest" });
      };
      rand.addEventListener("click", show);
      document.getElementById("again").addEventListener("click", show);
      document.getElementById("pick-close").addEventListener("click", function () { apply(); rand.focus(); });
    }
  }
})();

/* Mandarin translation with Google Translate. The script loads only after the visitor clicks the button. */
(function () {
  var b = document.getElementById("lang"); if (!b) return;
  var on = false; try { on = localStorage.getItem("lang") === "zh"; } catch (e) {}
  function setCookie(v) {
    var c = "googtrans=" + v + "; path=/";
    document.cookie = c;
    if (location.hostname.indexOf(".") > -1) document.cookie = c + "; domain=" + location.hostname;
  }
  function clearCookie() {
    var past = "googtrans=; path=/; expires=Thu, 01 Jan 1970 00:00:00 GMT";
    document.cookie = past;
    document.cookie = past + "; domain=" + location.hostname;
  }
  function load() {
    window.gtInit = function () {
      new google.translate.TranslateElement({ pageLanguage: "en", includedLanguages: "zh-CN", autoDisplay: false }, "google_translate_element");
    };
    var s = document.createElement("script");
    s.src = "https://translate.google.com/translate_a/element.js?cb=gtInit";
    s.async = true; document.head.appendChild(s);
  }
  function label() { b.textContent = on ? "EN" : "中文"; b.setAttribute("aria-label", on ? "Show this page in English" : "Translate this page to Mandarin"); }
  label();
  if (on) { setCookie("/en/zh-CN"); load(); fixWords(); }
  // Google turns "Basel problem" into the banking "Basel Accords" and leaves "Part (ii)" untranslated; correct both after it translates.
  function fixWords() {
    var bad = /巴塞尔协议|第\s*[(（]ii[)）]\s*部分/g, busy = false;
    function good(m) { return m.charAt(0) === "巴" ? "巴塞尔" : "第二部分"; }
    function fix(n) {
      var w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT), t;
      while ((t = w.nextNode())) if (bad.test(t.nodeValue)) { bad.lastIndex = 0; t.nodeValue = t.nodeValue.replace(bad, good); } else bad.lastIndex = 0;
      if (bad.test(document.title)) { bad.lastIndex = 0; document.title = document.title.replace(bad, good); } else bad.lastIndex = 0;
    }
    new MutationObserver(function () {
      if (busy) return; busy = true;
      setTimeout(function () { fix(document.body); busy = false; }, 150);
    }).observe(document.body, { childList: true, subtree: true, characterData: true });
    fix(document.body);
  }
  b.addEventListener("click", function () {
    on = !on;
    try { localStorage.setItem("lang", on ? "zh" : "en"); } catch (e) {}
    if (on) { setCookie("/en/zh-CN"); } else { clearCookie(); }
    location.reload();
  });
})();
