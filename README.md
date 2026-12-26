# HARU PRESS · AI 프롬프트 & 무료 도구 아카이브

복사해서 바로 쓰는 AI 프롬프트·도구 **50종**(한국어 30 · English 20)과 실존 오픈소스
AI 툴 활용법을 로그인 없이 검색·복사·저장하는 정적 사이트. 빌드 도구 없음, `data.json` 하나로 운영.

- **라이브**: https://kangdongyoen.github.io/harupress-archive/
- **리포**: https://github.com/kangdongyoen/harupress-archive (public)

## 범위 (2026-12-17 전면 개편)

이 사이트는 **순수 AI 실전 콘텐츠 전용**이다. 특정 업종·사업과 엮지 않고,
누구나 오늘 써볼 수 있는 프롬프트와 도구만 다룬다. 새 카드를 추가할 때도 같은 기준을 지킨다.
(`build_data.py`가 금지어 0건을 자동 검사한다.)

| 카테고리 | id | 내용 |
|---|---|---|
| 프롬프트 공식 | `formula` | 역할·제약·예시·역질문·비판적 검토 등 프롬프트 잘 쓰는 기술 10종 |
| 도구·웹앱 제작 | `build` | 코딩 없이 1페이지 웹앱·계산기·스크립트·대시보드 만들기 10종 |
| GitHub·무료툴 | `tools` | 실존 오픈소스/무료 AI 도구의 세팅·연동·실행 프롬프트 10종 |
| 글쓰기·콘텐츠 | `content` | 쇼츠·릴스 후킹, 스레드 타래, 블로그·뉴스레터 구조 10종 |
| 업무·리서치 | `research` | 긴 문서 요약, 회의록 액션, 비교표, 데이터 정리 10종 |

각 프롬프트는 `[역할] / [입력] / [규칙] / [출력]`(영문은 `Role / Input / Rules / Output`)
네 블록으로 되어 있고, 마지막 줄의 `↓ … 붙여넣고 전송 ↓` 아래에 자기 자료를 넣어 쓰도록 만들었다.
카드 하단 `card-src`에는 작성 표기(`HARU PRESS · …`) 또는 **도구의 실제 GitHub 저장소 경로**가 남는다.

## 파일

| 파일 | 역할 |
|---|---|
| `index.html` | 마크업 + **정적 프리렌더 본문**(카드 50 · 오퍼 · 크몽 · FAQ 7 · 소개). `<!--P:이름-->` 표시 사이는 빌드가 다시 심는다 |
| `en.html` | 영문판. 정적 프리렌더 카드 20 · FAQ 7 · 소개 |
| `lead-webapp/index.html` | 견적 계산기·상담 접수 웹앱 데모 3종 + 메타 · FAQ 4 · 소개 |
| `sitemap.xml` · `robots.txt` | 3개 URL 사이트맵(마지막 수정일 = `brand.updated`) · 크롤러 안내 |
| `assets/style.css` | 모바일 퍼스트 디자인. 딥네이비 `#0D1B2A` · 크림 `#FAFAF7` · 브라스 `#C49A2C` |
| `assets/app.js` | 검색 · 카테고리/언어 필터 · 1클릭 복사 · localStorage 저장함 · 오퍼 렌더 |
| `data.json` | **프롬프트 50 + 모든 링크**. 운영은 이 파일만 고친다 |
| `build_data.py` | 콘텐츠 원본 + `data.json` 생성기 + 검증 (끝에 `prerender.py` 자동 실행) |
| `prerender.py` | `data.json`을 정적 HTML·`sitemap.xml`·`robots.txt`에 심고 금지어/짝대기/카드 수를 자동 검사 |
| `evidence/` | 라이브 QA 스크린샷·검증 로그 (`v1-20261217/`는 개편 전 판) |
| `qa/` | 모바일 390px 뷰포트 검증용 하네스 |

## 콘텐츠 수정

```bash
cd work/ai-publishing/archive-site
# build_data.py 안의 FORMULA / BUILD / TOOLS / CONTENT / RESEARCH 를 고치고
python3 build_data.py     # data.json 생성 + 검증 + index.html/en.html/sitemap.xml/robots.txt 프리렌더
# HTML 뼈대·FAQ·소개 문구만 고쳤을 때는
python3 prerender.py
```

## 정적 프리렌더 (2026-12-27)

크롤러가 `fetch("data.json")` 없이도 본문을 읽도록, 빌드가 `index.html`·`en.html`의 표시 사이에
프롬프트 카드(제목·카테고리·태그·본문·출처)·오퍼·크몽 목록·본문 FAQ 7문항·브랜드 소개를 직접 심는다.
JS는 첫 화면에서 같은 마크업을 다시 그려 검색·필터·복사·저장을 그대로 이어 간다(data.json을 못 불러와도
정적 카드의 복사 버튼은 DOM 글자로 동작한다). 헤드에는 canonical · hreflang · robots · og:locale · JSON-LD(WebSite)가 있다.

`build_data.py`가 실행 시 검사하는 것:

- 카테고리 5개 × 정확히 10개 = 50개, 한국어 30 · English 20
- 금지어 0건 · 업종특정 단어 목록은 `build_data.py`의 `FORBIDDEN` 참조
- AI 티 나는 짝대기(em-dash, en-dash, box-drawing) 0건 · 자동 검사
- 모든 프롬프트에 4블록 마커 존재, id·제목 중복 없음, id 순서

검사에 걸리면 `data.json`을 쓰지 않고 종료한다.

## 도구 설명의 원칙

`tools` 카테고리에 나오는 도구는 **실존하는 공개 저장소**만 쓴다. 현재 등장하는 저장소:

| 도구 | 저장소 |
|---|---|
| Whisper / faster-whisper | `github.com/openai/whisper` · `github.com/SYSTRAN/faster-whisper` |
| MarkItDown | `github.com/microsoft/markitdown` |
| Ollama / Open WebUI | `github.com/ollama/ollama` · `github.com/open-webui/open-webui` |
| n8n | `github.com/n8n-io/n8n` |
| Crawl4AI / Firecrawl | `github.com/unclecode/crawl4ai` · `github.com/firecrawl/firecrawl` |
| screenshot-to-code | `github.com/abi/screenshot-to-code` |
| ComfyUI | `github.com/Comfy-Org/ComfyUI` |
| Dify | `github.com/langgenius/dify` |
| Piper / Kokoro | `github.com/OHF-Voice/piper1-gpl` · `github.com/hexgrad/kokoro` |
| browser-use | `github.com/browser-use/browser-use` |

- 없는 기능·없는 요금·없는 수치는 쓰지 않는다. 기능이 바뀌기 쉬운 것은 카드 안에서
  "각 저장소 README에서 확인" 이라고 안내한다.
- 2026-12-17 팩트체크에서 뺀 것: Gemini CLI는 2026-06-18부로 무료 개인 요금제가
  Antigravity CLI로 옮겨 가(저장소 안내문) "무료 터미널 에이전트" 카드로 쓸 수 없었다.
  Piper는 `rhasspy/piper`가 아닌 `OHF-Voice/piper1-gpl`이 현재 저장소다.
- 설치·라이선스는 저장소마다 다르므로 사이트 푸터에도 "설치 전 최신 문서·라이선스 확인"을 적어 둔다.

## 링크 바꾸는 법 (한 줄 스위치)

`data.json` → `links`:

```json
"kmong_profile": null,      // 공개 프로필 URL이 나오면 "https://kmong.com/@..." 로
"coupang_partners": null    // 쿠팡 파트너스 링크 확정 시 사용
```

- 크몽 1~5호는 `kmong[]` 배열의 `url`이 `null`인 동안 **번호·가격만** 표시되고 링크가 없다.
  승인 후 `"url": "https://kmong.com/gig/..."` 한 줄만 넣으면 바로 링크로 바뀐다.
- 쿠팡은 `data.json`에 `coupang` 객체를 추가하면 하단 블록이 자동으로 켜진다:

```json
"coupang": {
  "title": "AI 공부에 쓸 만한 것",
  "note": "쿠팡 파트너스 활동의 일환으로 수수료를 받을 수 있습니다.",
  "items": [{ "name": "...", "price": "19,000원", "url": "https://link.coupang.com/a/..." }]
}
```

## 로컬 확인

```bash
cd work/ai-publishing/archive-site
python3 -m http.server 8000   # → http://localhost:8000
```

프리렌더 이후에는 `file://`로 열어도 정적 카드·FAQ가 바로 보인다(검색·필터·오퍼·크몽은 `data.json`을 읽어야 하므로 로컬은 서버로 확인).

## 배포

`main` 브랜치 루트를 GitHub Pages 소스로 사용. 수정 후:

```bash
git add -A && git commit -m "..." && git push
```

반영은 보통 30~60초.

## 프라이버시

- 로그인·추적·외부 스크립트 없음. 저장함은 브라우저 `localStorage`(`harupress.saved.v2`)에만 남는다.
- 외부로 나가는 요청은 사용자가 누른 링크(Gumroad·Ko-fi·itch.io·메일)뿐이다.
