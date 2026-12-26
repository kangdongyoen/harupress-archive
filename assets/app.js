/* HARU PRESS archive · app.js
   데이터는 data.json 한 곳. 링크·크몽 URL·쿠팡 링크는 그 파일에서만 바꾼다. */
(function () {
  "use strict";

  var SAVE_KEY = "harupress.saved.v2";  /* v2: 2026-12-17 프롬프트 전면 교체. 예전 저장 id가 다른 카드에 붙지 않게 키를 올렸다 */
  var DATA = null;
  var state = { q: "", cat: "all", lang: "all", view: "all" };
  var saved = new Set(readSaved());

  var el = {
    grid: document.getElementById("grid"),
    empty: document.getElementById("empty"),
    emptyGo: document.getElementById("emptyGo"),
    count: document.getElementById("resultCount"),
    reset: document.getElementById("resetBtn"),
    q: document.getElementById("q"),
    qClear: document.getElementById("qClear"),
    catChips: document.getElementById("catChips"),
    langChips: document.getElementById("langChips"),
    tabSaved: document.getElementById("tabSavedCount"),
    toast: document.getElementById("toast"),
    offers: document.getElementById("offerGrid"),
    inquiry: document.getElementById("inquiryActions"),
    kmong: document.getElementById("kmongList"),
    kmongLive: document.getElementById("kmongLive"),
    kmongBlock: document.getElementById("kmongBlock"),
    coupang: document.getElementById("coupangBlock"),
    footStamp: document.getElementById("footStamp")
  };

  /* storage (실패해도 앱이 죽지 않게) */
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

  /* helpers */
  function norm(s) {
    return String(s || "").toLowerCase().replace(/\s+/g, " ").trim();
  }
  function compact(s) { return norm(s).replace(/\s/g, ""); }
  function catOf(id) {
    for (var i = 0; i < DATA.categories.length; i++) {
      if (DATA.categories[i].id === id) return DATA.categories[i];
    }
    return { id: id, ko: id, en: id };
  }
  function link(key) { return (DATA.links && DATA.links[key]) || null; }

  function toast(msg, warn) {
    el.toast.innerHTML = msg;
    el.toast.classList.toggle("is-warn", !!warn);
    el.toast.classList.add("is-on");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.toast.classList.remove("is-on"); }, 2600);
  }

  /* search / filter */
  function matches(p) {
    if (state.cat !== "all" && p.cat !== state.cat) return false;
    if (state.lang !== "all" && p.lang !== state.lang) return false;
    return true;
  }
  function hitsQuery(p) {
    if (!state.q) return true;
    var hay = compact(p.title + " " + p.text + " " + p.tag + " " +
      catOf(p.cat).ko + " " + catOf(p.cat).en);
    var terms = compact(state.q).split(" ").filter(Boolean);
    for (var i = 0; i < terms.length; i++) {
      if (hay.indexOf(terms[i]) === -1) return false;
    }
    return true;
  }
  function visible() {
    var out = DATA.prompts.filter(function (p) {
      if (state.view === "saved" && !saved.has(p.id)) return false;
      return matches(p) && hitsQuery(p);
    });
    return out;
  }

  /* chips */
  function renderChips() {
    var base = DATA.prompts.filter(function (p) {
      return (state.lang === "all" || p.lang === state.lang) && hitsQuery(p);
    });

    var total = base.length;
    var html = chipHtml("all", "전체", total, state.cat === "all");
    DATA.categories.forEach(function (c) {
      var n = base.filter(function (p) { return p.cat === c.id; }).length;
      if (!n && state.cat !== c.id) return;
      html += chipHtml(c.id, c.ko, n, state.cat === c.id);
    });
    el.catChips.innerHTML = html;

    var ko = DATA.prompts.filter(function (p) { return p.lang === "ko" && hitsQuery(p); }).length;
    var en = DATA.prompts.filter(function (p) { return p.lang === "en" && hitsQuery(p); }).length;
    el.langChips.innerHTML =
      langChip("all", "전체 언어", ko + en) +
      langChip("ko", "한국어", ko) +
      langChip("en", "English", en);
  }
  function chipHtml(id, label, n, on) {
    return '<button type="button" class="chip' + (on ? " is-on" : "") +
      '" data-cat="' + id + '" aria-pressed="' + on + '">' + label +
      " <b>" + n + "</b></button>";
  }
  function langChip(id, label, n) {
    var on = state.lang === id;
    return '<button type="button" class="chip chip--lang' + (on ? " is-on" : "") +
      '" data-lang="' + id + '" aria-pressed="' + on + '">' + label +
      " <b>" + n + "</b></button>";
  }

  /* cards */
  function promoHtml() {
    return '' +
      '<div class="feed-promo">' +
        '<div><h3>마음에 든 게 있으면 키트로</h3>' +
        '<p>이 아카이브의 무료 프롬프트는 50개(한국어 30 · English 20)입니다. 유료 키트는 영문 프롬프트 100개와 구글시트·워크북, 인쇄용 워크북·전자책이고, 한국어 업무 자동화 세팅은 크몽에서 판매 중입니다.</p></div>' +
        '<div class="promo-actions">' +
          '<a class="btn btn-brass" href="' + (link("free_kit_kr") || "#offers") + '" target="_blank" rel="noopener">무료 9쪽 PDF 받기</a>' +
          '<a class="btn btn-outline" href="#offers">키트 전체 보기</a>' +
        '</div>' +
      '</div>';
  }

  function cardHtml(p) {
    var c = catOf(p.cat);
    var isSaved = saved.has(p.id);
    var langLabel = p.lang === "ko" ? "KO" : "EN";
    return '' +
      '<article class="card" data-id="' + p.id + '">' +
        '<div class="card-top"><span class="cat">' + c.ko + '</span>' +
          '<span class="lang">' + langLabel + '</span></div>' +
        '<h3 class="card-title">' + esc(p.title) + '</h3>' +
        '<p class="card-tag">' + esc(p.tag || "") + '</p>' +
        '<div class="card-body"><p class="card-text">' + esc(p.text) + '</p></div>' +
        '<button type="button" class="card-more" data-more>펼치기</button>' +
        '<div class="card-foot">' +
          '<button type="button" class="btn btn-copy" data-copy>복사</button>' +
          '<button type="button" class="btn btn-save' + (isSaved ? " is-on" : "") + '" data-save aria-pressed="' + isSaved + '">' +
            '<span class="ic" aria-hidden="true">' + (isSaved ? "★" : "☆") + '</span>' + (isSaved ? "저장됨" : "저장") +
          '</button>' +
        '</div>' +
        '<p class="card-src">' + esc(p.src) + '</p>' +
      '</article>';
  }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }

  function render() {
    if (!DATA) return;
    renderChips();

    var list = visible();
    var total = DATA.prompts.length;

    var html = "";
    list.forEach(function (p, i) {
      html += cardHtml(p);
      if (i === 5 && state.view === "all" && list.length > 7) html += promoHtml();
    });

    if (state.view === "saved") {
      el.grid.innerHTML = html;
      showEmpty(list.length === 0);
    } else {
      el.grid.innerHTML = html;
      showEmpty(list.length === 0 && (state.q !== "" || state.cat !== "all" || state.lang !== "all"));
    }

    el.count.innerHTML = state.view === "saved"
      ? "저장함 <b>" + list.length + "</b>개"
      : "전체 <b>" + total + "</b>개 중 <b>" + list.length + "</b>개";

    var dirty = state.q !== "" || state.cat !== "all" || state.lang !== "all";
    el.reset.hidden = !dirty;
    el.qClear.hidden = state.q === "";
    el.tabSaved.textContent = String(saved.size);
  }

  function showEmpty(on) {
    el.empty.hidden = !on;
    if (!on) return;
    var emptyTitle = el.empty.querySelector(".empty-title");
    var emptySub = el.empty.querySelector(".empty-sub");
    if (state.view === "saved") {
      emptyTitle.textContent = "아직 저장한 프롬프트가 없습니다.";
      emptySub.innerHTML = "카드의 <strong>저장</strong>을 누르면 이 브라우저에 남습니다. 로그인 없이, 다음에 열어도 그대로.";
    } else {
      emptyTitle.textContent = "조건에 맞는 프롬프트가 없습니다.";
      emptySub.innerHTML = "검색어를 줄이거나 필터를 초기화해 보세요. 예: <strong>후킹</strong>, <strong>웹앱</strong>, <strong>요약</strong>.";
    }
  }

  /* actions */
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
      if (chip.dataset.lang !== undefined) state.lang = chip.dataset.lang;
      render();
      return;
    }

    var tab = t.closest ? t.closest(".tab") : null;
    if (tab) {
      state.view = tab.dataset.view;
      document.querySelectorAll(".tab").forEach(function (b) {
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
      more.textContent = open ? "접기" : "펼치기";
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
      saveBtn.innerHTML = '<span class="ic" aria-hidden="true">' + (now ? "★" : "☆") + "</span>" + (now ? "저장됨" : "저장");
      el.tabSaved.textContent = String(saved.size);
      toast(now ? "저장했습니다 · 이 브라우저에 남습니다" : "저장을 해제했습니다");
      if (state.view === "saved" && !now) render();
      return;
    }

    var copyBtn = t.closest ? t.closest("[data-copy]") : null;
    if (copyBtn) {
      var pid = copyBtn.closest(".card").dataset.id;
      var p = DATA ? DATA.prompts.filter(function (x) { return x.id === pid; })[0] : null;
      /* 정적 프리렌더 카드는 data.json을 못 불러와도 DOM 글자로 복사한다 */
      var text = p ? p.text : (copyBtn.closest(".card").querySelector(".card-text") || {}).textContent;
      if (!text) return;
      copyBtn.disabled = true;
      copyText(text).then(function (ok) {
        copyBtn.disabled = false;
        document.documentElement.dataset.lastCopy = ok ? pid : "";
        if (ok) {
          toast("복사했습니다 · <b>" + text.length + "자</b>. ChatGPT·Claude·Gemini에 붙여넣으세요");
          copyBtn.textContent = "복사됨";
          setTimeout(function () { copyBtn.textContent = "복사"; }, 1800);
        } else {
          toast("브라우저가 복사를 막았습니다. 프롬프트를 길게 눌러 직접 복사해 주세요.", true);
        }
      });
      return;
    }
  });

  el.q.addEventListener("input", function () {
    state.q = el.q.value;
    render();
  });
  el.qClear.addEventListener("click", function () {
    el.q.value = "";
    state.q = "";
    el.q.focus();
    render();
  });
  el.reset.addEventListener("click", function () {
    state.q = ""; state.cat = "all"; state.lang = "all"; state.view = "all";
    el.q.value = "";
    document.querySelectorAll(".tab").forEach(function (b) {
      var on = b.dataset.view === "all";
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on);
    });
    history.replaceState(null, "", location.pathname);
    render();
  });
  el.emptyGo.addEventListener("click", function () {
    state.view = "all";
    document.querySelectorAll(".tab").forEach(function (b) {
      var on = b.dataset.view === "all";
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on);
    });
    render();
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  /* offers / inquiry / kmong / coupang */
  function renderOffers() {
    el.offers.innerHTML = (DATA.offers || []).map(function (o) {
      var links = (o.links || []).map(function (l) {
        var href = link(l.href);
        if (!href) return "";
        var cls = l.primary ? "btn btn-navy" : "btn btn-light";
        return '<a class="' + cls + '" href="' + esc(href) + '" target="_blank" rel="noopener">' + esc(l.label) + "</a>";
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
    var kmongProfile = link("kmong_profile");
    var acts = "";
    if (mail) acts += '<a class="btn btn-navy" href="mailto:' + esc(mail) + '?subject=' +
      encodeURIComponent("AI 프롬프트·세팅 상담 문의") + '">이메일로 문의</a>';
    if (kmongProfile) acts += '<a class="btn btn-light" href="' + esc(kmongProfile) + '" target="_blank" rel="noopener">크몽 프로필</a>';
    el.inquiry.innerHTML = acts;
  }

  function renderKmong() {
    var rows = DATA.kmong || [];
    if (!rows.length) { el.kmongBlock.hidden = true; return; }
    var live = rows.filter(function (r) { return !!r.url; });
    var pending = rows.filter(function (r) { return !r.url; });
    if (el.kmongLive) {
      var liveCount = document.getElementById("kmongLiveCount");
      if (liveCount) liveCount.textContent = live.length + "종";
      el.kmongLive.innerHTML = live.map(function (r) {
        return '<div class="kmong-live-card">' +
          '<div class="kmong-live-copy">' +
            '<span class="k-no">' + esc(r.no) + ' · 판매 중</span>' +
            '<h4>' + esc(r.title) + '</h4>' +
            '<p class="k-meta">크몽에서 바로 주문·결제할 수 있습니다. 원화 결제 · 서비스 번호 ' + esc(r.no) +
              (r.note ? ' · ' + esc(r.note) : '') + '</p>' +
          '</div>' +
          '<span class="k-price">' + esc(r.price) + '</span>' +
          '<a class="btn btn-brass" href="' + esc(r.url) + '" target="_blank" rel="noopener">크몽에서 보기 →</a>' +
        '</div>';
      }).join("");
    }
    el.kmong.innerHTML = pending.map(function (r) {
      return "<li><span class=\"no\">" + esc(r.no) + "</span>" + esc(r.title) +
        '<span class="pr">' + esc(r.price) + "</span></li>";
    }).join("");
  }

  function renderCoupang() {
    var cp = DATA.coupang;
    if (!cp || !cp.items || !cp.items.length) { el.coupang.hidden = true; return; }
    el.coupang.hidden = false;
    el.coupang.innerHTML = "<h3>" + esc(cp.title || "쿠팡 추천") + "</h3>" +
      '<p class="offer-kicker">' + esc(cp.note || "파트너스 링크") + "</p>" +
      '<div class="coupang-grid">' + cp.items.map(function (it) {
        return '<a class="coupang-item" href="' + esc(it.url) + '" target="_blank" rel="nofollow sponsored noopener">' +
          "<b>" + esc(it.name) + "</b>" + esc(it.price || "") + "</a>";
      }).join("") + "</div>";
  }

  /* boot */
  function skeleton() {
    el.grid.innerHTML = '<div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div>' +
      '<div class="skeleton"></div>';
  }

  function boot() {
    /* grid에는 빌드 시 심은 정적 카드가 이미 있어서 스켈레톤으로 지우지 않는다(점진적 향상) */
    if (location.hash === "#saved") {
      state.view = "saved";
      document.querySelectorAll(".tab").forEach(function (b) {
        var on = b.dataset.view === "saved";
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", on);
      });
    }
    el.footStamp.textContent = "updated " + "2026.12.27";

    fetch("data.json", { cache: "no-cache" })
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then(function (d) {
        DATA = d;
        if (d.brand && d.brand.updated) {
          el.footStamp.textContent = "updated " + d.brand.updated.replace(/-/g, ".");
        }
        var expected = (d.meta && (d.meta.count_ko + d.meta.count_en)) || null;
        document.documentElement.dataset.prompts = String(d.prompts.length);
        if (expected && expected !== d.prompts.length) {
          console.warn("prompt count mismatch", expected, d.prompts.length);
        }
        renderOffers();
        renderKmong();
        renderCoupang();
        render();
      })
      .catch(function (err) {
        /* 정적 카드·FAQ는 이미 화면에 있으므로 지우지 않고 알림만 띄운다 */
        if (el.toast) toast("목록을 새로 불러오지 못했습니다. 화면의 정적 목록과 복사는 그대로 쓸 수 있습니다.", true);
        console.error(err);
      });
  }

  boot();
})();
