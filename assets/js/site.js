(function () {
  "use strict";

  var head = document.querySelector(".site-head");
  var progress = document.querySelector(".progress");
  var onScroll = function () {
    var y = window.scrollY || 0;
    if (head) head.classList.toggle("is-stuck", y > 12);
    if (progress) {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      progress.style.width = (h > 0 ? (y / h) * 100 : 0) + "%";
    }
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* drawer */
  var drawer = document.querySelector(".drawer");
  var menuBtn = document.querySelector("[data-menu-open]");
  var closeBtn = document.querySelector("[data-menu-close]");
  var setNav = function (open) {
    if (!drawer) return;
    drawer.classList.toggle("is-open", open);
    drawer.setAttribute("aria-hidden", String(!open));
    document.body.classList.toggle("nav-open", open);
    if (menuBtn) menuBtn.setAttribute("aria-expanded", String(open));
    if (open) {
      var first = drawer.querySelector("a, button");
      if (first) first.focus();
    } else if (menuBtn) {
      menuBtn.focus();
    }
  };
  if (menuBtn) menuBtn.addEventListener("click", function () { setNav(true); });
  if (closeBtn) closeBtn.addEventListener("click", function () { setNav(false); });
  if (drawer) {
    drawer.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { setNav(false); });
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && drawer && drawer.classList.contains("is-open")) setNav(false);
  });

  /* reveal on scroll */
  var reveals = document.querySelectorAll(".reveal");
  reveals.forEach(function (el) {
    var r = el.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.92) el.classList.add("in");
  });
  if ("IntersectionObserver" in window && reveals.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  /* seamless marquee */
  document.querySelectorAll(".marquee__track").forEach(function (track) {
    var seq = track.querySelector(".marquee__seq");
    if (!seq) return;
    track.appendChild(seq.cloneNode(true));
  });

  /* newsletter */
  document.querySelectorAll("form[data-newsletter]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var input = form.querySelector("input[type=email]");
      var ok = form.parentElement.querySelector(".newsletter__ok");
      if (!input || !input.checkValidity()) {
        if (input) input.reportValidity();
        return;
      }
      var field = form.querySelector(".field");
      var fine = form.querySelector(".newsletter__fine");
      if (field) field.style.display = "none";
      if (fine) fine.style.display = "none";
      if (ok) {
        ok.textContent = "You're on the list. The next dispatch lands Thursday.";
        ok.classList.add("is-visible");
      }
    });
  });

  /* category filters */
  var chips = document.querySelectorAll(".chip[data-filter]");
  if (chips.length) {
    var cards = document.querySelectorAll("[data-cat]");
    var countEl = document.querySelector("[data-result-count]");
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var f = chip.getAttribute("data-filter");
        chips.forEach(function (c) {
          var on = c === chip;
          c.classList.toggle("is-active", on);
          c.setAttribute("aria-pressed", String(on));
        });
        var shown = 0;
        cards.forEach(function (card) {
          var match = f === "all" || card.getAttribute("data-cat") === f;
          card.hidden = !match;
          if (match) shown++;
        });
        if (countEl) countEl.textContent = shown;
      });
    });
  }

  /* soft parallax on hero plate */
  var parallax = document.querySelectorAll("[data-parallax]");
  if (parallax.length && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var ticking = false;
    var move = function () {
      var vh = window.innerHeight;
      parallax.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        var p = (r.top + r.height / 2 - vh / 2) / vh;
        el.style.setProperty("--py", (p * 18).toFixed(2) + "px");
      });
      ticking = false;
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(move); }
    }, { passive: true });
    move();
  }

  /* search */
  var search = document.querySelector("[data-search]");
  if (search) {
    var input = search.querySelector("[data-search-input]");
    var results = search.querySelector("[data-search-results]");
    var count = search.querySelector("[data-search-count]");
    var lastTrigger = null;

    var index = [
      { t: "What a fan is actually paying for", s: "The Ledger", m: "7 min", u: "article.html", k: "pricing money arpu essay subscriptions" },
      { t: "The 20% platform fee is not your biggest cost", s: "The Ledger", m: "6 min", u: "category.html#contents", k: "payouts fees processing currency" },
      { t: "How to price a custom without hating yourself", s: "The Ledger", m: "7 min", u: "category.html#contents", k: "pricing custom quote negotiation" },
      { t: "The 30% set-aside that survives January", s: "The Ledger", m: "9 min", u: "category.html#contents", k: "tax set-aside saving hmrc" },
      { t: "When a subscriber asks for a discount", s: "The Ledger", m: "5 min", u: "category.html#contents", k: "pricing discount boundaries" },
      { t: "Reading your payout statement like an adult", s: "The Ledger", m: "6 min", u: "category.html#contents", k: "payouts statement deductions" },
      { t: "Do you need a company, or a very good accountant?", s: "The Ledger", m: "11 min", u: "category.html#contents", k: "tax incorporation ltd accountant" },
      { t: "A rate card that survives a bad month", s: "The Ledger", m: "4 min", u: "category.html#contents", k: "pricing rate card" },
      { t: "Ask for the money: a script for the awkward part", s: "Mindset", m: "8 min", u: "category.html#contents", k: "money script asking boundaries" },
      { t: "The 11 p.m. boundary: saying no without losing them", s: "Care", m: "8 min", u: "category.html#contents", k: "boundaries no burnout" },
      { t: "The green room: on selling a point of view, not access", s: "Composite", m: "15 min", u: "index.html#int-h", k: "composite interview positioning" },
      { t: "The best content is badly lit on purpose", s: "The Craft", m: "7 min", u: "category.html#contents", k: "craft lighting photography" },
      { t: "Stop calling it passive income", s: "Opinion", m: "6 min", u: "category.html#contents", k: "opinion passive income labour" },
      { t: "The burnout issue: working less without disappearing", s: "Care", m: "9 min", u: "category.html#contents", k: "burnout rest care" },
      { t: "The 48-hour leak plan", s: "Field Guide", m: "Template", u: "guide.html", k: "leak takedown dmca template guide" },
      { t: "Scripts for saying no", s: "Field Guide", m: "Template", u: "guide.html", k: "scripts boundaries template guide" },
      { t: "The monthly set-aside sheet", s: "Field Guide", m: "Template", u: "guide.html", k: "tax set-aside template guide" },
      { t: "The rate card, rebuilt", s: "Field Guide", m: "Template", u: "guide.html", k: "pricing rate card template guide" }
    ];

    var render = function (q) {
      var term = (q || "").trim().toLowerCase();
      var stem = function (w) { return w.replace(/(ing|ed|es|s)$/, "").replace(/e$/, ""); };
      var terms = term.split(/[^a-z0-9]+/).filter(Boolean).map(stem);
      var list = term
        ? index.filter(function (i) {
            var words = (i.t + " " + i.s + " " + i.k).toLowerCase().split(/[^a-z0-9]+/).filter(Boolean).map(stem);
            return terms.every(function (t) {
              return words.some(function (w) {
                return w === t || (t.length >= 3 && w.indexOf(t) === 0);
              });
            });
          })
        : index.slice(0, 5);
      results.innerHTML = "";
      count.textContent = term
        ? (list.length ? list.length + (list.length === 1 ? " result" : " results") : "No results")
        : "Most read this issue";
      if (!list.length) {
        var none = document.createElement("li");
        none.className = "search__none";
        none.innerHTML = "Nothing in the archive for <b>“" + term.replace(/[<>&]/g, "") + "”</b>. Try <b>pricing</b>, <b>payouts</b>, <b>tax</b> or <b>care</b> — or browse <a href=\"category.html\" style=\"color:var(--champagne);border-bottom:1px solid rgba(201,169,107,.4)\">The Ledger</a>.";
        results.appendChild(none);
        return;
      }
      list.forEach(function (i) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = i.u;
        a.innerHTML = "<h3>" + i.t + "</h3><p class=\"search__res-meta\"><b>" + i.s + "</b> · " + i.m + "</p><span class=\"search__res-go\" aria-hidden=\"true\">→</span>";
        li.appendChild(a);
        results.appendChild(li);
      });
    };

    var openSearch = function (trigger) {
      lastTrigger = trigger || null;
      search.classList.add("is-open");
      search.setAttribute("aria-hidden", "false");
      document.body.classList.add("search-open");
      render(input.value);
      setTimeout(function () { input.focus(); input.select(); }, 60);
    };
    var closeSearch = function () {
      search.classList.remove("is-open");
      search.setAttribute("aria-hidden", "true");
      document.body.classList.remove("search-open");
      if (lastTrigger) lastTrigger.focus();
    };

    document.querySelectorAll("[data-search-open]").forEach(function (btn) {
      btn.addEventListener("click", function () { openSearch(btn); });
    });
    search.querySelectorAll("[data-search-close]").forEach(function (btn) {
      btn.addEventListener("click", closeSearch);
    });
    search.addEventListener("click", function (e) {
      if (e.target === search) closeSearch();
    });
    input.addEventListener("input", function () { render(input.value); });
    search.querySelectorAll("[data-q]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        input.value = btn.getAttribute("data-q");
        render(input.value);
        input.focus();
      });
    });
    search.addEventListener("keydown", function (e) {
      if (e.key !== "Tab") return;
      var f = search.querySelectorAll('a[href], button:not([disabled]), input');
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && search.classList.contains("is-open")) closeSearch();
      var typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
      if ((e.key === "/" || (e.key.toLowerCase() === "k" && (e.metaKey || e.ctrlKey))) && !typing) {
        e.preventDefault();
        openSearch(null);
      }
    });
  }

  /* share links */
  var pageUrl = encodeURIComponent(window.location.href);
  var pageTitle = encodeURIComponent(document.title);
  document.querySelectorAll("[data-share]").forEach(function (a) {
    var net = a.getAttribute("data-share");
    a.href = net === "x"
      ? "https://twitter.com/intent/tweet?text=" + pageTitle + "&url=" + pageUrl
      : "https://www.linkedin.com/sharing/share-offsite/?url=" + pageUrl;
  });

  /* copy link */
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var done = function () {
        btn.classList.add("is-copied");
        btn.setAttribute("aria-label", "Link copied");
        setTimeout(function () {
          btn.classList.remove("is-copied");
          btn.setAttribute("aria-label", "Copy link");
        }, 1800);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(window.location.href).then(done, done);
      } else {
        done();
      }
    });
  });

  /* placeholder links should not jump the page */
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest('a[href="#"]') : null;
    if (a) e.preventDefault();
  });

  /* year */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
