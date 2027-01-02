(function () {
  "use strict";

  var page = function () {
    return document.querySelectorAll(".skip,.topline,.site-head,main,.site-foot,.search,.drawer");
  };

  /* ------------------------------------------------------------
     Age confirmation (self-declared, stored in this browser only)
     ------------------------------------------------------------ */
  var gate = document.querySelector("[data-agegate]");
  if (gate) {
    var KEY = "nightshift_age_confirmed";
    var yesBtn = gate.querySelector("[data-age-yes]");
    var noBtn = gate.querySelector("[data-age-no]");
    var actions = gate.querySelector(".agegate__actions");
    var deny = gate.querySelector(".agegate__deny");

    var read = function () {
      try { return window.localStorage.getItem(KEY) === "1"; } catch (e) { return false; }
    };
    var write = function () {
      try { window.localStorage.setItem(KEY, "1"); } catch (e) {}
    };
    var setBackground = function (inert) {
      page().forEach(function (el) {
        if (inert) {
          el.setAttribute("inert", "");
          el.setAttribute("aria-hidden", "true");
        } else {
          el.removeAttribute("inert");
          el.removeAttribute("aria-hidden");
        }
      });
    };
    var openGate = function () {
      gate.hidden = false;
      gate.removeAttribute("aria-hidden");
      document.body.classList.add("age-locked");
      setBackground(true);
      if (yesBtn) yesBtn.focus();
    };
    var closeGate = function () {
      gate.hidden = true;
      gate.setAttribute("aria-hidden", "true");
      document.body.classList.remove("age-locked");
      setBackground(false);
      var main = document.querySelector("main");
      if (main) {
        main.setAttribute("tabindex", "-1");
        main.focus({ preventScroll: true });
      }
    };

    if (read()) {
      gate.hidden = true;
      gate.setAttribute("aria-hidden", "true");
    } else {
      openGate();
    }

    if (yesBtn) {
      yesBtn.addEventListener("click", function () {
        write();
        closeGate();
      });
    }
    if (noBtn) {
      noBtn.addEventListener("click", function () {
        if (actions) actions.hidden = true;
        if (deny) {
          deny.hidden = false;
          var h = deny.querySelector("[tabindex]");
          if (h) h.focus();
        }
      });
    }

    /* keep focus inside the dialog while it is open */
    gate.addEventListener("keydown", function (e) {
      if (gate.hidden) return;
      if (e.key !== "Tab") return;
      var f = gate.querySelectorAll('a[href], button:not([disabled]):not([hidden]), input, [tabindex="0"]');
      f = Array.prototype.filter.call(f, function (el) {
        return el.offsetParent !== null && !(actions && actions.hidden && actions.contains(el));
      });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }

  /* ------------------------------------------------------------
     Header shadow + reading progress
     ------------------------------------------------------------ */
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

  /* ------------------------------------------------------------
     Mobile drawer
     ------------------------------------------------------------ */
  var drawer = document.querySelector(".drawer");
  var menuBtn = document.querySelector("[data-menu-open]");
  var closeBtn = document.querySelector("[data-menu-close]");
  var setNav = function (open) {
    if (!drawer) return;
    drawer.classList.toggle("is-open", open);
    drawer.setAttribute("aria-hidden", String(!open));
    document.body.classList.toggle("nav-open", open);
    if (menuBtn) menuBtn.setAttribute("aria-expanded", String(open));
    requestAnimationFrame(function () {
      if (open) {
        var first = drawer.querySelector("a, button");
        if (first) first.focus();
      } else if (menuBtn) {
        menuBtn.focus();
      }
    });
  };
  if (menuBtn) menuBtn.addEventListener("click", function () { setNav(true); });
  if (closeBtn) closeBtn.addEventListener("click", function () { setNav(false); });
  if (drawer) {
    drawer.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { setNav(false); });
    });
    drawer.addEventListener("keydown", function (e) {
      if (e.key !== "Tab" || !drawer.classList.contains("is-open")) return;
      var f = drawer.querySelectorAll('a[href], button:not([disabled])');
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && drawer && drawer.classList.contains("is-open")) setNav(false);
  });

  /* ------------------------------------------------------------
     Reveal on scroll
     ------------------------------------------------------------ */
  var reveals = document.querySelectorAll(".reveal");
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  reveals.forEach(function (el) {
    var r = el.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.92) el.classList.add("in");
  });
  if ("IntersectionObserver" in window && reveals.length && !reduced) {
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

  /* ------------------------------------------------------------
     Seamless editorial ribbon
     ------------------------------------------------------------ */
  document.querySelectorAll(".marquee__track").forEach(function (track) {
    var seq = track.querySelector(".marquee__seq");
    if (seq) track.appendChild(seq.cloneNode(true));
  });

  /* ------------------------------------------------------------
     Soft parallax on the homepage hero plate
     ------------------------------------------------------------ */
  var parallax = document.querySelectorAll("[data-parallax]");
  if (parallax.length && !reduced) {
    var ticking = false;
    var move = function () {
      var vh = window.innerHeight;
      parallax.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        var p = (r.top + r.height / 2 - vh / 2) / vh;
        el.style.setProperty("--py", (p * 12).toFixed(2) + "px");
      });
      ticking = false;
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(move); }
    }, { passive: true });
    move();
  }

  /* ------------------------------------------------------------
     Search: client-side index of real pages, guides and templates
     ------------------------------------------------------------ */
  var search = document.querySelector("[data-search]");
  if (search) {
    var input = search.querySelector("[data-search-input]");
    var results = search.querySelector("[data-search-results]");
    var count = search.querySelector("[data-search-count]");
    var lastTrigger = null;

    var index = [
      { t: "What a fan is actually paying for", s: "Business & Finance", m: "Essay · 5 min", u: "article.html", k: "pricing money arpu revenue subscribers discount custom rate card essay" },
      { t: "A shoot you can finish in one evening", s: "Content Creation", m: "Craft guide · 6 min", u: "planning-a-shoot.html", k: "shoot planning lighting photography shot list editing one evening content creation craft" },
      { t: "Choose a platform by how you can leave it", s: "Platforms & Marketing", m: "Working guide · 6 min", u: "choosing-a-platform.html", k: "platform choosing terms payout fees exit ban migration audience marketing" },
      { t: "The first 48 hours after a leak", s: "Safety & Wellbeing", m: "Practical guide · 6 min", u: "handling-a-leak.html", k: "leak leak plan takedown evidence stopncii revenge porn helpline safety privacy harassment sextortion" },
      { t: "Business & Finance", s: "Category", m: "Section", u: "business-finance.html", k: "money pricing income budgeting payments tax invoicing payout statements business structure" },
      { t: "Content Creation", s: "Category", m: "Section", u: "content-creation.html", k: "planning photography lighting editing presentation captions calendar branding posing" },
      { t: "Platforms & Marketing", s: "Category", m: "Section", u: "platforms-marketing.html", k: "platforms audience promotion analytics hashtags email newsletters affiliate bans sponsored" },
      { t: "Safety & Wellbeing", s: "Category", m: "Section", u: "safety-wellbeing.html", k: "privacy security consent boundaries wellbeing leaks takedowns harassment scams burnout support" },
      { t: "Stories & Interviews", s: "Category", m: "Section", u: "stories-interviews.html", k: "interviews stories experiences perspectives features first-hand" },
      { t: "Dildos", s: "Product guide", m: "Section", u: "dildos.html", k: "dildo dildos shapes sizes materials silicone glass features buying cleaning care comparisons reviews" },
      { t: "Vibrators", s: "Product guide", m: "Section", u: "vibrators.html", k: "vibrator vibrators wand bullet motor charging power settings materials care reviews" },
      { t: "Lubricants", s: "Product guide", m: "Section", u: "lubricants.html", k: "lubricant lubricants water-based silicone-based hybrid ingredients compatibility safe use storage reviews" },
      { t: "Lingerie", s: "Product guide", m: "Section", u: "lingerie.html", k: "lingerie bras briefs bodysuit silk satin lace fit sizing care styling photography fashion" },
      { t: "Guides & templates", s: "Guides", m: "Downloads", u: "guides.html", k: "guides templates downloads worksheets scripts checklists" },
      { t: "The rate card, rebuilt", s: "Guides", m: "Template · TXT", u: "guides.html#templates", k: "pricing rate card template download" },
      { t: "The 48-hour leak plan", s: "Guides", m: "Template · TXT", u: "guides.html#templates", k: "leak takedown template download safety" },
      { t: "Scripts for saying no", s: "Guides", m: "Template · TXT", u: "guides.html#templates", k: "scripts boundaries template download" },
      { t: "The monthly set-aside", s: "Guides", m: "Template · TXT", u: "guides.html#templates", k: "tax set-aside template download money" },
      { t: "The custom brief", s: "Guides", m: "Template · TXT", u: "guides.html#templates", k: "custom brief template download" },
      { t: "The price-rise message", s: "Guides", m: "Template · TXT", u: "guides.html#templates", k: "price rise message template download" },
      { t: "About Nightshift", s: "About", m: "Page", u: "about.html", k: "about editorial standards independence privacy 18+ age confirmation" }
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
                return w === t || (t.length >= 3 && w.indexOf(t) === 0) || (w.length >= 4 && t.indexOf(w) === 0);
              });
            });
          })
        : index.slice(0, 6);
      results.innerHTML = "";
      count.textContent = term
        ? (list.length ? list.length + (list.length === 1 ? " result" : " results") : "No results")
        : "Start with a section or a guide";
      if (!list.length) {
        var none = document.createElement("li");
        none.className = "search__none";
        var safe = term.replace(/[<>&"]/g, "");
        none.innerHTML = "Nothing on Nightshift for <b>“" + safe + "”</b>. Try a broader word like <b>pricing</b>, <b>lighting</b>, <b>safety</b> or <b>lingerie</b> — or <a href=\"index.html\" style=\"color:var(--champagne);border-bottom:1px solid rgba(201,169,107,.4)\">browse all sections</a>.";
        results.appendChild(none);
        return;
      }
      list.forEach(function (i) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = i.u;
        var h3 = document.createElement("h3");
        h3.textContent = i.t;
        var meta = document.createElement("p");
        meta.className = "search__res-meta";
        var b = document.createElement("b");
        b.textContent = i.s;
        meta.appendChild(b);
        meta.appendChild(document.createTextNode(" · " + i.m));
        var go = document.createElement("span");
        go.className = "search__res-go";
        go.setAttribute("aria-hidden", "true");
        go.textContent = "→";
        a.appendChild(h3);
        a.appendChild(meta);
        a.appendChild(go);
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
      if (lastTrigger) {
        lastTrigger.focus();
      } else {
        var toggle = document.querySelector("[data-search-open]");
        if (toggle) toggle.focus();
      }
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

  /* ------------------------------------------------------------
     Share links + copy link
     ------------------------------------------------------------ */
  var pageUrl = encodeURIComponent(window.location.href);
  var pageTitle = encodeURIComponent(document.title);
  document.querySelectorAll("[data-share]").forEach(function (a) {
    var net = a.getAttribute("data-share");
    a.href = net === "x"
      ? "https://twitter.com/intent/tweet?text=" + pageTitle + "&url=" + pageUrl
      : "https://www.linkedin.com/sharing/share-offsite/?url=" + pageUrl;
  });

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

  /* year */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
