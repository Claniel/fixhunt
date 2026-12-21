(function () {
  "use strict";
  var root = document.documentElement;
  var still = window.matchMedia("(prefers-reduced-motion: reduce)");
  var STORE = "fixhunt-theme";

  /* Theme: automatic, light or dark ---------------------------------- */
  var themeButton = document.querySelector("[data-theme-toggle]");
  var modes = ["auto", "light", "dark"];
  var names = { auto: "Theme: same as your system", light: "Theme: light", dark: "Theme: dark" };
  function currentMode() {
    var set = root.getAttribute("data-theme");
    return set === "light" || set === "dark" ? set : "auto";
  }
  function showMode(mode) {
    if (!themeButton) return;
    themeButton.setAttribute("data-mode", mode);
    themeButton.setAttribute("aria-label", names[mode] + ". Change theme");
    themeButton.title = names[mode];
  }
  if (themeButton) {
    showMode(currentMode());
    themeButton.addEventListener("click", function () {
      var next = modes[(modes.indexOf(currentMode()) + 1) % modes.length];
      if (next === "auto") root.removeAttribute("data-theme");
      else root.setAttribute("data-theme", next);
      try {
        if (next === "auto") localStorage.removeItem(STORE);
        else localStorage.setItem(STORE, next);
      } catch (e) { /* the choice lasts until the page is closed */ }
      showMode(next);
    });
  }

  /* On a narrow screen the page list scrolls: show the current page ------ */
  var pagesNav = document.querySelector(".pages");
  var current = pagesNav && pagesNav.querySelector('[aria-current="page"]');
  if (current && pagesNav.scrollWidth > pagesNav.clientWidth) {
    var left = current.getBoundingClientRect().left - pagesNav.getBoundingClientRect().left + pagesNav.scrollLeft;
    pagesNav.scrollLeft = left - (pagesNav.clientWidth - current.offsetWidth) / 2;
  }

  /* On a phone the how-to starts folded, so the list is close ---------- */
  var how = document.querySelector("details.how");
  if (how && window.matchMedia("(max-width: 560px)").matches) how.open = false;

  /* Filters ------------------------------------------------------------ */
  var form = document.querySelector("form.filters");
  var results = document.getElementById("results");
  if (!form || !results) return;
  var cards = Array.prototype.slice.call(results.querySelectorAll(".card"));
  var count = document.querySelector("[data-count]");
  var empty = document.querySelector("[data-empty]");
  var reset = form.querySelector(".reset");
  var unit = results.getAttribute("data-unit") || "bugs";
  var unitOne = results.getAttribute("data-unit-one") || "bug";
  var fields = ["q", "difficulty", "language", "policy", "source", "amount", "sort"];
  var defaults = { q: "", difficulty: "all", language: "all", policy: "all", source: "all", amount: "0", sort: "best" };
  var original = cards.slice();

  cards.forEach(function (card, i) {
    if (i < 8) {
      card.classList.add("intro");
      card.style.setProperty("--i", String(i));
    }
  });

  function value(name) {
    var el = form.elements[name];
    if (!el) return defaults[name];
    if (el.length !== undefined && !el.tagName) {
      for (var i = 0; i < el.length; i++) if (el[i].checked) return el[i].value;
      return defaults[name];
    }
    return el.value;
  }

  function setValue(name, v) {
    var el = form.elements[name];
    if (!el || v === null || v === undefined) return;
    if (el.length !== undefined && !el.tagName) {
      for (var i = 0; i < el.length; i++) el[i].checked = el[i].value === v;
    } else if (el.tagName === "SELECT") {
      for (var j = 0; j < el.options.length; j++) {
        if (el.options[j].value === v) { el.value = v; break; }
      }
    } else {
      el.value = v;
    }
  }

  function state() {
    var s = {};
    fields.forEach(function (f) { s[f] = value(f); });
    s.q = (s.q || "").trim().toLowerCase();
    return s;
  }

  function readUrl() {
    var params = new URLSearchParams(location.search);
    fields.forEach(function (f) { if (params.has(f)) setValue(f, params.get(f)); });
    var hash = (location.hash.match(/^#(easy|normal|hard)$/) || [])[1];
    if (hash && !params.has("difficulty")) setValue("difficulty", hash);
  }

  function writeUrl(s) {
    var params = new URLSearchParams();
    fields.forEach(function (f) {
      var v = f === "q" ? value("q").trim() : s[f];
      if (v && v !== defaults[f] && form.elements[f]) params.set(f, v);
    });
    var query = params.toString();
    history.replaceState(null, "", location.pathname + (query ? "?" + query : ""));
  }

  var texts = typeof WeakMap === "function" ? new WeakMap() : null;
  function textOf(el) {
    var cached = texts && texts.get(el);
    if (cached !== undefined && cached !== null) return cached;
    var parts = [];
    if (el.classList.contains("issue")) {
      var title = el.querySelector(".issue-title");
      parts.push(title ? title.textContent : "", el.getAttribute("data-labels") || "");
    } else {
      var h = el.querySelector("h2, h3"), d = el.querySelector(".desc"), f = el.querySelector(".facts");
      parts.push(h ? h.textContent : "", d ? d.textContent : "", f ? f.textContent : "", el.getAttribute("data-text") || "");
    }
    var value = parts.join(" ").toLowerCase();
    if (texts) texts.set(el, value);
    return value;
  }

  function matchesText(text, q) {
    if (!q) return true;
    var words = q.split(/\s+/);
    for (var i = 0; i < words.length; i++) if (text.indexOf(words[i]) === -1) return false;
    return true;
  }

  function tween(el, to) {
    var from = parseInt(el.textContent, 10);
    if (still.matches || isNaN(from) || from === to) { el.textContent = String(to); return; }
    var start = null;
    function step(t) {
      if (start === null) start = t;
      var k = Math.min(1, (t - start) / 260);
      el.textContent = String(Math.round(from + (to - from) * (1 - Math.pow(1 - k, 3))));
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  function sortCards(how) {
    var list = original.slice();
    if (how && how !== "best") {
      var key = { amount: "amount", newest: "posted", attempts: "attempts" }[how];
      list.sort(function (a, b) {
        var x = a.getAttribute("data-" + key) || "", y = b.getAttribute("data-" + key) || "";
        if (key === "posted") return x < y ? 1 : x > y ? -1 : 0;
        if (key === "attempts") return parseFloat(x || "0") - parseFloat(y || "0");
        return parseFloat(y || "0") - parseFloat(x || "0");
      });
    }
    list.forEach(function (card) { results.appendChild(card); });
  }

  function apply(animate) {
    var s = state();
    var filtering = !!s.q || s.difficulty !== "all";
    var shownItems = 0, shownCards = 0;
    cards.forEach(function (card) {
      var ok = (s.language === "all" || card.getAttribute("data-lang") === s.language) &&
        (s.policy === "all" || card.getAttribute("data-policy") === s.policy) &&
        (s.source === "all" || card.getAttribute("data-source") === s.source) &&
        (parseFloat(card.getAttribute("data-amount") || "0") >= parseFloat(s.amount || "0"));
      var rows = card.querySelectorAll(".issue");
      var cardText = textOf(card);
      var items = 0;
      if (rows.length) {
        var whole = matchesText(cardText, s.q);
        for (var i = 0; i < rows.length; i++) {
          var row = rows[i];
          var rowOk = ok && (s.difficulty === "all" || row.getAttribute("data-difficulty") === s.difficulty) &&
            (whole || matchesText(textOf(row), s.q));
          if (row.hidden === rowOk && animate) row.classList.add("enter");
          row.hidden = !rowOk;
          if (rowOk) items++;
        }
        ok = ok && (items > 0 || !filtering);
      } else if (card.hasAttribute("data-difficulty")) {
        ok = ok && (s.difficulty === "all" || card.getAttribute("data-difficulty") === s.difficulty) && matchesText(cardText, s.q);
        items = ok ? 1 : 0;
      } else {
        ok = ok && !filtering;
      }
      card.classList.toggle("filtering", filtering);
      if (card.hidden === ok && animate) {
        card.classList.remove("enter");
        void card.offsetWidth;
        card.classList.add("enter");
      }
      card.hidden = !ok;
      if (ok) { shownCards++; shownItems += items; }
    });
    if (count) {
      var n = count.querySelector("[data-n]"), m = count.querySelector("[data-m]");
      if (n) tween(n, shownItems);
      if (m) m.textContent = String(shownCards);
      var u = count.querySelector("[data-u]");
      if (u) u.textContent = shownItems === 1 ? unitOne : unit;
      var p = count.querySelector("[data-p]");
      if (p) p.textContent = shownCards === 1 ? "project" : "projects";
    }
    if (empty) empty.hidden = shownCards !== 0;
    if (reset) {
      var dirty = false;
      fields.forEach(function (f) { if (form.elements[f] && f !== "sort" && s[f] !== defaults[f]) dirty = true; });
      reset.hidden = !dirty;
    }
    ["language", "policy", "source", "amount"].forEach(function (f) {
      var el = form.elements[f];
      if (el && el.tagName === "SELECT") el.classList.toggle("set", el.value !== defaults[f]);
    });
  }

  var timer = null;
  form.addEventListener("input", function (e) {
    if (e.target.name === "q") {
      clearTimeout(timer);
      timer = setTimeout(function () { apply(true); writeUrl(state()); }, 120);
      return;
    }
    if (e.target.name === "sort") sortCards(e.target.value);
    apply(true);
    writeUrl(state());
  });
  form.addEventListener("submit", function (e) { e.preventDefault(); });
  if (reset) {
    reset.addEventListener("click", function () {
      fields.forEach(function (f) { if (f !== "sort") setValue(f, defaults[f]); });
      apply(true);
      writeUrl(state());
    });
  }
  if (empty) {
    var clear = empty.querySelector("button");
    if (clear && reset) clear.addEventListener("click", function () { reset.click(); });
  }

  /* "Show more" inside a project -------------------------------------- */
  results.addEventListener("click", function (e) {
    var button = e.target.closest ? e.target.closest(".more") : null;
    if (!button) return;
    var card = button.closest(".card");
    var open = !card.classList.contains("open");
    card.classList.toggle("open", open);
    card.classList.toggle("more-open", open);
    button.setAttribute("aria-expanded", String(open));
    button.textContent = open ? "Show fewer" : button.getAttribute("data-label");
    if (!open && card.getBoundingClientRect().top < 0) card.scrollIntoView({ block: "start", behavior: still.matches ? "auto" : "smooth" });
  });

  /* Sticky filter bar gets a line once it sticks ----------------------- */
  if ("IntersectionObserver" in window) {
    var sentinel = document.createElement("div");
    sentinel.setAttribute("aria-hidden", "true");
    form.parentNode.insertBefore(sentinel, form);
    new IntersectionObserver(function (entries) {
      form.classList.toggle("stuck", !entries[0].isIntersecting);
    }, { rootMargin: "-62px 0px 0px 0px" }).observe(sentinel);
  }

  /* Hidden bounties, loaded only when asked ---------------------------- */
  var loader = document.querySelector("[data-load-hidden]");
  var hiddenBox = document.getElementById("hidden-results");
  if (loader && hiddenBox) {
    loader.addEventListener("click", function () {
      if (loader.getAttribute("aria-expanded") === "true") {
        hiddenBox.hidden = true;
        loader.setAttribute("aria-expanded", "false");
        loader.textContent = loader.getAttribute("data-label");
        return;
      }
      loader.setAttribute("aria-expanded", "true");
      loader.textContent = "Hide them again";
      hiddenBox.hidden = false;
      if (hiddenBox.getAttribute("data-loaded")) return;
      hiddenBox.setAttribute("aria-busy", "true");
      for (var k = 0; k < 3; k++) {
        var sk = document.createElement("div");
        sk.className = "skeleton";
        sk.setAttribute("aria-hidden", "true");
        sk.appendChild(document.createElement("i"));
        sk.appendChild(document.createElement("i"));
        sk.appendChild(document.createElement("i"));
        hiddenBox.appendChild(sk);
      }
      fetch(loader.getAttribute("data-src"), { credentials: "omit" })
        .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
        .then(function (data) {
          hiddenBox.textContent = "";
          (data.hidden || []).forEach(function (item) { hiddenBox.appendChild(hiddenCard(item)); });
          if (!(data.hidden || []).length) hiddenBox.appendChild(text("p", "No bounty was hidden today.", "note"));
          hiddenBox.setAttribute("data-loaded", "1");
        })
        .catch(function () {
          hiddenBox.textContent = "";
          hiddenBox.appendChild(text("p", "The hidden list could not be loaded. Open report.json to read it.", "note"));
        })
        .then(function () { hiddenBox.removeAttribute("aria-busy"); });
    });
  }

  function text(tag, value, cls) {
    var el = document.createElement(tag);
    if (cls) el.className = cls;
    el.textContent = value;
    return el;
  }

  function hiddenCard(item) {
    var card = document.createElement("article");
    card.className = "card hidden-bounty enter";
    var head = document.createElement("div");
    head.className = "card-head";
    var h = document.createElement("h3");
    var a = text("a", item.title || item.url, "");
    if (/^https:\/\/github\.com\//.test(item.url || "")) a.href = item.url;
    a.rel = "nofollow noopener ugc";
    h.appendChild(a);
    head.appendChild(h);
    head.appendChild(text("span", item.amount_text || "amount not stated", item.amount == null ? "amount none" : "amount"));
    card.appendChild(head);
    var facts = [item.repo, item.platform_name, item.posted ? "posted " + item.posted : ""].filter(Boolean).join(", ");
    card.appendChild(text("p", facts, "meta"));
    var list = document.createElement("ul");
    list.className = "trust-reasons bad";
    ((item.trust || {}).reasons || []).forEach(function (r) { list.appendChild(text("li", r, "")); });
    card.appendChild(list);
    return card;
  }

  readUrl();
  var initialSort = value("sort");
  if (initialSort && initialSort !== "best") sortCards(initialSort);
  apply(false);
})();
