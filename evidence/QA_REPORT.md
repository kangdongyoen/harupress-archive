# HARU PRESS 프롬프트 아카이브 — 라이브 QA 기록

- 검증 시각: 2026-12-17 00:54 ~ 01:03 (KST)
- 대상: **https://kangdongyoen.github.io/harupress-archive/** (실제 공개 HTTPS URL)
- 리포: `kangdongyoen/harupress-archive` (public · default branch `main` · GitHub Pages "Deploy from a branch: main / (root)" · `.nojekyll` 포함)

## 1. 배포 상태 (HTTP)

| 경로 | 코드 | 비고 |
|---|---|---|
| `/` | 200 | `text/html` 5,755 bytes |
| `/data.json` | 200 | `application/json` 43,423 bytes · `prompts` 50개 확인 |
| `/assets/style.css?v=20261217e` | 200 | `text/css` |
| `/assets/app.js?v=20261217e` | 200 | `application/javascript` |
| `/favicon.svg` | 200 | `image/svg+xml` |
| `/qa/mobile-390.html` | 200 | 모바일 폭 검증 하네스 |

- 캐시 문제로 스타일 수정이 방문자에게 늦게 닿는 것을 막기 위해 CSS/JS URL에 `?v=` 버전을 붙였다.

## 2. 기능 검증 결과 (데스크톱 · 모바일 공통)

| # | 항목 | 방법 | 결과 | 증빙 |
|---|---|---|---|---|
| 1 | 초기 로딩·개수 | 라이브 페이지 접속 후 DOM | `전체 50개 중 50개`, 카드 50장, 칩 합계 10+9+10+9+4+2+6=50, 언어 30/20 | `01_desktop_top.png` |
| 2 | 검색 | 검색창에 `미수금` 입력 | `전체 50개 중 5개`로 축소, 칩도 `전체 5 / 청구·수금 5`, 언어 `한국어 5 / English 0`, `필터 초기화` 노출 | `02_desktop_search_misu.png` |
| 3 | 카테고리 필터 | `견적·제안` 칩 클릭(모바일) / 칩 개수 표시 확인 | 10개로 필터, 칩 카운트가 현재 언어·검색 조건에 맞춰 재계산 | `09_mobile_search_copy_390_earlybuild.png` |
| 4 | 1클릭 복사 | 카드 `복사` 클릭 | 토스트 `복사했습니다 · 284자 — ChatGPT·Claude·Gemini에 붙여넣으세요`, 버튼이 `복사됨`으로 1.8초 변경 | `07_mobile_copy_toast_390.png` |
| 5 | 복사 내용 대조 | 토스트 글자수 ↔ `data.json` 원문 길이 | kr-01(현장 메모 견적)=**284자**, kr-09(미수금 1차 안내)=**242자** — 값 일치 | 본 문서 3절 |
| 6 | 북마크 저장 | 카드 `저장` 클릭 | 토스트 `저장했습니다 · 이 브라우저에 남습니다`, 헤더 `저장함 1`, 버튼 `★ 저장됨` | `03_desktop_save_toast.png` |
| 7 | 북마크 새로고침 유지 | 페이지 재접속(새 문서 로드) | `저장함 1` 유지, 해당 카드 `저장됨` 유지 | `04_desktop_saved_tab_after_reload.png` |
| 8 | 저장함 탭 | `저장함` 탭 클릭 | URL `#saved`, `저장함 1개` 표시, 저장한 카드 1장만 노출 | `04_desktop_saved_tab_after_reload.png` |
| 9 | 모바일 레이아웃 | 390×844 iframe (미디어쿼리 720px 미만) | 1열 카드, 헤더 56px 고정, 검색창 전체 폭, 칩 가로 스크롤, 오퍼 1열 | `06_mobile_top_390.png`, `08_mobile_offers_390.png` |
| 10 | 앵커 이동 | 히어로 `무료 맛보기 키트 받기` 클릭 | `#offers`로 이동하며 `NEXT STEP` 제목이 고정 헤더에 가리지 않음(`scroll-margin-top:72px`) | `05_desktop_offers_links.png`, `08_mobile_offers_390.png` |

### 복사 내용 대조 근거

브라우저의 `navigator.clipboard.readText()`는 이 세션에서 권한 거부(`NotAllowedError`)로 읽을 수 없었다. 대신 사이트가 복사 성공 시 표시하는 글자수를 `data.json` 원문과 대조했다.

```
kr-01 (현장 메모로 견적 항목 5~8줄 뽑기) = 284자  ← 토스트 284자
kr-09 (미수금 1차 안내 문자)              = 242자  ← 토스트 242자
프롬프트 50개 길이 분포: 234 ~ 576자
```

## 3. 외부 링크 (전부 걸기)

DOM에서 12개 앵커의 `href`/`target`/`rel`을 읽어 확인했고, 대표 2개는 실제 클릭으로 도착 페이지까지 확인했다.

| 위치 | 라벨 | 목적지 | HTTP(curl) | 브라우저 클릭 확인 |
|---|---|---|---|---|
| 오퍼1 | 한국어판 받기 | `https://3948226864941.gumroad.com/l/ai-starter-kit-free-kr` | 200 | ✅ `HARU PRESS — AI Starter Kit (Free Sample, KR)` · ₩0+ · `I want this!` · PDF 268.2 KB |
| 오퍼1 | English sample | `.../l/gentle-brain-free` | 200 | — |
| 오퍼2 | Gumroad $29 / $49 | `.../l/ai-solopreneur-kit` · `.../l/ai-solopreneur-kit-complete` | 200 / 200 | — |
| 오퍼2 | Ko-fi $29 / $49 | `https://ko-fi.com/s/961f4f1b77` · `https://ko-fi.com/s/e32a90c6d7` | 403 / 403 | ✅ Ko-fi $29 클릭 → `AI Solopreneur Automation Kit — Standard` (HARU PRESS's Ko-fi Shop) 정상 표시 |
| 오퍼3 | Gumroad $7.99 / $19.99 | `.../l/gentle-brain` · `.../l/gentle-brain-complete` | 200 / 200 | — |
| 오퍼3 | itch.io $7.99 / $19.99 | `https://harupress.itch.io/gentle-brain` · `.../gentle-brain-complete` | 200 / 200 | — |
| 상담 | 이메일로 문의 | `mailto:01091433368z@gmail.com?subject=1인 사업 AI 자동화 상담 문의` | — | href 확인 |
| 푸터 | 이메일 | `mailto:01091433368z@gmail.com` | — | href 확인 |

- 모든 외부 링크는 `target="_blank"` + `rel="noopener"`.
- **Ko-fi 3개가 curl에서 403**인 것은 Cloudflare가 스크립트 요청을 막은 것이고, 실제 브라우저에서는 상품 페이지가 정상 표시된다(위 클릭 확인).
- **크몽 1~5호는 공개 URL이 아직 없어**(심사 대기) 번호·가격만 노출되고 링크가 없다. `data.json`의 `kmong[].url` 한 줄이면 켜진다.
- **쿠팡 파트너스 자리**는 `data.json`의 `links.coupang_partners`(현재 `null`) + `coupang` 객체로 준비돼 있고, 값이 없으면 블록이 숨겨진다.

## 4. 이번 검증에서 발견해 고친 것

| 증상 | 수정 | 커밋 |
|---|---|---|
| 모바일에서 데스크톱 전용 `<br>`가 숨겨지며 `끝.견적`처럼 붙어 보임 | `끝. <br>`로 띄어쓰기 보존 | `fix: missing space…` |
| `#offers` 앵커 이동 시 제목이 고정 헤더에 가림 | `#main,#offers{scroll-margin-top:72px}` | `fix: anchor targets…` |
| 히어로 우측 그라데이션이 세로 경계처럼 보임 | `transparent` 대신 `rgba(13,27,42,0)` 종료점으로 교체 | `polish: gradient fades…` |
| CSS 수정이 캐시 때문에 늦게 반영 | `assets/*.css?v=` 버전 쿼리 | `cache-bust asset URLs…` |
| 한국어 줄바꿈이 단어 중간에서 끊김 | `.lede`, `.inquiry-copy p`에 `word-break:keep-all` | `polish: keep-all…` |

## 5. 남은 확인거리

- 클립보드 **읽기** 권한이 없어 실제 클립보드 내용 문자열을 직접 읽지는 못했다(길이 대조로 갈음). 사람이 한 번 붙여넣어 보면 확정된다.
- 모바일은 실제 기기·에뮬레이션이 아니라 390px 폭 iframe 렌더링 확인이다. iOS Safari·카카오톡 인앱 브라우저에서의 클립보드 동작은 별도 확인이 필요하다(사이트는 `navigator.clipboard` 실패 시 `execCommand('copy')` 폴백을 갖고 있다).
- 크몽 5건 승인(≈2026-12-23) 후 `data.json`의 `kmong[].url` 채우기.
