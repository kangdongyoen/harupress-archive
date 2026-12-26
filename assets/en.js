/* HARU PRESS archive · en.js (English edition, en.html)
   One data source: data.json (shared with the Korean page). Only English prompts are shown. */
(function () {
  "use strict";

  var SAVE_KEY = "harupress.en.saved.v1";
  var SKILL_HREF = "assets/skills/haru-press-ai-setup/SKILL.md";
  var DATA = null;
  var PROMPTS = [];
  var state = { q: "", cat: "all", view: "all" };
  var saved = new Set(readSaved());

  var CAT_LABEL = {
    formula: "Prompt craft",
    build: "Build & web apps",
    tools: "GitHub & free tools",
    content: "Writing & content",
    research: "Work & research"
  };

  var el = {
    grid: document.getElementById("grid"),
    empty: document.getElementById("empty"),
    emptyGo: document.getElementById("emptyGo"),
    count: document.getElementById("resultCount"),
    reset: document.getElementById("resetBtn"),
    q: document.getElementById("q"),
    qClear: document.getElementById("qClear"),
    catChips: document.getElementById("catChips"),
    tabSaved: document.getElementById("tabSavedCount"),
    toast: document.getElementById("toast"),
    offers: document.getElementById("offerGrid"),
    inquiry: document.getElementById("inquiryActions"),
    footStamp: document.getElementById("footStamp")
  };

  function readSaved() {
    try {
      var raw = localStorage.getItem(SAVE_KEY);
      var arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr.filter(function (x) { return typeof x === "string"; }) : [];
    } catch (e) { return []; }
  }
  function writeSaved() {
    try { localStorage.setItem(SAVE_KEY, JSON.stringify(Array.from(saved))); } catch (e) {}
  }

  function norm(s) { return String(s || "").toLowerCase().replace(/\s+/g, " ").trim(); }
  function compact(s) { return norm(s).replace(/\s/g, ""); }
  function catLabel(id) { return CAT_LABEL[id] || id; }
  function link(key) { return (DATA.links && DATA.links[key]) || null; }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }

  function toast(msg, warn) {
    el.toast.innerHTML = msg;
    el.toast.classList.toggle("is-warn", !!warn);
    el.toast.classList.add("is-on");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.toast.classList.remove("is-on"); }, 2600);
  }

  function matches(p) {
    return state.cat === "all" || p.cat === state.cat;
  }
  function hitsQuery(p) {
    if (!state.q) return true;
    var hay = compact(p.title + " " + p.text + " " + p.tag + " " + catLabel(p.cat));
    var terms = compact(state.q).split(" ").filter(Boolean);
    for (var i = 0; i < terms.length; i++) {
      if (hay.indexOf(terms[i]) === -1) return false;
    }
    return true;
  }
  function visible() {
    return PROMPTS.filter(function (p) {
      if (state.view === "saved" && !saved.has(p.id)) return false;
      return matches(p) && hitsQuery(p);
    });
  }

  function renderChips() {
    var base = PROMPTS.filter(hitsQuery);
    var total = base.length;
    var html = chipHtml("all", "All", total, state.cat === "all");
    var order = ["formula", "build", "tools", "content", "research"];
    order.forEach(function (id) {
      var n = base.filter(function (p) { return p.cat === id; }).length;
      if (!n && state.cat !== id) return;
      html += chipHtml(id, catLabel(id), n, state.cat === id);
    });
    el.catChips.innerHTML = html;
  }
  function chipHtml(id, label, n, on) {
    return '<button type="button" class="chip' + (on ? " is-on" : "") +
      '" data-cat="' + id + '" aria-pressed="' + on + '">' + label +
      " <b>" + n + "</b></button>";
  }

  function promoHtml() {
    return '' +
      '<div class="feed-promo">' +
        '<div><h3>Liked a prompt? Take the whole system</h3>' +
        '<p>This page holds 20 English prompts. The AI Solo Business OS adds a Google Sheet and Apps Script setup for quotes, invoices, overdue reminders and client follow-ups, a 100-prompt library and a 10-sheet workbook.</p></div>' +
        '<div class="promo-actions">' +
          '<a class="btn btn-brass" href="' + SKILL_HREF + '" download="haru-press-ai-setup-SKILL.md">Free Claude Skill (.md)</a>' +
          '<a class="btn btn-outline" href="#offers">Paid kit: $29 / $49</a>' +
        '</div>' +
      '</div>';
  }

  function cardHtml(p) {
    var isSaved = saved.has(p.id);
    return '' +
      '<article class="card" data-id="' + p.id + '">' +
        '<div class="card-top"><span class="cat">' + esc(catLabel(p.cat)) + '</span>' +
          '<span class="lang">EN</span></div>' +
        '<h3 class="card-title">' + esc(p.title) + '</h3>' +
        '<p class="card-tag">' + esc(p.tag || "") + '</p>' +
        '<div class="card-body"><p class="card-text">' + esc(p.text) + '</p></div>' +
        '<button type="button" class="card-more" data-more>Show more</button>' +
        '<div class="card-foot">' +
          '<button type="button" class="btn btn-copy" data-copy>Copy</button>' +
          '<button type="button" class="btn btn-save' + (isSaved ? " is-on" : "") + '" data-save aria-pressed="' + isSaved + '">' +
            '<span class="ic" aria-hidden="true">' + (isSaved ? "★" : "☆") + '</span>' + (isSaved ? "Saved" : "Save") +
          '</button>' +
        '</div>' +
        '<p class="card-src">' + esc(p.src) + '</p>' +
      '</article>';
  }

  function render() {
    if (!DATA) return;
    renderChips();
    var list = visible();
    var html = "";
    list.forEach(function (p, i) {
      html += cardHtml(p);
      if (i === 5 && state.view === "all" && list.length > 7) html += promoHtml();
    });
    el.grid.innerHTML = html;
    if (state.view === "saved") {
      showEmpty(list.length === 0);
    } else {
      showEmpty(list.length === 0 && (state.q !== "" || state.cat !== "all"));
    }
    el.count.innerHTML = state.view === "saved"
      ? "Saved <b>" + list.length + "</b>"
      : "Showing <b>" + list.length + "</b> of <b>" + PROMPTS.length + "</b> English prompts";
    var dirty = state.q !== "" || state.cat !== "all";
    el.reset.hidden = !dirty;
    el.qClear.hidden = state.q === "";
    el.tabSaved.textContent = String(saved.size);
  }

  function showEmpty(on) {
    el.empty.hidden = !on;
    if (!on) return;
    var title = el.empty.querySelector(".empty-title");
    var sub = el.empty.querySelector(".empty-sub");
    if (state.view === "saved") {
      title.textContent = "No saved prompts yet.";
      sub.innerHTML = "Press <strong>Save</strong> on a card and it stays in this browser. No login, same next time.";
    } else {
      title.textContent = "No prompts match this filter.";
      sub.innerHTML = "Try fewer words or reset the filters. Example: <strong>hooks</strong>, <strong>web app</strong>, <strong>summary</strong>.";
    }
  }

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).then(function () { return true; })
        .catch(function () { return legacyCopy(text); });
    }
    return Promise.resolve(legacyCopy(text));
  }
  function legacyCopy(text) {
    try {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.top = "-1000px";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      ta.setSelectionRange(0, text.length);
      var ok = document.execCommand("copy");
      document.body.removeChild(ta);
      return ok;
    } catch (e) { return false; }
  }

  document.addEventListener("click", function (ev) {
    var t = ev.target;

    var chip = t.closest ? t.closest(".chip") : null;
    if (chip) {
      if (chip.dataset.cat !== undefined) state.cat = chip.dataset.cat;
      render();
      return;
    }

    var tab = t.closest ? t.closest(".tab") : null;
    if (tab && tab.dataset.view) {
      state.view = tab.dataset.view;
      document.querySelectorAll(".tab[data-view]").forEach(function (b) {
        var on = b.dataset.view === state.view;
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", on);
      });
      if (state.view === "saved") history.replaceState(null, "", "#saved");
      else history.replaceState(null, "", location.pathname + location.search);
      render();
      window.scrollTo({ top: 0, behavior: "smooth" });
      return;
    }

    var more = t.closest ? t.closest("[data-more]") : null;
    if (more) {
      var card = more.closest(".card");
      var open = card.classList.toggle("is-open");
      more.textContent = open ? "Show less" : "Show more";
      return;
    }

    var saveBtn = t.closest ? t.closest("[data-save]") : null;
    if (saveBtn) {
      var cid = saveBtn.closest(".card").dataset.id;
      var now;
      if (saved.has(cid)) { saved.delete(cid); now = false; }
      else { saved.add(cid); now = true; }
      writeSaved();
      saveBtn.classList.toggle("is-on", now);
      saveBtn.setAttribute("aria-pressed", now);
      saveBtn.innerHTML = '<span class="ic" aria-hidden="true">' + (now ? "★" : "☆") + "</span>" + (now ? "Saved" : "Save");
      el.tabSaved.textContent = String(saved.size);
      toast(now ? "Saved. It stays in this browser" : "Removed from saved");
      if (state.view === "saved" && !now) render();
      return;
    }

    var copyBtn = t.closest ? t.closest("[data-copy]") : null;
    if (copyBtn) {
      var pid = copyBtn.closest(".card").dataset.id;
      var p = PROMPTS.filter(function (x) { return x.id === pid; })[0];
      /* 정적 프리렌더 카드는 data.json을 못 불러와도 DOM 글자로 복사한다 */
      var text = p ? p.text : (copyBtn.closest(".card").querySelector(".card-text") || {}).textContent;
      if (!text) return;
      copyBtn.disabled = true;
      copyText(text).then(function (ok) {
        copyBtn.disabled = false;
        document.documentElement.dataset.lastCopy = ok ? pid : "";
        if (ok) {
          toast("Copied · <b>" + text.length + " chars</b>. Paste it into ChatGPT, Claude or Gemini");
          copyBtn.textContent = "Copied";
          setTimeout(function () { copyBtn.textContent = "Copy"; }, 1800);
        } else {
          toast("Your browser blocked the copy. Press and hold the prompt to copy it.", true);
        }
      });
      return;
    }
  });

  el.q.addEventListener("input", function () { state.q = el.q.value; render(); });
  el.qClear.addEventListener("click", function () {
    el.q.value = ""; state.q = ""; el.q.focus(); render();
  });
  el.reset.addEventListener("click", function () {
    state.q = ""; state.cat = "all"; state.view = "all";
    el.q.value = "";
    document.querySelectorAll(".tab[data-view]").forEach(function (b) {
      var on = b.dataset.view === "all";
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on);
    });
    history.replaceState(null, "", location.pathname);
    render();
  });
  el.emptyGo.addEventListener("click", function () {
    state.view = "all";
    document.querySelectorAll(".tab[data-view]").forEach(function (b) {
      var on = b.dataset.view === "all";
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on);
    });
    render();
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  /* ---------- offers (English only) ---------- */
  var EN_OFFERS = [
    {
      id: "solo-os",
      kicker: "PAID KIT · USD",
      badge: "$29 / $49",
      title: "AI Solo Business OS",
      desc: "Run quotes, invoices, overdue reminders and client follow-ups from one Google Sheet (Apps Script included). Standard ($29): 100 prompts, 5 Apps Script files, 10-sheet workbook. Complete ($49): adds a 26-page guide, 12 client message templates, 3 SOPs.",

      featured: true,
      images: [
        { src: "assets/offers/intl.jpg", alt: "AI Solo Business OS cover" },
        { src: "assets/offers/intl-1.jpg", alt: "100-prompt library preview" },
        { src: "assets/offers/intl-2.jpg", alt: "Google Sheets workbook preview" }
      ],
      links: [
        { label: "Gumroad $29", href: "kit_standard_gumroad", primary: true },
        { label: "Gumroad $49", href: "kit_complete_gumroad", primary: false },
        { label: "Ko-fi $29", href: "kit_standard_kofi", primary: false },
        { label: "Ko-fi $49", href: "kit_complete_kofi", primary: false },
        { label: "itch.io $29", href: "kit_standard_itch", primary: false },
        { label: "itch.io $49", href: "kit_complete_itch", primary: false }
      ]
    },
    {
      id: "wedding-diy",
      kicker: "PAID KIT · WEDDING DIY",
      badge: "$29 / $49",
      title: "AI Wedding Video 4-in-1 DIY Kit",
      desc: "Create a 60s split-screen AI wedding opener and 3-5 min reception film with soft blending, parent tribute, Save the Date & 1-click web workbook. Standard $29 / All-in-One $49.",
      featured: false,
      images: [
        { src: "assets/offers/wedding.jpg?v=20261218v3", alt: "AI Wedding Video 4-in-1 DIY Kit v3.0 cover" },
        { src: "assets/offers/wedding-1.jpg?v=20261218v3", alt: "v3.0 six-cut growth timeline preview" },
        { src: "assets/offers/wedding-2.jpg?v=20261218v3", alt: "v3.0 first meeting still" }
      ],
      links: [
        { label: "Gumroad $49", href: "wedding_allinone_gumroad", primary: true },
        { label: "Gumroad $29", href: "wedding_standard_gumroad", primary: false },
        { label: "itch.io $49", href: "wedding_allinone_itch", primary: false },
        { label: "itch.io $29", href: "wedding_standard_itch", primary: false }
      ]
    },
    {
      id: "skill",
      kicker: "FREE · CLAUDE SKILL",
      badge: "Free",
      title: "HARU PRESS AI Setup (SKILL.md)",
      desc: "The three setup rules for ChatGPT and Claude, a starter instruction block, and all 20 English prompts in one skill file.",
      featured: false,
      images: [],
      links: [
        { label: "Download SKILL.md", href: "skill_file", primary: true },
        { label: "View raw file", href: "skill_file_view", primary: false }
      ]
    },
    {
      id: "free-sample",
      kicker: "FREE · PRINTABLE",
      badge: "$0",
      title: "The Gentle Brain: 5 Free Printable Pages",
      desc: "A free 5-page PDF sample: large print word search and undated planner pages for a quiet hour.",
      featured: false,
      images: [
        { src: "assets/offers/gentle.jpg", alt: "The Gentle Brain cover" }
      ],
      links: [
        { label: "Gumroad $0", href: "free_kit_global", primary: true },
        { label: "itch.io $0", href: "free_kit_itch", primary: false }
      ]
    },
    {
      id: "gentle",
      kicker: "ENGLISH · PRINTABLE",
      badge: "$7.99 / $19.99",
      title: "The Gentle Brain",
      desc: "30 printable activity and planner pages ($7.99) or the Complete Collection, 115 pages ($19.99). Large print for a quiet hour.",
      featured: false,
      images: [
        { src: "assets/offers/gentle.jpg", alt: "The Gentle Brain cover" },
        { src: "assets/offers/gentle-1.jpg", alt: "Inside pages preview" },
        { src: "assets/offers/gentle-2.jpg", alt: "Planner page preview" }
      ],
      links: [
        { label: "Gumroad $7.99", href: "gentle_basic_gumroad", primary: true },
        { label: "Gumroad $19.99", href: "gentle_complete_gumroad", primary: false },
        { label: "itch.io $7.99", href: "gentle_basic_itch", primary: false },
        { label: "itch.io $19.99", href: "gentle_complete_itch", primary: false }
      ]
    },
    {
      id: "solo-book",
      kicker: "ENGLISH · FIELD MANUAL",
      badge: "$14.99",
      title: "The Solo Operating System",
      desc: "A 30-Day Field Manual for One-Person Builders. 48 pages: 4 systems, a 30-day protocol and 5 worksheets.",
      featured: false,
      images: [
        { src: "assets/offers/solo.jpg", alt: "The Solo Operating System cover" },
        { src: "assets/offers/solo-1.jpg", alt: "Chapter preview" },
        { src: "assets/offers/solo-2.jpg", alt: "Worksheet preview" }
      ],
      links: [
        { label: "Gumroad $14.99", href: "solo_book_gumroad", primary: true },
        { label: "itch.io $14.99", href: "solo_book_itch", primary: false }
      ]
    },
    {
      id: "kids",
      kicker: "ENGLISH · AGES 4-8",
      badge: "$9.99",
      title: "Kids Early Math, Tracing & Coloring Workbook",
      desc: "52 printable pages: US Letter and A4 sizes, answer key and certificate included.",
      featured: false,
      images: [
        { src: "assets/offers/kids.jpg", alt: "Kids workbook cover" },
        { src: "assets/offers/kids-1.jpg", alt: "Kids workbook inside page 1" },
        { src: "assets/offers/kids-2.jpg", alt: "Kids workbook inside page 2" }
      ],
      links: [
        { label: "Gumroad $9.99", href: "kids_workbook_gumroad", primary: true },
        { label: "itch.io $9.99", href: "kids_workbook_itch", primary: false }
      ]
    },
    {
      id: "storybook",
      kicker: "ENGLISH · AGES 3-7",
      badge: "$9.99",
      title: "Olive the Little Owl and the Big Night Sky",
      desc: "A 32-page bedtime picture book plus coloring and activity pages. US Letter and A4 sizes, 300 DPI.",
      featured: false,
      images: [
        { src: "assets/offers/story.jpg", alt: "Olive the Little Owl cover" },
        { src: "assets/offers/story-1.jpg", alt: "Story page preview" },
        { src: "assets/offers/story-2.jpg", alt: "Activity page preview" }
      ],
      links: [
        { label: "Gumroad $9.99", href: "storybook_gumroad", primary: true },
        { label: "itch.io $9.99", href: "storybook_itch", primary: false }
      ]
    },
    {
      id: "wall-art",
      kicker: "ENGLISH · PRINTABLE",
      badge: "$12.99",
      title: "Minimalist Printable Wall Art Bundle",
      desc: "6 designs, 5 sizes, 300 DPI PNG plus vector PDF. 60 print files.",
      featured: false,
      images: [
        { src: "assets/offers/wall-art.jpg", alt: "Wall art bundle cover" },
        { src: "assets/offers/wall-art-1.jpg", alt: "Wall art layout preview" },
        { src: "assets/offers/wall-art-2.jpg", alt: "Wall art size preview" }
      ],
      links: [
        { label: "Gumroad $12.99", href: "wall_art_gumroad", primary: true },
        { label: "itch.io $12.99", href: "wall_art_itch", primary: false }
      ]
    }
  ];

  function hrefOf(key) {
    if (key === "skill_file") return SKILL_HREF;
    if (key === "skill_file_view") return SKILL_HREF;
    return link(key);
  }

  function renderOffers() {
    el.offers.innerHTML = EN_OFFERS.map(function (o) {
      var links = (o.links || []).map(function (l) {
        var href = hrefOf(l.href);
        if (!href) return "";
        var cls = l.primary ? "btn btn-navy" : "btn btn-light";
        var extra = (l.href === "skill_file") ? ' download="haru-press-ai-setup-SKILL.md"' : "";
        var blank = (l.href === "skill_file") ? "" : ' target="_blank" rel="noopener"';
        return '<a class="' + cls + '" href="' + esc(href) + '"' + blank + extra + '>' + esc(l.label) + "</a>";
      }).join("");
      var imgs = o.images || [];
      var media = "";
      if (imgs.length) {
        var main = imgs[0];
        var thumbs = imgs.slice(1, 3).map(function (im) {
          return '<img src="' + esc(im.src) + '" alt="' + esc(im.alt || "") + '" loading="lazy">';
        }).join("");
        media = '<figure class="offer-media">' +
          '<img class="offer-cover" src="' + esc(main.src) + '" alt="' + esc(main.alt || o.title) + '" loading="lazy" width="800" height="450">' +
          (thumbs ? '<div class="offer-thumbs">' + thumbs + "</div>" : "") +
          "</figure>";
      }
      return '<article class="offer' + (o.featured ? " is-featured" : "") + '">' +
        media +
        '<div class="offer-body">' +
          '<p class="offer-kicker">' + esc(o.kicker) + "</p>" +
          '<p class="offer-badge">' + esc(o.badge) + "</p>" +
          "<h3>" + esc(o.title) + "</h3>" +
          "<p>" + esc(o.desc) + "</p>" +
          '<div class="offer-links">' + links + "</div>" +
        "</div>" +
        "</article>";
    }).join("");

    var mail = link("email");
    if (mail) {
      el.inquiry.innerHTML = '<a class="btn btn-navy" href="mailto:' + esc(mail) +
        '?subject=' + encodeURIComponent("Question about a HARU PRESS kit") + '">Email us</a>';
    }
  }

  function skeleton() {
    el.grid.innerHTML = '<div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div>';
  }

  function boot() {
    /* grid에는 빌드 시 심은 정적 카드가 이미 있어서 스켈레톤으로 지우지 않는다(점진적 향상) */
    if (location.hash === "#saved") {
      state.view = "saved";
      document.querySelectorAll(".tab[data-view]").forEach(function (b) {
        var on = b.dataset.view === "saved";
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", on);
      });
    }
    el.footStamp.textContent = "updated 2026.12.27";

    fetch("data.json", { cache: "no-cache" })
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then(function (d) {
        DATA = d;
        PROMPTS = d.prompts.filter(function (p) { return p.lang === "en"; });
        if (d.brand && d.brand.updated) {
          el.footStamp.textContent = "updated " + d.brand.updated.replace(/-/g, ".");
        }
        document.documentElement.dataset.prompts = String(PROMPTS.length);
        renderOffers();
        render();
      })
      .catch(function (err) {
        /* 정적 카드·FAQ는 이미 화면에 있으므로 지우지 않고 알림만 띄운다 */
        if (el.toast) toast("Could not refresh the list. The static prompts and copy buttons still work.", true);
        console.error(err);
      });
  }

  boot();
})();
