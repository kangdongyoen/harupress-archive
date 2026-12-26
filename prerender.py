# -*- coding: utf-8 -*-
"""HARU PRESS 아카이브 정적 프리렌더 (2026-12-27).

`data.json`을 읽어 index.html · en.html · sitemap.xml · robots.txt 를 갱신하고,
lead-webapp/index.html 을 포함해 정적 본문·금지어·짝대기 자동 검사를 한다.

    python3 prerender.py        # 단독 실행
    python3 build_data.py       # data.json 생성 뒤 이 파일을 자동 호출

HTML 쪽은 `<!--P:이름--> ... <!--/P:이름-->` 표시 사이만 바꾼다(나머지 뼈대·헤드·본문 문구는 사람이 관리).
JS(assets/app.js · assets/en.js)는 첫 화면에서 이 정적 카드·오퍼·크몽 목록을 그대로 다시 그리므로
로드 뒤 검색·필터·복사·저장 동작은 프리렌더 이전과 같다.
"""
import json
import os
import re
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://kangdongyoen.github.io/harupress-archive/"

FORBIDDEN = ["시공", "견적", "발주", "인테리어", "현장", "루센트", "미수금"]
FORBIDDEN_LUCENT = ["루센트", "LUCENT", "Lucent", "인테리어"]
DASH_RE = re.compile("[\u2014\u2013\u2015\u2500]")

# en.js 의 CAT_LABEL 과 같은 값
CAT_LABEL_EN = {
    "formula": "Prompt craft",
    "build": "Build & web apps",
    "tools": "GitHub & free tools",
    "content": "Writing & content",
    "research": "Work & research",
}

# 본문 FAQ 7문항 (seo_geo_strategy_20261227.md 3.1 3단계). 날짜는 data.json brand.updated 로 채운다.
FAQ_KO = [
    ("이 사이트의 AI 프롬프트는 무료인가요?",
     "네. 프롬프트 50개는 로그인 없이 무료로 복사해 쓸 수 있습니다. 유료 전자책·키트는 크몽과 Gumroad에서 따로 판매하며, 무료 9쪽 맛보기 키트는 이메일만 있으면 받을 수 있습니다."),
    ("ChatGPT, Claude, Gemini 중 어디에 붙여도 되나요?",
     "세 도구 모두에 붙여 쓸 수 있습니다. 프롬프트는 역할, 입력, 규칙, 출력 네 블록으로 되어 있어 대화형 AI라면 어디서든 같은 구조로 동작합니다."),
    ("프롬프트를 내 상황에 맞게 바꾸려면 무엇을 고치면 되나요?",
     "각 카드 맨 아래의 '주제와 아는 정보' 칸에 내 자료를 넣고, [입력]의 빈칸만 바꾸면 됩니다. 결과가 아쉬우면 [규칙]에 조건을 한 줄 더해 다시 요청합니다."),
    ("한국어 프롬프트와 English 프롬프트는 무엇이 다른가요?",
     "한국어 30개와 영어 20개가 각각 5개 분야(프롬프트 공식, 도구·웹앱 제작, GitHub·무료툴, 글쓰기·콘텐츠, 업무·리서치)에 나뉘어 있습니다. 한국어는 분야마다 6개, 영어는 분야마다 4개입니다."),
    ("무료 맛보기 키트(9쪽 PDF)에는 무엇이 들어 있나요?",
     "유튜브·릴스 훅 문형 5종, 1인 사업 AI 세팅 체크리스트, 상세페이지 카피 프롬프트 3종, 판매 중인 상품 안내를 담은 9쪽 PDF입니다. 이메일만 있으면 받을 수 있습니다."),
    ("프롬프트로 만든 결과물을 상업적으로 써도 되나요?",
     "프롬프트 자체는 자유롭게 복사해 쓰셔도 됩니다. 다만 소개한 오픈소스 도구는 저장소마다 라이선스가 다르니 설치 전에 최신 문서를 확인하고, AI가 만든 숫자와 고유명사는 그대로 쓰지 말고 확인하세요."),
    ("언제 기준 자료인가요?",
     "{date_ko} 기준으로 정리했습니다. 프롬프트·가격·링크가 바뀌면 이 페이지와 하단의 업데이트 날짜를 함께 고칩니다."),
]

FAQ_EN = [
    ("Are the AI prompts on this site free?",
     "Yes. All 20 English prompts on this page are free to copy without login, and the Korean page has 30 more. Paid ebooks are sold on Kmong, and English kits on Gumroad, Ko-fi and itch.io. The Claude Skill (.md) on this page is a free download."),
    ("Can I paste these prompts into ChatGPT, Claude or Gemini?",
     "Yes. Every prompt uses the same Role, Input, Rules and Output structure, so it works in any chat AI."),
    ("How do I adapt a prompt to my own situation?",
     "Replace the bracketed placeholders in Input with your own material, and keep or edit the rules. If the result is weak, add one more line to Rules and run it again."),
    ("What is the difference between the Korean and English prompts?",
     "The Korean page has 30 prompts and this English page has 20, across the same five categories: prompt craft, build and web apps, GitHub and free tools, writing and content, and work and research. Korean has 6 per category, English has 4."),
    ("What is in the free Claude Skill (SKILL.md)?",
     "One SKILL.md file with three setup rules for ChatGPT and Claude, a starter instruction block, and all 20 English prompts from this page. Drop it into Claude Code, a folder based skill runner, or paste it into any chat."),
    ("Can I use the output commercially?",
     "You can copy and use the prompts freely. Each open source tool mentioned has its own license, so check the repository's current docs before installing, and verify any number or name an AI gives you before publishing."),
    ("When was this page last updated?",
     "December 27, 2026. When prompts, prices or links change, this page and the date in the footer are updated together."),
]


# ---------------------------------------------------------------- helpers
def esc(s):
    """app.js / en.js 의 esc() 와 같은 치환."""
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;").replace("'", "&#39;"))


def date_ko(updated):
    y, m, d = updated.split("-")
    return "%s년 %d월 %d일" % (y, int(m), int(d))


def date_en(updated):
    months = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"]
    y, m, d = updated.split("-")
    return "%s %d, %s" % (months[int(m) - 1], int(d), y)


# ---------------------------------------------------------------- cards (app.js / en.js 와 같은 마크업)
def card_ko(p, cats):
    c = cats[p["cat"]]
    lang_label = "KO" if p["lang"] == "ko" else "EN"
    return (
        '<article class="card" data-id="' + esc(p["id"]) + '">'
        '<div class="card-top"><span class="cat">' + esc(c["ko"]) + '</span>'
        '<span class="lang">' + lang_label + '</span></div>'
        '<h3 class="card-title">' + esc(p["title"]) + '</h3>'
        '<p class="card-tag">' + esc(p["tag"]) + '</p>'
        '<div class="card-body"><p class="card-text">' + esc(p["text"]) + '</p></div>'
        '<button type="button" class="card-more" data-more>펼치기</button>'
        '<div class="card-foot">'
        '<button type="button" class="btn btn-copy" data-copy>복사</button>'
        '<button type="button" class="btn btn-save" data-save aria-pressed="false">'
        '<span class="ic" aria-hidden="true">☆</span>저장</button>'
        '</div>'
        '<p class="card-src">' + esc(p["src"]) + '</p>'
        '</article>'
    )


def card_en(p):
    return (
        '<article class="card" data-id="' + esc(p["id"]) + '">'
        '<div class="card-top"><span class="cat">' + esc(CAT_LABEL_EN[p["cat"]]) + '</span>'
        '<span class="lang">EN</span></div>'
        '<h3 class="card-title">' + esc(p["title"]) + '</h3>'
        '<p class="card-tag">' + esc(p["tag"]) + '</p>'
        '<div class="card-body"><p class="card-text">' + esc(p["text"]) + '</p></div>'
        '<button type="button" class="card-more" data-more>Show more</button>'
        '<div class="card-foot">'
        '<button type="button" class="btn btn-copy" data-copy>Copy</button>'
        '<button type="button" class="btn btn-save" data-save aria-pressed="false">'
        '<span class="ic" aria-hidden="true">☆</span>Save</button>'
        '</div>'
        '<p class="card-src">' + esc(p["src"]) + '</p>'
        '</article>'
    )


def promo_ko(data):
    href = data["links"].get("free_kit_kr") or "#offers"
    return (
        '<div class="feed-promo">'
        '<div><h3>마음에 든 게 있으면 키트로</h3>'
        '<p>이 아카이브의 무료 프롬프트는 50개(한국어 30 · English 20)입니다. 유료 키트는 영문 프롬프트 100개와 구글시트·워크북, 인쇄용 워크북·전자책이고, 한국어 업무 자동화 세팅은 크몽에서 판매 중입니다.</p></div>'
        '<div class="promo-actions">'
        '<a class="btn btn-brass" href="' + esc(href) + '" target="_blank" rel="noopener">무료 9쪽 PDF 받기</a>'
        '<a class="btn btn-outline" href="#offers">키트 전체 보기</a>'
        '</div>'
        '</div>'
    )


def promo_en():
    return (
        '<div class="feed-promo">'
        '<div><h3>Liked a prompt? Take the whole system</h3>'
        '<p>This page holds 20 English prompts. The AI Solo Business OS adds a Google Sheet and Apps Script setup for quotes, invoices, overdue reminders and client follow-ups, a 100-prompt library and a 10-sheet workbook.</p></div>'
        '<div class="promo-actions">'
        '<a class="btn btn-brass" href="assets/skills/haru-press-ai-setup/SKILL.md" download="haru-press-ai-setup-SKILL.md">Free Claude Skill (.md)</a>'
        '<a class="btn btn-outline" href="#offers">Paid kit: $29 / $49</a>'
        '</div>'
        '</div>'
    )


def grid_ko(data):
    cats = {c["id"]: c for c in data["categories"]}
    prompts = data["prompts"]
    parts = []
    for i, p in enumerate(prompts):
        parts.append(card_ko(p, cats))
        if i == 5 and len(prompts) > 7:
            parts.append(promo_ko(data))
    return "\n".join(parts)


def grid_en(data):
    prompts = [p for p in data["prompts"] if p["lang"] == "en"]
    parts = []
    for i, p in enumerate(prompts):
        parts.append(card_en(p))
        if i == 5 and len(prompts) > 7:
            parts.append(promo_en())
    return "\n".join(parts)


# ---------------------------------------------------------------- chips / counts
def chip_html(cid, label, n, on):
    return ('<button type="button" class="chip' + (" is-on" if on else "") +
            '" data-cat="' + cid + '" aria-pressed="' + ("true" if on else "false") + '">' +
            label + ' <b>' + str(n) + '</b></button>')


def lang_chip_html(cid, label, n, on):
    return ('<button type="button" class="chip chip--lang' + (" is-on" if on else "") +
            '" data-lang="' + cid + '" aria-pressed="' + ("true" if on else "false") + '">' +
            label + ' <b>' + str(n) + '</b></button>')


def chips_ko(data):
    prompts = data["prompts"]
    total = len(prompts)
    html = chip_html("all", "전체", total, True)
    for c in data["categories"]:
        n = sum(1 for p in prompts if p["cat"] == c["id"])
        html += chip_html(c["id"], c["ko"], n, False)
    ko = sum(1 for p in prompts if p["lang"] == "ko")
    en = sum(1 for p in prompts if p["lang"] == "en")
    langs = (lang_chip_html("all", "전체 언어", total, True) +
             lang_chip_html("ko", "한국어", ko, False) +
             lang_chip_html("en", "English", en, False))
    return html, langs


def chips_en(data):
    prompts = [p for p in data["prompts"] if p["lang"] == "en"]
    total = len(prompts)
    html = chip_html("all", "All", total, True)
    for cid in ["formula", "build", "tools", "content", "research"]:
        n = sum(1 for p in prompts if p["cat"] == cid)
        html += chip_html(cid, CAT_LABEL_EN[cid], n, False)
    return html


# ---------------------------------------------------------------- offers (한국어 페이지)
def offers_ko(data):
    out = []
    links_map = data["links"]
    for o in data.get("offers", []):
        link_parts = []
        for l in o.get("links", []):
            href = links_map.get(l["href"])
            if not href:
                continue
            cls = "btn btn-navy" if l.get("primary") else "btn btn-light"
            link_parts.append('<a class="' + cls + '" href="' + esc(href) +
                              '" target="_blank" rel="noopener">' + esc(l["label"]) + '</a>')
        links = "".join(link_parts)
        imgs = o.get("images") or []
        media = ""
        if imgs:
            main = imgs[0]
            thumbs = "".join(
                '<img src="' + esc(im["src"]) + '" alt="' + esc(im.get("alt", "")) + '" loading="lazy">'
                for im in imgs[1:3])
            media = ('<figure class="offer-media">'
                     '<img class="offer-cover" src="' + esc(main["src"]) + '" alt="' +
                     esc(main.get("alt") or o["title"]) + '" loading="lazy" width="800" height="450">' +
                     ('<div class="offer-thumbs">' + thumbs + '</div>' if thumbs else "") +
                     '</figure>')
        out.append(
            '<article class="offer' + (" is-featured" if o.get("featured") else "") + '">' +
            media +
            '<div class="offer-body">' +
            '<p class="offer-kicker">' + esc(o["kicker"]) + '</p>' +
            '<p class="offer-badge">' + esc(o["badge"]) + '</p>' +
            '<h3>' + esc(o["title"]) + '</h3>' +
            '<p>' + esc(o["desc"]) + '</p>' +
            '<div class="offer-links">' + links + '</div>' +
            '</div></article>')
    return "\n".join(out)


def inquiry_ko(data):
    acts = ""
    mail = data["links"].get("email")
    kmong_profile = data["links"].get("kmong_profile")
    if mail:
        acts += ('<a class="btn btn-navy" href="mailto:' + esc(mail) + '?subject=' +
                 quote("AI 프롬프트·세팅 상담 문의") + '">이메일로 문의</a>')
    if kmong_profile:
        acts += ('<a class="btn btn-light" href="' + esc(kmong_profile) +
                 '" target="_blank" rel="noopener">크몽 프로필</a>')
    return acts


def kmong_blocks(data):
    rows = data.get("kmong", [])
    live = [r for r in rows if r.get("url")]
    pending = [r for r in rows if not r.get("url")]
    live_html = []
    for r in live:
        meta = ('크몽에서 바로 주문·결제할 수 있습니다. 원화 결제 · 서비스 번호 ' + esc(r["no"]) +
                (" · " + esc(r["note"]) if r.get("note") else ""))
        live_html.append(
            '<div class="kmong-live-card">'
            '<div class="kmong-live-copy">'
            '<span class="k-no">' + esc(r["no"]) + ' · 판매 중</span>'
            '<h4>' + esc(r["title"]) + '</h4>'
            '<p class="k-meta">' + meta + '</p>'
            '</div>'
            '<span class="k-price">' + esc(r["price"]) + '</span>'
            '<a class="btn btn-brass" href="' + esc(r["url"]) + '" target="_blank" rel="noopener">크몽에서 보기 →</a>'
            '</div>')
    pending_html = []
    for r in pending:
        pending_html.append(
            '<li><span class="no">' + esc(r["no"]) + '</span>' + esc(r["title"]) +
            '<span class="pr">' + esc(r["price"]) + '</span></li>')
    return "\n".join(live_html), "\n".join(pending_html), str(len(live)) + "종"


# ---------------------------------------------------------------- FAQ / about
def faq_ko_html(updated):
    dk = date_ko(updated)
    parts = ['<section class="faq" id="faq" aria-labelledby="faq-title">',
             '  <div class="wrap">',
             '    <h2 id="faq-title">자주 묻는 질문</h2>']
    for q, a in FAQ_KO:
        parts.append('    <h3>' + esc(q) + '</h3>')
        parts.append('    <p>' + esc(a.replace("{date_ko}", dk)) + '</p>')
    parts += ['  </div>', '</section>']
    return "\n".join(parts)


def faq_en_html():
    parts = ['<section class="faq" id="faq" aria-labelledby="faq-title">',
             '  <div class="wrap">',
             '    <h2 id="faq-title">Frequently asked questions</h2>']
    for q, a in FAQ_EN:
        parts.append('    <h3>' + esc(q) + '</h3>')
        parts.append('    <p>' + esc(a) + '</p>')
    parts += ['  </div>', '</section>']
    return "\n".join(parts)


def about_ko_html(data):
    dk = date_ko(data["brand"]["updated"])
    mail = data["links"].get("email") or ""
    return "\n".join([
        '<section class="about" id="about" aria-labelledby="about-title">',
        '  <div class="wrap">',
        '    <h2 id="about-title">HARU PRESS 소개</h2>',
        '    <p>HARU PRESS(하루프레스)는 1인 사업자와 소상공인을 위한 AI 프롬프트, 전자책, 디지털 키트를 만드는 브랜드입니다. 이 페이지의 프롬프트 50개는 무료로 공개하고, 더 깊게 쓴 한국어 전자책은 크몽에서, 해외 키트는 Gumroad·Ko-fi·itch.io에서 판매합니다.</p>',
        '    <p>운영: HARU PRESS · 문의: <a href="mailto:' + esc(mail) + '">' + esc(mail) + '</a> · 최종 업데이트: ' + esc(dk) + '</p>',
        '  </div>',
        '</section>',
    ])


def about_en_html(data):
    de = date_en(data["brand"]["updated"])
    mail = data["links"].get("email") or ""
    return "\n".join([
        '<section class="about" id="about" aria-labelledby="about-title">',
        '  <div class="wrap">',
        '    <h2 id="about-title">About HARU PRESS</h2>',
        '    <p>HARU PRESS is a brand that makes AI prompts, ebooks and digital kits for one-person businesses and small shop owners. The 20 English prompts on this page are free; the longer Korean ebooks are sold on Kmong, and the English kits on Gumroad, Ko-fi and itch.io.</p>',
        '    <p>Published by HARU PRESS · Contact: <a href="mailto:' + esc(mail) + '">' + esc(mail) + '</a> · Last updated: ' + esc(de) + '</p>',
        '  </div>',
        '</section>',
    ])


# ---------------------------------------------------------------- inject / outputs
def inject(text, name, content):
    pat = re.compile(r"(<!--P:" + re.escape(name) + r"-->).*?(<!--/P:" + re.escape(name) + r"-->)", re.S)
    new, n = pat.subn(lambda m: m.group(1) + content + m.group(2), text, count=1)
    if n != 1:
        raise SystemExit("PRERENDER FAILED: marker not found: " + name)
    return new


def build_sitemap(updated):
    urls = [BASE, BASE + "en.html", BASE + "lead-webapp/"]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        lines.append('  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, updated))
    lines.append('</urlset>')
    return "\n".join(lines) + "\n"


def build_robots():
    return ("User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n")


def render_index(text, data):
    updated = data["brand"]["updated"]
    cats_chips, lang_chips = chips_ko(data)
    n_total = len(data["prompts"])
    live_html, pending_html, live_count = kmong_blocks(data)
    text = inject(text, "catChips", cats_chips)
    text = inject(text, "langChips", lang_chips)
    text = inject(text, "resultCount", "전체 <b>%d</b>개 중 <b>%d</b>개" % (n_total, n_total))
    text = inject(text, "grid", "\n" + grid_ko(data) + "\n")
    text = inject(text, "offerGrid", "\n" + offers_ko(data) + "\n")
    text = inject(text, "inquiryActions", inquiry_ko(data))
    text = inject(text, "kmongLive", "\n" + live_html + "\n")
    text = inject(text, "kmongList", "\n" + pending_html + "\n")
    text = inject(text, "kmongCount", live_count)
    text = inject(text, "footStamp", "updated " + updated.replace("-", "."))
    text = inject(text, "faq", faq_ko_html(updated))
    text = inject(text, "about", about_ko_html(data))
    return text


def render_en(text, data):
    updated = data["brand"]["updated"]
    prompts = [p for p in data["prompts"] if p["lang"] == "en"]
    n_en = len(prompts)
    text = inject(text, "catChips", chips_en(data))
    text = inject(text, "resultCount", "Showing <b>%d</b> of <b>%d</b> English prompts" % (n_en, n_en))
    text = inject(text, "grid", "\n" + grid_en(data) + "\n")
    text = inject(text, "footStamp", "updated " + updated.replace("-", "."))
    text = inject(text, "faq", faq_en_html())
    text = inject(text, "about", about_en_html(data))
    return text


def strip_kmong(text):
    """크몽은 실제 등록 상품명을 그대로 옮기므로 금지어 검사에서 그 블록만 뺀다(build_data.py 와 같은 기준)."""
    return re.sub(r"<!--P:kmongLive-->.*?<!--/P:kmongList-->", "", text, flags=re.S)


def validate_site(data, pages):
    problems = []
    updated = data["brand"]["updated"]
    idx, en, lead = pages["index"], pages["en"], pages["lead"]

    # 1) 정적 본문 존재 확인
    n_idx_cards = idx.count('<article class="card" data-id="')
    n_en_cards = en.count('<article class="card" data-id="')
    if n_idx_cards != len(data["prompts"]):
        problems.append("index.html static cards %d (want %d)" % (n_idx_cards, len(data["prompts"])))
    n_en = sum(1 for p in data["prompts"] if p["lang"] == "en")
    if n_en_cards != n_en:
        problems.append("en.html static cards %d (want %d)" % (n_en_cards, n_en))
    for p in data["prompts"]:
        if esc(p["title"]) not in idx:
            problems.append("index.html missing title: " + p["id"])
    for p in data["prompts"]:
        if p["lang"] == "en" and esc(p["title"]) not in en:
            problems.append("en.html missing title: " + p["id"])
    if idx.count("<h3>") < 7 or en.count("<h3>") < 7:
        problems.append("FAQ h3 count low (index %d / en %d)" % (idx.count("<h3>"), en.count("<h3>")))
    for k in ('id="faq"', 'id="about"', 'rel="canonical"', 'name="robots"', 'og:locale'):
        if k not in idx:
            problems.append("index.html missing " + k)
    for k in ('id="faq"', 'id="about"', 'rel="canonical"', 'name="robots"'):
        if k not in en:
            problems.append("en.html missing " + k)
    for k in ('rel="canonical"', 'name="description"', '<h2', 'id="faq"'):
        if k not in lead:
            problems.append("lead-webapp/index.html missing " + k)
    if lead.count("<h3") < 4:
        problems.append("lead-webapp FAQ h3 count %d (want 4)" % lead.count("<h3"))
    if updated.replace("-", ".") not in idx or updated.replace("-", ".") not in en:
        problems.append("footer update date not %s" % updated)
    if date_ko(updated) not in idx:
        problems.append("index.html date_ko missing: " + date_ko(updated))

    # 2) 금지어·짝대기 (사이트 본문은 0건)
    for name, text in (("index.html", strip_kmong(idx)), ("en.html", en)):
        for w in FORBIDDEN:
            if w in text:
                problems.append("forbidden '%s' in %s" % (w, name))
        hits = DASH_RE.findall(text)
        if hits:
            problems.append("dash-like x%d in %s" % (len(hits), name))
    # 리드 웹앱은 '견적 계산기' 상품 페이지라 견적은 허용. 루센트/인테리어만 0건.
    for name, text in (("lead-webapp/index.html", lead),):
        for w in FORBIDDEN_LUCENT:
            if w in text:
                problems.append("forbidden '%s' in %s" % (w, name))
        hits = DASH_RE.findall(text)
        if hits:
            problems.append("dash-like x%d in %s" % (len(hits), name))
    for name in ("sitemap.xml", "robots.txt"):
        text = pages[name]
        for w in FORBIDDEN_LUCENT:
            if w in text:
                problems.append("forbidden '%s' in %s" % (w, name))
        if DASH_RE.search(text):
            problems.append("dash-like in " + name)
    # kmong 배열에도 루센트/인테리어 상품이 섞이지 않았는지
    for r in data.get("kmong", []):
        blob = json.dumps(r, ensure_ascii=False)
        for w in FORBIDDEN_LUCENT:
            if w in blob:
                problems.append("lucent/interior in kmong row " + r.get("no", "?"))
    if DASH_RE.search(json.dumps(data, ensure_ascii=False)):
        problems.append("dash-like in data.json")

    # 3) sitemap / robots
    sm = pages["sitemap.xml"]
    if sm.count("<loc>") != 3:
        problems.append("sitemap loc count %d (want 3)" % sm.count("<loc>"))
    if ("<lastmod>%s</lastmod>" % updated) not in sm:
        problems.append("sitemap lastmod != " + updated)
    if ("Sitemap: " + BASE + "sitemap.xml") not in pages["robots.txt"]:
        problems.append("robots.txt missing Sitemap line")

    # 4) 표시가 비어 있지 않은지(마커는 남되 내용 0건이면 실패)
    for name, text in (("index.html", idx), ("en.html", en)):
        if re.search(r"<!--P:[a-zA-Z]+-->\s*<!--/P:", text):
            problems.append("empty prerender block in " + name)
    return problems


def read(path):
    with open(os.path.join(HERE, path), encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(os.path.join(HERE, path), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    with open(os.path.join(HERE, "data.json"), encoding="utf-8") as f:
        data = json.load(f)

    pages = {}
    pages["index"] = render_index(read("index.html"), data)
    pages["en"] = render_en(read("en.html"), data)
    pages["lead"] = read("lead-webapp/index.html")
    pages["sitemap.xml"] = build_sitemap(data["brand"]["updated"])
    pages["robots.txt"] = build_robots()

    problems = validate_site(data, pages)
    if problems:
        print("PRERENDER VALIDATION FAILED")
        for p in problems:
            print("  -", p)
        raise SystemExit(1)

    write("index.html", pages["index"])
    write("en.html", pages["en"])
    write("sitemap.xml", pages["sitemap.xml"])
    write("robots.txt", pages["robots.txt"])

    print("prerendered index.html: %d cards, en.html: %d cards, faq: %d KO / %d EN, updated %s" % (
        pages["index"].count('<article class="card" data-id="'),
        pages["en"].count('<article class="card" data-id="'),
        len(FAQ_KO), len(FAQ_EN), data["brand"]["updated"]))
    print("wrote sitemap.xml (%d urls), robots.txt" % pages["sitemap.xml"].count("<loc>"))
    print("site check: forbidden 0, dash 0, lucent/interior 0 (index.html, en.html, lead-webapp/index.html, sitemap.xml, robots.txt)")


if __name__ == "__main__":
    main()
