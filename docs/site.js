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
  if (on) { setCookie("/en/zh-CN"); load(); }
  // Google picks the wrong meaning for some words. These fixes were checked with ChatGPT and
  // are applied after Google translates. [pattern, replacement, mathPagesOnly]
  var RULES = [
    [/巴塞尔协议/g, "巴塞尔"],
    [/第\s*[(（]ii[)）]\s*部分/g, "第二部分"],
    // Moral Saints
    [/思绪过多/g, "过多的道德考量"],
    [/一位父亲为儿子表演/g, "一位父亲为儿子做事"],
    [/一个人应该拥有什么样的利益/g, "一个人拥有哪些兴趣爱好或追求是好的"],
    [/额外义务概念/g, "超义务行为的概念"],
    [/对道德理论进行客观评价/g, "让道德理论回归其应有的位置"],
    // Basel problem and Gaussian integral
    [/案件/g, "情形", true],
    [/三角不等式/g, "三角函数不等式", true],
    [/绑定/g, "估界", true],
    [/添加/g, "相加", true],
    [/不平等/g, "不等式", true],
    [/其决定因素是/g, "其行列式为"],
    [/我们最初的目标是评估/g, "我们最初的目标是计算"],
    // Do Not Go Gentle
    [/诗人(?=的父亲|向父亲|终于|随后|论证|面对|内心|的恳求)/g, "叙述者"],
    [/第一段歌词/g, "第一处叠句"],
    [/坟墓里的人/g, "庄重的人"],
    [/曲式、韵律和节奏/g, "诗体、押韵格式与格律"],
    [/怒吼吧[，,]\s*怒吼吧/g, "奋力抗争，奋力抗争"],
    [/“愤怒”一词的重复/g, "“奋力抗争”这一表达的重复"],
    [/“愤怒”之声/g, "“奋力抗争”的呼声"],
    // Aphorisms: titles and phrases
    [/道歉，译者/g, "《申辩篇》，译者"],
    [/Enchiridion\s*(\d+)/g, "《手册》第$1节"],
    [/无辜的预兆/g, "《纯真预言》"],
    [/这个世界对我们来说太沉重了；迟到又匆忙[，,]\s*获取和消费/g, "我们与尘世纠缠太深；日复一日地忙于获取与消费"],
    [/世界对我们来说太过沉重了/g, "《我们与尘世纠缠太深》"],
    [/我找回来了/g, "我已将它归还了"],
    [/第一幅图/g, "《第一颗无花果》"],
    [/自力更生/g, "《论自助》"],
    [/愚蠢的坚持是小人物的绊脚石/g, "愚蠢的一贯性是狭隘心灵的怪癖"],
    [/在于我们甘愿做下属/g, "在于我们甘愿屈居人下"],
    [/真正的男子汉/g, "真正的人"],
    [/在舞台上昂首阔步，虚度光阴/g, "在舞台上昂首阔步，忧心忡忡地度过时光"],
    [/当个荡桦树枝的人也不错/g, "做一个在桦树间荡来荡去的人也不错"],
    [/越过障碍/g, "《越过沙洲》"],
    [/偶像、箴言和箭矢的黄昏 8/g, "《偶像的黄昏》“箴言与箭矢”第8条"],
    [/(《孙子兵法》第[一三])卷/g, "$1章"],
    // About
    [/^\s*本刊\s*$/g, "这本日志"]
  ];
  function fixWords() {
    var busy = false;
    function apply(str, math) {
      var out = str;
      for (var k = 0; k < RULES.length; k++) {
        if (RULES[k][2] && !math) continue;
        out = out.replace(RULES[k][0], RULES[k][1]);
      }
      return out;
    }
    function fix(n) {
      var math = !!document.querySelector(".katex, .math, .imath");
      var w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT), t, v, nv;
      while ((t = w.nextNode())) {
        v = t.nodeValue;
        if (!/[一-鿿]|Enchiridion/.test(v)) continue;
        nv = (t.parentElement && t.parentElement.closest(".katex")) ? v : apply(v, math);
        if (nv !== v) t.nodeValue = nv;
      }
      var tt = apply(document.title, math);
      if (tt !== document.title) document.title = tt;
    }
    new MutationObserver(function () {
      if (busy) return; busy = true;
      setTimeout(function () { fix(document.body); busy = false; }, 150);
    }).observe(document.body, { childList: true, subtree: true, characterData: true });
    fix(document.body);
  }
  if (on) fixWords();
  b.addEventListener("click", function () {
    on = !on;
    try { localStorage.setItem("lang", on ? "zh" : "en"); } catch (e) {}
    if (on) { setCookie("/en/zh-CN"); } else { clearCookie(); }
    location.reload();
  });
})();

/* photography lightbox */
(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll(".gallery a"));
  if (!links.length) return;
  var lb = document.createElement("div"); lb.id = "lb"; lb.hidden = true; lb.setAttribute("role", "dialog"); lb.setAttribute("aria-label", "Photo viewer");
  lb.innerHTML = '<button class="x" aria-label="Close" translate="no">&times;</button><button class="pv" aria-label="Previous photo" translate="no">&lsaquo;</button><img alt=""><p></p><button class="nx" aria-label="Next photo" translate="no">&rsaquo;</button>';
  document.body.appendChild(lb);
  var img = lb.querySelector("img"), cap = lb.querySelector("p"), i = 0;
  function show(n) {
    i = (n + links.length) % links.length;
    img.src = links[i].getAttribute("href"); img.alt = links[i].querySelector("img").alt;
    cap.textContent = links[i].getAttribute("data-cap") || "";
  }
  function open(n) { show(n); lb.hidden = false; document.body.style.overflow = "hidden"; }
  function close() { lb.hidden = true; img.removeAttribute("src"); document.body.style.overflow = ""; }
  links.forEach(function (a, n) { a.addEventListener("click", function (e) { e.preventDefault(); open(n); }); });
  lb.querySelector(".x").onclick = close;
  lb.querySelector(".pv").onclick = function () { show(i - 1); };
  lb.querySelector(".nx").onclick = function () { show(i + 1); };
  lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
  document.addEventListener("keydown", function (e) {
    if (lb.hidden) return;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowLeft") show(i - 1);
    else if (e.key === "ArrowRight") show(i + 1);
  });
})();
