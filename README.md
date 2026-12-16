# HARU PRESS — 무료 AI 프롬프트 아카이브

1인 사업자가 현장에서 바로 쓰는 AI 프롬프트 **50종**(한국어 30 · English 20)을
로그인 없이 검색·복사·저장하는 정적 사이트. 빌드 도구 없음, `data.json` 하나로 운영.

- **라이브**: https://kangdongyoen.github.io/harupress-archive/
- **리포**: https://github.com/kangdongyoen/harupress-archive (public)

## 파일

| 파일 | 역할 |
|---|---|
| `index.html` | 마크업(헤더·히어로·필터·카드·오퍼·푸터 뼈대) |
| `assets/style.css` | 모바일 퍼스트 디자인. 딥네이비 `#0D1B2A` · 크림 `#FAFAF7` · 브라스 `#C49A2C` |
| `assets/app.js` | 검색 · 카테고리/언어 필터 · 1클릭 복사 · localStorage 저장함 · 오퍼 렌더 |
| `data.json` | **프롬프트 50 + 모든 링크**. 운영은 이 파일만 고친다 |
| `build_data.py` | `data.json` 최초 생성기(검증된 기존 키트 CSV에서 선별) |
| `evidence/` | 라이브 QA 스크린샷·검증 로그 |
| `qa/` | 모바일 390px 뷰포트 검증용 하네스 |

## 출처 (검증된 기존 산출물에서 선별)

- 한국어 30종 — `work/ai-publishing/pilot-03/kit/프롬프트팩/HARUPRESS_프롬프트120.csv`
  (크몽 《1인 사업 운영 자동화》 #930225 프롬프트 120 중 30)
- 영문 20종 — `work/ai-publishing/global-ai-kit-01/kit/prompts/AI_Solopreneur_Prompt_Library_100.csv`
  (AI Solopreneur Kit 100 프롬프트 중 20)

원문 프롬프트 문구는 손대지 않고 그대로 옮겼고, 카드 제목만 한국어로 새로 붙였다.
각 카드 하단 `card-src`에 원본 번호가 남는다.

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
  "title": "현장 장비 추천",
  "note": "쿠팡 파트너스 활동의 일환으로 수수료를 받을 수 있습니다.",
  "items": [{ "name": "타사직 12V 임팩", "price": "89,000원", "url": "https://link.coupang.com/a/..." }]
}
```

## 로컬 확인

```bash
cd work/ai-publishing/archive-site
python3 -m http.server 8000   # → http://localhost:8000
```

`data.json`을 `fetch`로 읽으므로 `file://`로 열면 목록이 뜨지 않는다(로컬은 서버로 확인).

## 배포

`main` 브랜치 루트를 GitHub Pages 소스로 사용. 수정 후:

```bash
git add -A && git commit -m "..." && git push
```

반영은 보통 30~60초.

## 프라이버시

- 로그인·추적·외부 스크립트 없음. 저장함은 브라우저 `localStorage`(`harupress.saved.v1`)에만 남는다.
- 외부로 나가는 요청은 사용자가 누른 링크(Gumroad·Ko-fi·itch.io·메일)뿐이다.
