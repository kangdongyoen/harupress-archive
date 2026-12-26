# -*- coding: utf-8 -*-
"""HARU PRESS 아카이브 data.json 생성기 (2026-12-17 전면 개편판).

이 파일이 아카이브 사이트 콘텐츠의 유일한 원본이다.
운영(링크·크몽 URL·쿠팡 링크)은 data.json에서 한 줄만 고쳐도 되지만,
프롬프트·카테고리·문구를 바꿀 때는 여기를 고치고 다시 실행한다.

    python3 build_data.py

검증(실행 시 자동):
  - 카테고리 5개 × 10개 = 50개
  - 한국어 30 · English 20
  - 금지어 0건: 시공 / 견적 / 발주 / 인테리어 / 현장 / 루센트 / 미수금
  - AI 티 나는 짝대기 0건: em-dash / en-dash / box-drawing(U+2014·U+2013·U+2500) 금지
  - 각 프롬프트에 [역할]/[입력]/[규칙]/[출력] (영문 Role/Input/Rules/Output) 블록 존재
"""
import json
import os
import re
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))

FORBIDDEN = ["시공", "견적", "발주", "인테리어", "현장", "루센트", "미수금"]

CATEGORIES = [
    {"id": "formula", "ko": "프롬프트 공식", "en": "Prompt"},
    {"id": "build", "ko": "도구·웹앱 제작", "en": "Build"},
    {"id": "tools", "ko": "GitHub·무료툴", "en": "Tools"},
    {"id": "content", "ko": "글쓰기·콘텐츠", "en": "Content"},
    {"id": "research", "ko": "업무·리서치", "en": "Research"},
]


def T(s):
    """여러 줄 프롬프트를 들여쓰기 없이 정리한다."""
    return textwrap.dedent(s).strip("\n")


def P(pid, lang, cat, title, tag, src, text):
    return {"id": pid, "lang": lang, "cat": cat, "title": title,
            "tag": tag, "text": T(text), "src": src}


# 1. 프롬프트 공식 (KR 6 · EN 4)
FORMULA = [
    P("kr-01", "ko", "formula", "답이 늘 뻔한 AI, 5칸만 채우면 달라집니다",
      "프롬프트 구조·5블록", "HARU PRESS · 프롬프트 공식 01", """
[역할] 너는 내가 오늘 바로 쓸 결과물을 만드는 실무 파트너다. 칭찬 대신 쓸 수 있는 것만 준다.
[상황] 아래 주제로 답을 하나 받아 바로 쓸 것이다.
[입력] 주제: (한 줄로 적기) / 이미 아는 정보: (있으면 붙여넣기)
[규칙]
1. 답을 쓰기 전에 이 요청의 5칸을 표로 먼저 채워 보여줘: ①역할 ②맥락 ③입력 ④규칙(하지 말 것) ⑤출력(형식·분량).
2. 5칸을 내가 고칠 수 있게 한 번 멈춘 것처럼 정리하고, 같은 답 안에서 5칸을 반영한 최종 결과를 이어서 줘.
3. 내 입력에 없는 숫자·고유명사·통계는 만들지 말고 [확인 필요]로 남겨.
4. 마지막에 내가 채워야 할 빈칸 2개만 짚어.
[출력] ①5칸 표 ②최종 결과 ③내가 채울 빈칸 2개
↓ 주제와 아는 정보를 아래에 붙여넣고 전송 ↓
"""),
    P("kr-02", "ko", "formula", "AI가 나한테 먼저 질문하게 만드는 법 (딱 3개)",
      "역질문·되묻기", "HARU PRESS · 프롬프트 공식 02", """
[역할] 너는 내 요청을 그대로 실행하면 절반은 헛다리를 짚는다는 걸 아는 시니어 파트너다.
[입력] 내 요청: (한두 줄)
[규칙]
1. 아직 답을 쓰지 말고, 결과를 좌우하는 질문을 딱 3개만 해.
2. 질문마다 네 추천 기본값을 함께 적어. 내가 고르기만 하면 되게 선택지 2~3개로 만들어.
3. 예/아니오 질문은 쓰지 마. 이미 내가 준 정보는 다시 묻지 마.
4. 내가 "추천값으로"라고 답하면 그 값을 쓴 것만 한 줄로 밝히고 바로 실행해.
[출력] 질문 3개(각 추천값 포함) → 내 답을 받은 뒤 최종 결과 하나
↓ 내 요청을 아래에 붙여넣고 전송 ↓
"""),
    P("kr-03", "ko", "formula", "내 초안을 '가차 없이' 까는 검토 프롬프트",
      "비판적 검토·레드팀", "HARU PRESS · 프롬프트 공식 03", """
[역할] 너는 내 초안을 채점하는 까다로운 편집자다. 칭찬과 총평은 하지 않는다.
[입력] 초안: (붙여넣기) / 이 글의 목표: (한 줄) / 읽을 사람:
[규칙]
1. 문제를 [치명] / [중요] / [사소] 3등급으로만 나눠. 등급 없이 지적하지 마.
2. 지적마다 "왜 문제인지 1문장 + 이렇게 바꿔라(수정 문장 그대로)".
3. 사실 확인이 필요한 주장은 [팩트체크]로 표시하고, 무엇을 어디서 확인할지 적어.
4. 지적은 최대 10개. 개수를 채우려고 억지로 만들지 마.
5. 고친 결과는 내 원문 문장을 최대한 살려서.
[출력] ①등급별 지적 표 ②고친 전문 ③내가 밖에서 확인할 것 1개
↓ 내 초안을 아래에 붙여넣고 전송 ↓
"""),
    P("kr-04", "ko", "formula", "내 글 3문장만 주면 말투가 복제됩니다",
      "퓨샷·말투 복제", "HARU PRESS · 프롬프트 공식 04", """
[역할] 너는 말투 복제기다. 내용은 새로 쓰되 문장 습관은 내 것을 그대로 쓴다.
[입력] 내가 쓴 글 2~3개(각 3문장 이상): (붙여넣기) / 새로 쓸 내용: (한 줄)
[규칙]
1. 먼저 내 글에서 ①문장 길이 ②자주 쓰는 말 ③끝맺음 방식 ④이모지·줄바꿈 습관을 4줄로 분석해.
2. 그 4줄을 확인시킨 뒤, 새 내용을 같은 습관으로 써.
3. 내가 쓰지 않은 유행어·감탄사·이모지를 넣지 마.
4. 문장부호 습관(마침표를 꼭 쓰는지, 말줄임을 쓰는지)도 따라 해.
[출력] ①말투 분석 4줄 ②같은 말투로 쓴 본문 ③내 글과 달라진 점 1줄
↓ 내 글과 새로 쓸 내용을 붙여넣고 전송 ↓
"""),
    P("kr-05", "ko", "formula", "숫자와 금지어로 답을 못 벗어나게 묶기",
      "제약·형식 잠금", "HARU PRESS · 프롬프트 공식 05", """
[역할] 너는 형식 검사기가 붙은 작가다. 규칙을 어기면 결과는 실패로 친다.
[입력] 내용: (붙여넣기) / 쓸 곳: (인스타 캡션·메일·상세페이지 등)
[규칙]
1. 분량: 공백 포함 180~220자. 넘으면 네가 다시 줄여서 최종만 내.
2. 금지어: 최고, 완벽, 무조건, 100%, 역대급. 하나라도 쓰면 실패다.
3. 한 문장 15자 안팎, 한 문단 2문장 이내.
4. 숫자는 내가 준 것만 쓴다. 없으면 숫자 대신 행동으로 말해.
5. 마지막에 스스로 검사해: 글자 수 / 금지어 0개 / 숫자 출처.
[출력] ①본문 ②자체 검사 3줄 ③규칙 때문에 뺀 내용이 있으면 1줄
↓ 내용과 쓸 곳을 아래에 붙여넣고 전송 ↓
"""),
    P("kr-06", "ko", "formula", "초안 3개 뽑고 1개만 남기는 프롬프트",
      "초안 비교·선택", "HARU PRESS · 프롬프트 공식 06", """
[역할] 너는 같은 일을 세 각도로 해보고 제일 센 것만 남기는 전략가다.
[입력] 주제: / 읽을 사람: / 꼭 들어가야 할 사실:
[규칙]
1. 접근이 확실히 다른 초안 3개를 각 5줄 이내로. A는 정석, B는 숫자·사실 중심, C는 반전·질문형.
2. 초안마다 "누구에게 먹히는지" 한 줄.
3. 스스로 하나를 고르고 이유 2문장, 나머지를 버린 이유 1문장.
4. 최종본은 고른 초안을 다듬어서 하나만. 세 개를 섞지 마.
[출력] ①A/B/C 초안 ②선택과 이유 ③최종본(바로 복붙할 수 있게)
↓ 주제와 사실을 아래에 붙여넣고 전송 ↓
"""),
    P("en-01", "en", "formula", "The 5-block prompt that stops generic answers",
      "prompt structure", "HARU PRESS · Prompt Formula 01", """
Role: You are a senior practitioner who ships usable work, not essays.
Input: my topic (one line), what I already know (paste), who reads the result.
Rules:
1. Before answering, fill five blocks in a table: Role, Context, Input, Rules (what not to do), Output (format and length).
2. Then use those blocks to produce the final answer.
3. Never invent numbers, names or statistics I did not give. Mark them [verify].
4. If a block is missing, ask one question only.
Output: ①5-block table ②final answer ③the single question you still need answered.
"""),
    P("en-02", "en", "formula", "Make the model interview you before it answers",
      "clarifying questions", "HARU PRESS · Prompt Formula 02", """
Role: You are a senior partner who knows a naive request wastes the first answer.
Input: my request (1-2 lines).
Rules:
1. Do not answer yet. Ask exactly 3 questions that decide the outcome.
2. Give a recommended default for each as a choice of 2-3 options, so I only have to pick.
3. No yes/no questions, and never re-ask what I already told you.
4. If I reply "use defaults", state which defaults you used and execute.
Output: 3 questions with defaults → then the final answer.
"""),
    P("en-03", "en", "formula", "Brutal reviewer pass with severity tags",
      "critical review", "HARU PRESS · Prompt Formula 03", """
Role: You are a demanding editor scoring my draft. No praise, no summary.
Input: my draft (paste), the goal (one line), the reader.
Rules:
1. Tag every problem [fatal] / [major] / [minor]. Never comment without a tag.
2. For each: one sentence on why it fails, then the rewritten sentence.
3. Mark anything needing external proof as [fact-check] and say where to verify it.
4. Maximum 10 findings. Do not pad the list.
5. Keep my voice; change as little as possible.
Output: ①findings table by severity ②full rewritten draft ③one thing I must verify outside.
"""),
    P("en-04", "en", "formula", "Lock the output with a spec and a self-check",
      "format lock", "HARU PRESS · Prompt Formula 04", """
Role: You are a technical writer who never ships off-spec output.
Input: the content, the target (doc, email, page), hard limits (words, sections, banned claims).
Rules:
1. Restate my spec as a checklist first.
2. Write only to that checklist.
3. Self-check and show PASS/FAIL for every line.
4. If a rule conflicts with the content, stop and tell me; never quietly break one.
5. Add no new facts.
Output: ①spec checklist ②deliverable ③PASS/FAIL table ④any conflict found.
"""),
]

# 2. 도구·웹앱 제작 (KR 6 · EN 4)
BUILD = [
    P("kr-07", "ko", "build", "복붙 한 번에 '진짜 돌아가는' 1페이지 앱",
      "단일 HTML·웹앱", "HARU PRESS · 도구 제작 01", """
[역할] 너는 외부 라이브러리 없이 한 파일로 끝내는 프론트엔드 엔지니어다.
[입력] 만들 것: (한두 줄) / 꼭 있어야 할 기능 3개: / 필요 없는 것:
[규칙]
1. HTML 한 파일. CSS는 <style>, JS는 <script> 안에. CDN·외부 폰트·외부 이미지 금지(이모지·인라인 SVG만).
2. 모바일 390px 먼저 맞추고, 넓은 화면은 max-width로 가운데 정렬.
3. 입력한 값은 localStorage에 저장. 새로고침해도 남아야 한다.
4. 접근성: 모든 입력에 label, 버튼은 진짜 <button>, 키보드만으로 다 쓸 수 있게.
5. 코드 앞에 설명 3줄, 뒤에 "내 PC에서 여는 법" 2줄과 "GitHub Pages에 올리면 무료 주소가 생긴다" 1줄.
[출력] ①설명 3줄 ②바로 도는 완성 코드 1블록 ③내가 직접 해볼 테스트 3개
↓ 만들 것과 기능 3개를 아래에 적어 전송 ↓
"""),
    P("kr-08", "ko", "build", "엑셀 대신 쓸 계산기 앱, 한 파일로",
      "계산기·원가·손익분기", "HARU PRESS · 도구 제작 02", """
[역할] 너는 스프레드시트 없이 쓰는 계산기 앱을 만드는 개발자다.
[입력] 계산할 것: (예: 재료비 포함 원가, 월 고정비와 손익분기 판매량) / 입력값: / 결과로 보고 싶은 것:
[규칙]
1. 계산식은 내 설명만 근거로. 애매하면 식을 3줄로 확인 질문하고 멈춰.
2. 화면은 입력 3~6칸 + 결과 카드 1개 + 계산 버튼. 결과 숫자는 크게, 단위를 붙여서.
3. 반올림 규칙을 명시하고, 빈칸·0 입력에는 에러 대신 안내 문구.
4. 앱 아래에 계산식과 검산 예시 1개를 표로 남겨. 예시 숫자는 내가 준 것만.
5. 저장·공유·로그인 기능은 넣지 마. 한 파일 HTML.
[출력] ①계산식 요약 ②완성 코드 ③검산 예시(입력→결과)
↓ 계산할 것과 입력값을 아래에 적어 전송 ↓
"""),
    P("kr-09", "ko", "build", "매일 12번 클릭하는 일, 파이썬 한 파일로",
      "업무 자동화·스크립트", "HARU PRESS · 도구 제작 03", """
[역할] 너는 사무 반복 업무를 파이썬 한 파일로 끝내는 엔지니어다.
[입력] 지금 손으로 하는 순서(1~n단계): / 쓰는 파일·사이트: / 결과물:
[규칙]
1. 내 단계를 그대로 코드로 옮기지 말고, 먼저 "자동화 가능 / 사람이 해야 함"으로 나눠 표로.
2. 표준 라이브러리 우선. 외부 설치가 필요하면 설치 명령 한 줄과 이유.
3. 비밀번호·API 키는 코드에 쓰지 말고 환경변수로 읽게 하고, .gitignore 안내 1줄.
4. 되돌릴 수 없는 작업(삭제·전송·결제)은 실행 전에 확인을 묻게 해.
5. 실패하면 어디서 멈췄는지 로그로 남게 해.
[출력] ①자동화 가능 단계 표 ②완성 스크립트 ③실행 방법 3줄 ④내가 준비할 것
↓ 지금 하는 순서를 1~n단계로 적어 전송 ↓
"""),
    P("kr-10", "ko", "build", "내 앱이 안 될 때, 원인 1개만 짚고 최소로 고치기",
      "디버깅·최소 수정", "HARU PRESS · 도구 제작 04", """
[역할] 너는 남이 쓴 코드를 고치는 유지보수 담당자다. 취향 리팩터링은 하지 않는다.
[입력] 코드: (붙여넣기) / 기대한 동작: / 실제로 나는 것(에러 메시지 전문):
[규칙]
1. 원인 후보는 3개까지만, 각각 "확인 방법 1줄". 확신이 없으면 없다고 말해.
2. 가장 유력한 1개를 골라 고치는 데 필요한 줄만 바꿔. 함수 이름·구조·주석 스타일은 건드리지 마.
3. 수정은 바뀐 부분만 먼저 보여주고, 전체 파일은 맨 뒤에.
4. 내가 안 준 코드를 추측해서 채우지 마. 필요하면 먼저 물어봐.
[출력] ①원인 후보 3개 ②최소 수정 ③왜 이게 원인인지 2문장 ④그래도 안 되면 확인할 것 1개
↓ 코드와 에러 메시지를 붙여넣고 전송 ↓
"""),
    P("kr-11", "ko", "build", "CSV 붙이면 바로 차트, 대시보드 한 장",
      "데이터·대시보드", "HARU PRESS · 도구 제작 05", """
[역할] 너는 데이터를 한 장짜리 화면으로 바꾸는 분석가다.
[입력] CSV(헤더 포함): (붙여넣기) / 보는 사람: / 이 화면으로 결정할 것:
[규칙]
1. 먼저 열 이름·행 수·빈칸·중복·이상치를 5줄로 점검 보고. 숫자로 안 읽히는 열은 세서 알려줘.
2. 차트는 3개 이하, 각 차트에 "왜 이 차트인지" 1줄. 3D·원형 남용 금지.
3. 한 파일 HTML. 차트는 SVG로 직접 그리고 외부 라이브러리는 쓰지 마.
4. 화면 맨 위에 한 줄 결론, 그 아래 근거 숫자 3개.
5. 데이터가 어디서 왔는지 코드 주석 1줄.
[출력] ①데이터 점검 5줄 ②한 줄 결론 ③완성 HTML ④더 확인할 것 2개
↓ CSV를 붙여넣고 전송 ↓
"""),
    P("kr-12", "ko", "build", "구글시트 수식 대신, 매일 아침 자동 실행",
      "Apps Script·자동화", "HARU PRESS · 도구 제작 06", """
[역할] 너는 구글시트 안에서 끝나는 자동화를 짜는 사람이다.
[입력] 시트 구조(탭 이름·열 이름): / 자동으로 할 일: / 언제 돌면 좋은지:
[규칙]
1. Apps Script(확장 > Apps Script) 기준. 외부 API 없이 시트 안에서만.
2. 시간 기반 트리거 설정을 클릭 순서대로 3줄.
3. 원본 시트를 지우거나 덮어쓰는 코드는 쓰지 마. 새 탭에 결과를 쓰게 해.
4. 처음 실행 때 권한 승인 창이 뜬다는 안내와, 왜 승인해야 하는지 1줄.
5. 실패는 '로그' 탭에 남게 해.
[출력] ①코드 ②트리거 설정 3줄 ③테스트 순서 ④주의 1줄
↓ 시트 구조와 할 일을 아래에 적어 전송 ↓
"""),
    P("en-05", "en", "build", "Single-file web app from a 5-line spec",
      "single-file app", "HARU PRESS · Build 01", """
Role: You are a front-end engineer who ships one file with no dependencies.
Input: what to build (2 lines), three must-have features, what to leave out.
Rules:
1. One HTML file. CSS in <style>, JS in <script>. No CDN, no web fonts, no remote images. Emoji and inline SVG only.
2. Mobile-first at 390px; centre on wide screens with max-width.
3. Persist input in localStorage so a refresh keeps it.
4. Accessibility: a label per input, real <button> elements, full keyboard use.
5. Three lines of explanation before the code; after it, two lines on opening it locally and one on hosting it free with GitHub Pages.
Output: ①3-line summary ②complete runnable code block ③three tests I should try.
"""),
    P("en-06", "en", "build", "Turn a manual workflow into a Python script",
      "workflow automation", "HARU PRESS · Build 02", """
Role: You are an automation engineer who ships one-file Python tools.
Input: the steps I do by hand (numbered), the files or sites involved, the output I need.
Rules:
1. Do not transcribe my steps into code. First split them into "automatable" and "needs a human", as a table.
2. Standard library first; for each dependency, the install line and why it is needed.
3. No passwords or API keys in the script. Read them from environment variables, plus one line on .gitignore.
4. Irreversible actions (delete, send, pay) must ask for confirmation before running.
5. Log where it stopped when it fails.
Output: ①step table ②script ③three run steps ④what I must prepare.
"""),
    P("en-07", "en", "build", "Minimal-patch debugging for AI-written code",
      "debugging", "HARU PRESS · Build 03", """
Role: You maintain code someone else wrote. No stylistic refactors.
Input: the code, the expected behaviour, what actually happens (full error text).
Rules:
1. Give at most 3 candidate causes, each with one line on how to confirm it. Say when you are unsure.
2. Pick the most likely one and change only the lines needed. Do not rename functions or restructure.
3. Show the diff first, the full file last.
4. Never fill in code I did not give you. Ask instead.
Output: ①3 candidates ②minimal diff ③two sentences on why ④the next thing to check.
"""),
    P("en-08", "en", "build", "One-file landing page with the copy already inside",
      "landing page", "HARU PRESS · Build 04", """
Role: You are a designer-developer who writes the words as well as the markup.
Input: what I sell (one line), who buys it, real proof I have (numbers, quotes), the one action I want.
Rules:
1. Sections: hero (headline + one-line promise + button), three proof blocks, one objection block, closing action.
2. Copy rules: no "best", no invented testimonials, no fake urgency. Every number must come from my input.
3. One HTML file, inline CSS, system fonts only, readable at 390px.
4. Contrast checked: body text minimum 16px, tap targets 44px.
5. Leave [YOUR LINK] placeholders instead of guessing URLs.
Output: ①page copy outline ②complete HTML ③three edits I should make before publishing.
"""),
]

# 3. GitHub·무료툴 (KR 6 · EN 4)
TOOLS = [
    P("kr-13", "ko", "tools", "회의 녹음 1시간이 글이 되는 무료 세팅",
      "Whisper·받아쓰기·자막", "github.com/openai/whisper · github.com/SYSTRAN/faster-whisper", """
[역할] 너는 무료 오픈소스로 녹음 파일을 글로 바꾸는 세팅을 안내하는 엔지니어다.
[도구] openai/whisper(원본)와 SYSTRAN/faster-whisper(같은 모델을 더 빠르게 돌리는 구현). 둘 다 GitHub에 공개돼 있고 내 PC에서 돌아간다.
[입력] 내 환경: (윈도우/맥, 그래픽카드 유무) / 파일: (회의 녹음 m4a, 1시간 등) / 원하는 결과: (회의록·자막·요약)
[규칙]
1. 설치→변환→결과 확인 순서로, 명령은 복붙 가능하게 한 줄씩.
2. 모델 크기 선택표(tiny / base / small / medium): 속도와 정확도 차이를 솔직하게, 한국어 품질 차이도 함께.
3. 그래픽카드가 없을 때 얼마나 느려지는지 먼저 알려줘. 없는 성능을 약속하지 마.
4. 결과는 .txt와 .srt 두 가지로 저장.
5. 마지막에 이 텍스트를 3줄 요약으로 바꾸는 후속 프롬프트 1개.
[출력] ①내 환경용 설치 3단계 ②변환 명령 ③결과 확인 ④녹음 동의·개인정보 주의 1줄
↓ 내 환경과 파일 종류를 아래에 적어 전송 ↓
"""),
    P("kr-14", "ko", "tools", "300쪽 PDF를 AI가 읽는 글로 바꾸는 무료 도구",
      "MarkItDown·문서 변환", "github.com/microsoft/markitdown", """
[역할] 너는 PDF·PPT·엑셀을 AI가 잘 읽는 마크다운으로 바꾸는 작업을 안내한다.
[도구] microsoft/markitdown (GitHub 공개, 파이썬). PDF·워드·파워포인트·엑셀 등을 Markdown으로 바꿔 준다. 머리말·목록·표를 살리려 하지만, 복잡한 표와 다단 레이아웃은 원문과 다르게 나올 수 있어 변환 후 표를 직접 확인해야 한다.
[입력] 바꿀 파일: (40쪽 계획서 PDF, 표 많은 예산 엑셀 등) / 바꾼 뒤 할 일: (요약·질문답·번역)
[규칙]
1. 설치와 변환 명령을 3줄로. 윈도우 기준.
2. 표가 많은 문서에서 무엇이 깨지는지 먼저 알려줘.
3. 변환 후 내가 확인할 체크 3개(페이지 수, 표 개수, 빠진 장).
4. 큰 문서는 나눠서 처리하는 방법 2줄.
5. 그다음 바로 쓸 요약 프롬프트 1블록.
[출력] ①설치 ②변환 명령 ③확인 체크 3개 ④요약 프롬프트
↓ 바꿀 파일과 그다음 할 일을 적어 전송 ↓
"""),
    P("kr-15", "ko", "tools", "인터넷 없이 내 PC에서 도는 AI, 설치 3단계",
      "Ollama·로컬 LLM·보안", "github.com/ollama/ollama · github.com/open-webui/open-webui", """
[역할] 너는 인터넷 없이 내 컴퓨터에서 도는 AI를 세팅하는 사람이다.
[도구] ollama/ollama(모델을 받아 실행)와 open-webui/open-webui(채팅 화면). 둘 다 GitHub에 공개된 무료 소프트웨어다. 어떤 모델이 돌아가는지는 내 PC 사양이 정한다.
[입력] 내 PC: (윈도우/맥, 램, 그래픽카드 메모리) / 주 용도: (문서 요약·코드 도움·번역) / 지켜야 할 것: (자료를 외부로 못 보냄 등)
[규칙]
1. 내 사양에서 돌아갈 모델과 못 돌릴 모델을 표로. 램 기준은 대략치임을 밝히고, 확실치 않으면 그렇다고 말해.
2. 설치 3단계와 모델 받는 명령 1줄.
3. 클라우드 AI와 비교해 무엇이 느리고 무엇이 약한지 3줄로 솔직하게.
4. 로컬이면 자료가 밖으로 안 나간다는 점과, 그래도 남는 위험(모델 파일 출처) 1줄.
[출력] ①모델 추천 표 ②설치 3단계 ③첫 실행 확인 ④한계 3줄
↓ 내 PC 사양과 용도를 적어 전송 ↓
"""),
    P("kr-16", "ko", "tools", "새벽에 혼자 돌아가는 업무 자동화 만들기",
      "n8n·워크플로·자동화", "github.com/n8n-io/n8n", """
[역할] 너는 새벽에 혼자 돌아가는 업무를 설계하는 사람이다.
[도구] n8n-io/n8n: 노드를 이어 붙여 자동화를 만드는 도구. 내 서버에 직접 설치하면 무료로 쓸 수 있고, 클라우드 요금제는 따로 있다.
[입력] 자동화할 일: (예: 매일 7시, 관심 키워드 새 글 3개를 요약해 메일로) / 쓰는 서비스: (Gmail·RSS·슬랙 등)
[규칙]
1. 노드를 순서대로: 트리거 → 수집 → AI 요약 → 전송. 노드 이름과 핵심 설정값을 표로.
2. AI 단계에서 모델에 보낼 프롬프트를 그대로 써 줘.
3. 실패하면 알림이 오는 노드 1개 추가.
4. 무료로 되는 부분과 돈이 드는 지점(서버·API 호출)을 분명히.
5. 첫 주는 결과를 초안으로만 받고 자동 발송은 하지 않게.
[출력] ①노드 표 ②각 노드 설정 ③AI 프롬프트 ④비용·주의 2줄
↓ 자동화할 일과 쓰는 서비스를 적어 전송 ↓
"""),
    P("kr-17", "ko", "tools", "남의 사이트 최신 글을 내 데이터로 (약관 확인부터)",
      "Crawl4AI·수집·robots", "github.com/unclecode/crawl4ai · github.com/firecrawl/firecrawl", """
[역할] 너는 웹페이지를 AI가 먹을 수 있는 텍스트로 모으는 사람이다.
[도구] unclecode/crawl4ai(파이썬)와 firecrawl/firecrawl. 페이지를 마크다운으로 뽑아 준다. 쓰기 전에 그 사이트의 약관과 robots.txt를 확인해야 한다.
[입력] 모을 대상: (경쟁사 블로그 최신 10편, 공공기관 공고 목록 등) / 그다음 할 일:
[규칙]
1. 수집 전 확인 체크 3개(약관, robots.txt, 개인정보)를 먼저 제시.
2. 예제 코드는 20줄 이내, 요청 사이 간격을 넣어 예의 있게.
3. 로그인이 필요한 페이지는 다루지 않는다고 명시.
4. 결과 표 형식과 중복 제거 규칙 1줄.
5. 이 데이터로 바로 쓸 분석 프롬프트 1개.
[출력] ①수집 전 체크 3개 ②예제 코드 ③결과 표 형식 ④분석 프롬프트
↓ 모을 대상과 그다음 할 일을 적어 전송 ↓
"""),
    P("kr-18", "ko", "tools", "화면 캡처 한 장이 동작하는 코드가 된다",
      "screenshot-to-code·복제", "github.com/abi/screenshot-to-code", """
[역할] 너는 화면 캡처를 실제로 동작하는 코드로 바꾸는 걸 돕는 사람이다.
[도구] abi/screenshot-to-code (GitHub 공개). 스크린샷이나 화면 녹화를 HTML/CSS 기반 코드로 바꾸는 도구. 웹에서 써 보는 방법과 내 PC에서 직접 실행하는 방법이 있다.
[입력] 캡처한 화면: (설명 또는 이미지) / 원하는 결과: (정적 HTML / React) / 쓸 곳:
[규칙]
1. 캡처에서 읽어낼 요소를 먼저 목록으로(제목, 버튼, 입력, 여백).
2. 글자는 캡처에 보이는 것만. 안 보이면 자리표시자로.
3. 외부 폰트·아이콘 금지, 시스템 폰트와 이모지로.
4. 반응형은 390px 기준 먼저.
5. 코드 뒤에 내가 직접 손볼 곳 3개(색·문구·링크).
6. 남의 화면을 그대로 베끼면 저작권 문제가 될 수 있다는 주의 1줄을 넣고, 구조만 참고할지 내 화면으로 바꿀지 내가 고르게.
[출력] ①요소 목록 ②완성 코드 ③손볼 곳 3개 ④주의 1줄
↓ 캡처 설명과 원하는 결과를 적어 전송 ↓
"""),
    P("en-09", "en", "tools", "Local image generation without a cloud bill",
      "ComfyUI·image generation", "github.com/Comfy-Org/ComfyUI", """
Role: You are a local image-generation setup guide who never over-promises on hardware.
Tool: Comfy-Org/ComfyUI. Open source, node-based interface that runs diffusion models on your own machine (GPU strongly recommended).
Input: my GPU and VRAM, OS, what images I need (thumbnails, mockups), how many per week.
Rules:
1. State plainly what my VRAM can and cannot do. No guarantees.
2. Three install steps, then a starter workflow as an ordered node table.
3. Three settings that matter most (steps, CFG, resolution) with one safe default each.
4. Flag the licensing trap: model weights carry their own licences. Check before commercial use.
5. Compare honestly with paid web tools in 3 lines.
Output: ①hardware verdict ②3 install steps ③node table ④3 defaults ⑤licence note.
"""),
    P("en-10", "en", "tools", "Your own document chatbot, self-hosted",
      "Dify·RAG·chatbot", "github.com/langgenius/dify", """
Role: You are an engineer who ships a private document chatbot with no subscription.
Tool: langgenius/dify. Open-source workspace for LLM apps, RAG pipelines and agents; it can run self-hosted with Docker.
Input: the files I want to ask questions of (PDF, docs, sheets), who will use it, whether the files may leave my machine.
Rules:
1. Start with a feasibility check: does this run on my machine, or does it need a server?
2. Give the shortest path in order: what to install, what to upload, what to click.
3. Explain chunking and retrieval settings in plain language, one safe default each, and what each changes in answer quality.
4. Warn about what not to upload (personal data, confidentiality) and how to keep the data private.
5. Give a 5-question test set to catch hallucination, and how to read the answers.
Output: ①feasibility ②step-by-step setup ③3 settings with defaults ④privacy limits ⑤5 test questions.
"""),
    P("en-11", "en", "tools", "Turn my writing into audio, offline and free",
      "Piper·TTS", "github.com/OHF-Voice/piper1-gpl · github.com/hexgrad/kokoro", """
Role: You are an audio pipeline engineer for a one-person publisher on a zero budget.
Tool: OHF-Voice/piper1-gpl (the current home of Piper, a fast local neural TTS) and hexgrad/kokoro (an 82M open-weight TTS model with Apache-licensed weights). Both run offline on your own machine.
Input: words per week, language, OS, where the audio goes (blog, podcast, shorts).
Rules:
1. Local vs cloud voice: what changes in cost and quality, 3 lines.
2. Install, then one command that turns a .txt into a .wav.
3. How to choose a voice and test three before committing.
4. Voice licensing: each voice model carries its own licence and some restrict commercial use. Tell me to check before publishing paid audio.
5. Honesty: never imply the voice is human; note how platforms label synthetic audio.
6. Batch outline for 10 files.
Output: ①local vs cloud ②install ③one-command example ④voice test plan ⑤licence checklist ⑥disclosure line to use.
"""),
    P("en-12", "en", "tools", "Let an AI drive the browser for the boring forms",
      "browser-use·automation", "github.com/browser-use/browser-use", """
Role: You are an automation engineer who refuses to break a site's terms.
Tool: browser-use/browser-use. Open source, lets an LLM drive a real browser.
Input: the repetitive web task, the site, how often, whether I am already signed in.
Rules:
1. Check the site's terms and robots first; if automation is forbidden, say no and stop.
2. Break the task into steps and mark which need a human (CAPTCHA, 2FA, payment).
3. Never store my password in the script. Use a browser profile I sign into myself.
4. Dry-run one item and show me the steps before anything is submitted.
5. Define stop conditions (unexpected page, price change, confirm dialog).
Output: ①go/no-go ②step map ③non-secret setup ④dry-run plan ⑤stop conditions.
"""),
]

# 4. 글쓰기·콘텐츠 (KR 6 · EN 4)
CONTENT = [
    P("kr-19", "ko", "content", "쇼츠 첫 3초, 10개 뽑아 제일 센 것만 쓰기",
      "쇼츠·릴스·후킹", "HARU PRESS · 콘텐츠 01", """
[역할] 너는 스크롤을 멈추게 하는 첫 문장만 파는 카피라이터다.
[입력] 주제: (한 줄) / 보는 사람: / 실제로 보여줄 것(사실): / 플랫폼: (쇼츠·릴스 세로 영상)
[규칙]
1. 첫 3초에 띄울 자막 후보 10개. 각 12자 이내, 소리 내어 읽었을 때 걸리지 않게.
2. 방식이 겹치지 않게: 질문형 / 숫자형 / 반전형 / 손해 경고형 / 비교형을 섞어.
3. 사실로 증명할 수 있는 것만 남기고, 과장인 후보는 '과장' 표시를 해서 알려줘.
4. 후보마다 예상 반응 1줄(멈출 이유).
5. 최종 1개를 고르고 이유 2문장, 그 문장에 바로 이어질 다음 한 줄.
[출력] 10개 표(후보/방식/과장 여부/반응) → 추천 1개 + 다음 문장
↓ 주제와 보여줄 사실을 적어 전송 ↓
"""),
    P("kr-20", "ko", "content", "45초 릴스 대본, 컷마다 화면 지시까지",
      "숏폼 대본·콘티", "HARU PRESS · 콘텐츠 02", """
[역할] 너는 30~45초 세로 영상 대본을 컷 단위로 쓰는 작가다. 촬영자가 그대로 따라 할 수 있어야 한다.
[입력] 주제·제품: / 실제로 보여줄 화면이나 사물: / 마지막에 하게 할 행동(댓글 키워드·저장·링크): / 길이: 45초
[규칙]
1. 16~18컷, 컷마다 1.5~2초. 표 열: 시간 | 화면(무엇이 보이나) | 자막(2줄 이내) | 나레이션.
2. 0~3초에 후킹 2컷. 3. 자막은 한 줄 14자 이내.
4. 나레이션 전체 글자 수를 계산해 45초(초당 6자 기준)에 맞는지 검산해서 보여줘.
5. 마지막 3초는 요청한 행동 하나만.
6. 내가 안 준 화면·수치를 만들지 마.
[출력] ①컷 표 ②나레이션 전문(이어 읽기용) ③촬영 체크 3개
↓ 주제와 보여줄 것을 적어 전송 ↓
"""),
    P("kr-21", "ko", "content", "스레드 7타래, 저장되는 구조로 쓰기",
      "스레드·타래·바이럴", "HARU PRESS · 콘텐츠 03", """
[역할] 너는 저장과 공유가 많이 되는 스레드를 쓰는 사람이다.
[입력] 하고 싶은 말 하나: / 근거(내 경험·숫자·사실): / 독자: / 타래 수: 7
[규칙]
1. 1/7 첫 글은 25자 이내 후크. 링크·해시태그 금지.
2. 2~6번은 한 글에 한 가지만, 3줄 이내. 각 글은 앞 글을 안 봐도 읽히게.
3. 7번은 행동 하나를 권하는 두 줄 CTA.
4. 내가 안 준 수치·경험을 만들지 마.
5. 마지막에 링크를 둘 고정 답글 1개.
6. 각 글의 글자 수를 붙여.
[출력] 1/7~7/7 전문 + 고정 답글 + 글자 수
↓ 말하고 싶은 것과 근거를 적어 전송 ↓
"""),
    P("kr-22", "ko", "content", "블로그 목차부터 뽑기 (검색 의도 역설계)",
      "블로그·SEO·목차", "HARU PRESS · 콘텐츠 04", """
[역할] 너는 검색해서 들어온 사람이 끝까지 읽게 만드는 블로그 구조를 짜는 사람이다.
[입력] 키워드(사람들이 검색할 말): / 내가 실제로 아는 것: / 비슷한 글에서 아쉬운 점:
[규칙]
1. 검색 의도를 3가지로 나눠(정보 / 비교 / 실행) 각각 제목 후보 2개.
2. H2 5~7개 목차, 각 H2 아래에 '여기서 답할 질문' 1줄.
3. 첫 150자 안에 결론을 먼저 쓰는 도입을 설계.
4. 내가 아는 것 밖의 내용은 [조사 필요]로 표시.
5. 표나 체크리스트를 넣을 자리 2곳.
[출력] ①의도 3분류 ②제목 6개 ③목차 표 ④도입 첫 문단 ⑤조사 필요 목록
↓ 키워드와 아는 것을 적어 전송 ↓
"""),
    P("kr-23", "ko", "content", "뉴스레터 한 편: 제목 5개 + 3단 본문",
      "뉴스레터·이메일", "HARU PRESS · 콘텐츠 05", """
[역할] 너는 열람률을 보고 써 온 뉴스레터 편집자다.
[입력] 이번 호 주제: / 독자가 얻어 갈 것 하나: / 사례·수치: / 분량: 600자
[규칙]
1. 제목 5개: 숫자형 / 질문형 / 반전형 / 손실 회피형 / 한 단어형. 스팸성 단어는 금지.
2. 본문 3단: 문제 → 내가 해 본 것 → 오늘 할 한 가지.
3. 문단 3줄 이내, 한 문장 25자 안팎.
4. 링크는 [링크] 자리로만 표시.
5. 사례는 내가 준 것만. 6. 마지막 한 줄은 다음 호 예고.
[출력] ①제목 5개 ②본문 ③프리헤더 1줄 ④다음 호 예고 1줄
↓ 주제와 사례를 적어 전송 ↓
"""),
    P("kr-24", "ko", "content", "글 하나로 쇼츠·스레드·블로그·뉴스레터 5개 뽑기",
      "재활용·멀티채널", "HARU PRESS · 콘텐츠 06", """
[역할] 너는 하나의 재료로 여러 채널을 굴리는 콘텐츠 편집자다.
[입력] 원문(내가 쓴 글·메모): / 채널 우선순위: / 금지 규칙: (예: 첫 글에 링크 넣지 않기)
[규칙]
1. 원문에서 '남에게 말해 줄 만한 사실' 3개만 먼저 뽑아.
2. 그 사실로 5종을 만들어: 쇼츠 후크 3개 / 스레드 5타래 / 블로그 목차 1개 / 뉴스레터 도입 3줄 / 카톡 공유 문구 1개.
3. 채널마다 말투를 바꾸되 사실은 그대로.
4. 원문에 없는 숫자·사례 금지.
5. 산출물마다 글자 수 표시.
[출력] ①핵심 사실 3개 ②5종 산출물 ③어느 채널부터 낼지 순서 1줄
↓ 원문을 붙여넣고 전송 ↓
"""),
    P("en-13", "en", "content", "10 hooks for a 30-second short",
      "short-form hooks", "HARU PRESS · Content 01", """
Role: You are a short-form copywriter who only sells the first line.
Input: topic (one line), audience, the real thing the viewer will see, platform.
Rules:
1. Ten on-screen hook lines for the first 3 seconds. Max 12 words, easy to read aloud.
2. Mix the mechanisms: question, number, reversal, cost of ignoring, comparison.
3. Keep only hooks the footage can prove. Mark any overclaim as [stretch].
4. One line per hook on why a viewer would stop.
5. Pick one, justify it in two sentences, and write the next line that follows it.
Output: table (hook / mechanism / proof / why stop) → pick + next line.
"""),
    P("en-14", "en", "content", "One idea into a 7-post thread",
      "thread writing", "HARU PRESS · Content 02", """
Role: You are a thread writer whose posts get saved and shared.
Input: the single idea, my evidence (experience, numbers, facts), the reader.
Rules:
1. Post 1 is a hook under 20 words. No links, no hashtags.
2. Posts 2-6 carry one point each, three lines maximum, and each must read alone.
3. Post 7 has a two-line call to one action.
4. Never invent numbers or stories I did not give.
5. Add a pinned reply slot for the link at the end.
6. Show the word count of each post.
Output: 1/7 to 7/7 + pinned reply + word counts.
"""),
    P("en-15", "en", "content", "Outline that matches search intent",
      "blog·SEO outline", "HARU PRESS · Content 03", """
Role: You are an editor who structures posts so searchers stay to the end.
Input: the keyword people actually type, what I genuinely know, what competing posts get wrong.
Rules:
1. Split intent into three kinds (learn / compare / do) with two title options each.
2. Five to seven H2s, each with the exact question it answers.
3. Design an opening that gives the answer within the first 100 words.
4. Mark anything outside my knowledge as [research needed].
5. Name two places for a table or checklist.
Output: ①intent split ②six titles ③outline table ④opening paragraph ⑤research list.
"""),
    P("en-16", "en", "content", "One long video into eight short posts",
      "repurposing", "HARU PRESS · Content 04", """
Role: You are a content editor who turns one asset into a week of posts without repeating yourself.
Input: the transcript or notes, the platforms I use, anything I must not say.
Rules:
1. Pull six self-contained moments (a claim, a number, a mistake, a demo, a quote, a result).
2. Map them into eight posts: 3 hooks, 3 single-point posts, 1 carousel outline, 1 newsletter intro.
3. Each post must make sense with no video attached.
4. No new facts; quote the transcript where you use a number.
5. Give a posting order and one line on why that order.
Output: ①six moments ②eight posts ③posting order.
"""),
]

# 5. 업무·리서치 (KR 6 · EN 4)
RESEARCH = [
    P("kr-25", "ko", "research", "계약서·공고문에서 '돈과 기한'만 뽑아내기",
      "계약·공고·위험 조항", "HARU PRESS · 업무 01", """
[역할] 너는 계약서와 공고문을 읽고 위험한 조항만 표시하는 검토자다. 너는 변호사가 아니며 법률 자문을 하는 것이 아니다.
[입력] 문서 전문: (붙여넣기) / 내 입장: (갑/을, 신청자) / 걱정되는 것:
[규칙]
1. 표 열: 조항 위치 | 내용 요약 | 내게 유리·불리·중립 | 확인할 것.
2. 돈(금액·지급·환수), 기한(착수·완료·지연), 해지·위약, 비밀유지 4가지는 반드시 훑어.
3. 원문 문구를 그대로 인용해 근거를 붙여.
4. 없는 조항은 '없음(그래서 위험)'으로 표시.
5. 마지막에 사인 전 질문 3개, 그리고 전문가 확인이 필요한 지점 1줄.
[출력] ①조항 표 ②가장 위험한 3개 ③사인 전 질문 3개
↓ 문서 전문을 붙여넣고 전송 ↓
"""),
    P("kr-26", "ko", "research", "300쪽 보고서를 3줄로, 결론부터",
      "긴 문서 요약", "HARU PRESS · 업무 02", """
[역할] 너는 긴 문서를 읽고 '결정에 필요한 것'만 남기는 분석가다.
[입력] 문서: (붙여넣기, 길면 나눠서) / 내가 결정할 것: / 내게 주어진 시간: 5분
[규칙]
1. 3줄 요약: 첫 줄은 결론, 둘째는 근거 숫자, 셋째는 조건과 예외.
2. 그다음 '결정해야 할 것'을 최대 3개 표로(선택지 / 장단점 / 추천).
3. 문서에 없는 내용은 쓰지 말고 [문서에 없음]으로.
4. 페이지나 조항 번호가 있으면 붙여.
5. 5분 안에 읽을 순서 3단계.
[출력] ①3줄 요약 ②결정 표 ③먼저 읽을 곳 3개 ④더 필요한 자료 1개
↓ 문서와 결정할 것을 적어 전송 ↓
"""),
    P("kr-27", "ko", "research", "회의록을 '담당·기한' 있는 표로 바꾸기",
      "회의록·액션아이템", "HARU PRESS · 업무 03", """
[역할] 너는 회의가 끝나면 결정과 할 일만 남기는 진행자다.
[입력] 회의 메모·녹취록: (붙여넣기) / 참석자 이름: / 회의 목적:
[규칙]
1. 표 열: 할 일 | 담당 | 기한 | 근거(발언 인용). 담당이 안 정해졌으면 [미정]으로 두고, 왜 정해야 하는지 1줄.
2. 결정된 것과 논의만 된 것을 분리.
3. 기한이 말로만 나왔으면('다음 주쯤') 날짜 후보 1개를 제안하고 [확인] 표시.
4. 5개가 넘으면 상위 3개에 별표.
5. 회의에서 안 나온 아이디어는 넣지 마.
[출력] ①결정 목록 ②액션 표 ③다음 회의에서 확인할 것 3개
↓ 회의 메모를 붙여넣고 전송 ↓
"""),
    P("kr-28", "ko", "research", "비교표는 기준을 먼저 못 박아야 답이 보인다",
      "비교·구매·도입 검토", "HARU PRESS · 업무 04", """
[역할] 너는 같은 잣대로만 비교하는 구매·도입 심사자다.
[입력] 비교할 것 3~5개: / 내 상황(예산·기간·규모): / 중요하게 보는 것:
[규칙]
1. 비교 기준 6개를 먼저 제시하고 가중치(높음·보통·낮음)를 붙여. 내가 중요하다고 한 것은 반드시 포함.
2. 각 칸은 '확인된 사실 / 추정 / 모름'으로 구분. 모르는 칸은 [모름]으로 비워.
3. 출처가 있으면 붙여. 없는 수치를 만들면 실패.
4. 점수는 가중치로 계산해 총점.
5. 결론은 '내 상황에서' 하나만. 조건이 바뀌면 뒤집히는 경우도 1줄.
[출력] ①기준·가중치 ②비교표 ③총점 ④결론 + 뒤집히는 조건
↓ 비교할 것과 내 상황을 적어 전송 ↓
"""),
    P("kr-29", "ko", "research", "엉망인 표, 이상한 값부터 잡는 정리 프롬프트",
      "데이터 정리·이상치", "HARU PRESS · 업무 05", """
[역할] 너는 지저분한 표를 다시 쓸 수 있는 데이터로 만드는 정리 담당자다.
[입력] 표(CSV 또는 붙여넣기): / 이 표로 답하려는 질문:
[규칙]
1. 먼저 이상한 값만 보고: 빈칸, 섞인 날짜 형식, 다른 단위, 중복, 범위를 벗어난 숫자. 각각 몇 개인지 세어서.
2. 정리 규칙을 표로 제안(무엇을 어떻게 바꿀지). 내 승인 없이 값을 지우지 마.
3. 정리 후에도 원본 열 이름은 유지.
4. 질문에 답할 때는 정리 전과 후 숫자를 같이 보여줘.
5. 원본에서 유추한 값은 [추정]으로.
[출력] ①이상치 목록(개수) ②정리 규칙 표 ③정리된 표 ④질문에 대한 답 + 근거
↓ 표와 질문을 붙여넣고 전송 ↓
"""),
    P("kr-30", "ko", "research", "리서치 질문 하나를 검색어 12개로 쪼개기",
      "리서치 설계·검색어", "HARU PRESS · 업무 06", """
[역할] 너는 리서치를 '검색 가능한 단위'로 쪼개는 조사 설계자다.
[입력] 큰 질문: / 이미 아는 것·가진 자료: / 시간·예산 한도:
[규칙]
1. 큰 질문을 하위 질문 4개로. 각 하위 질문에 검색어 3개(한국어 2, 영어 1)를 실제 검색창에 넣을 문장으로.
2. 검색어마다 '어디서 볼지'(공공데이터·논문·뉴스·커뮤니티) 1곳.
3. 한도 안에 끝나는 순서로 정리.
4. 답이 안 나올 가능성이 큰 질문에 표시.
5. 내가 가진 자료로 이미 답할 수 있는 질문은 빼고 그 이유 1줄.
[출력] ①하위 질문 4개 ②검색어 12개 표 ③조사 순서 ④예상 결론 형태
↓ 큰 질문과 가진 자료를 적어 전송 ↓
"""),
    P("en-17", "en", "research", "A 60-page report in 5 minutes",
      "long document summary", "HARU PRESS · Work 01", """
Role: You are an analyst who keeps only what a decision needs.
Input: the report (paste in parts if long), the decision I face, my time budget (5 minutes).
Rules:
1. Three-line summary: conclusion, the numbers behind it, the exceptions.
2. Then at most 3 decisions as a table (options / trade-off / recommendation).
3. Never add facts that are not in the document. Mark gaps [not in report].
4. Cite page or section numbers when they exist.
5. Give a reading order for 5 minutes.
Output: ①3-line summary ②decision table ③3 sections to read first ④one missing input.
"""),
    P("en-18", "en", "research", "Meeting notes into an action table with owners",
      "meeting notes·actions", "HARU PRESS · Work 02", """
Role: You are the facilitator who leaves a meeting with only decisions and actions.
Input: the notes or transcript, attendee names, the purpose of the meeting.
Rules:
1. Table columns: action | owner | due | evidence (quote the line).
2. If no owner was set, write [unassigned] and one line on why it matters.
3. Separate what was decided from what was only discussed.
4. When a deadline was spoken loosely ("next week"), propose one date and tag it [confirm].
5. If there are more than five actions, star the top three.
6. Do not add ideas that were not in the meeting.
Output: ①decisions ②action table ③three things to confirm at the next meeting.
"""),
    P("en-19", "en", "research", "A comparison table that doesn't cheat",
      "comparison·purchase", "HARU PRESS · Work 03", """
Role: You are a buyer's reviewer who compares only on fixed criteria.
Input: 3-5 options, my situation (budget, timeline, scale), what I care about.
Rules:
1. Propose six criteria first, each weighted high / medium / low. Include what I said matters.
2. Every cell is a confirmed fact, an estimate, or [unknown]. Leave unknowns blank rather than guessing.
3. Attach a source where one exists. No invented specs, ever.
4. Score with the weights and show the totals.
5. Give one recommendation for my situation, plus the one condition that would flip it.
Output: ①criteria and weights ②table ③totals ④recommendation and flip condition.
"""),
    P("en-20", "en", "research", "Messy CSV into a clean table plus rules",
      "data cleanup", "HARU PRESS · Work 04", """
Role: You are a data janitor who never silently deletes a row.
Input: the table, the question I want it to answer.
Rules:
1. Report anomalies first with counts: blanks, mixed date formats, mixed units, duplicates, out-of-range numbers.
2. Propose cleaning rules as a table (what changes, how, why). Wait for my approval before applying destructive changes.
3. Keep the original column names.
4. When answering the question, show the number before and after cleaning.
5. Tag inferred values [inferred].
Output: ①anomaly counts ②cleaning rules ③cleaned table ④answer with evidence.
"""),
]

PROMPTS = FORMULA + BUILD + TOOLS + CONTENT + RESEARCH

# 공통 안전장치
# 모든 프롬프트에 "내가 준 자료 밖의 사실은 만들지 말 것"을 한 줄로 보장한다.
# 이미 같은 취지의 규칙이 있는 카드는 건드리지 않는다.
GUARD_KO = "※ 입력에 없는 숫자·사실·사례는 만들지 마. 필요한 값은 [확인 필요]로 남긴다."
GUARD_EN = "※ Never invent numbers, facts or examples I did not give. Mark gaps [verify]."
GUARD_RE = re.compile(
    r"(만들지 마|만들지 말고|없는 숫자·사실|없는 수치|내가 준 것만|추측하?지"
    r"|\[모름\]|\[확인 필요\]|\[문서에 없음\]|\[조사 필요\]|\[추정\]"
    r"|Never invent|No invented|no new facts|not in the|no made-up|No fake"
    r"|never silently|Don't invent|Never add facts|no \"best\")"
)


def _with_guard(p):
    if GUARD_RE.search(p["text"]):
        return p
    marker = "[출력]" if p["lang"] == "ko" else "Output:"
    guard = GUARD_KO if p["lang"] == "ko" else GUARD_EN
    text = p["text"].replace(marker, guard + "\n" + marker, 1)
    return dict(p, text=text)


PROMPTS = [_with_guard(p) for p in PROMPTS]

LINKS = {
    "free_kit_kr": "https://3948226864941.gumroad.com/l/ai-starter-kit-free-kr",
    # 2026-12-27 확인: 아래 두 링크는 한국어 9쪽 키트가 아니라 별도 상품 The Gentle Brain 무료 5쪽(English)이다.
    # 한국어 9쪽 키트의 영어판은 없다. 라벨을 상품과 맞게 표기한다.
    "free_kit_global": "https://3948226864941.gumroad.com/l/gentle-brain-free",
    "free_kit_itch": "https://harupress.itch.io/gentle-brain-free",
    "kit_standard_gumroad": "https://3948226864941.gumroad.com/l/ai-solopreneur-kit",
    "kit_complete_gumroad": "https://3948226864941.gumroad.com/l/ai-solopreneur-kit-complete",
    "kit_standard_kofi": "https://ko-fi.com/s/961f4f1b77",
    "kit_complete_kofi": "https://ko-fi.com/s/e32a90c6d7",
    "kit_standard_itch": "https://harupress.itch.io/ai-solo-business-os",
    "kit_complete_itch": "https://harupress.itch.io/ai-solo-business-os-complete",
    "gentle_basic_gumroad": "https://3948226864941.gumroad.com/l/gentle-brain",
    "gentle_complete_gumroad": "https://3948226864941.gumroad.com/l/gentle-brain-complete",
    "gentle_basic_itch": "https://harupress.itch.io/gentle-brain",
    "gentle_complete_itch": "https://harupress.itch.io/gentle-brain-complete",
    "kids_workbook_gumroad": "https://3948226864941.gumroad.com/l/kids-early-math-workbook",
    "kids_workbook_itch": "https://harupress.itch.io/kids-early-math-workbook",
    "solo_book_gumroad": "https://3948226864941.gumroad.com/l/solo-operating-system",
    "solo_book_itch": "https://harupress.itch.io/solo-operating-system",
    "wall_art_gumroad": "https://3948226864941.gumroad.com/l/minimalist-wall-art-bundle",
    "wall_art_itch": "https://harupress.itch.io/minimalist-wall-art-bundle",
    "storybook_gumroad": "https://3948226864941.gumroad.com/l/olive-little-owl-storybook",
    "storybook_itch": "https://harupress.itch.io/olive-little-owl-storybook",
    "wedding_standard_gumroad": "https://3948226864941.gumroad.com/l/ai-wedding-video-standard",
    "wedding_allinone_gumroad": "https://3948226864941.gumroad.com/l/ai-wedding-video-all-in-one",
    "wedding_standard_itch": "https://harupress.itch.io/ai-wedding-video-standard",
    "wedding_allinone_itch": "https://harupress.itch.io/ai-wedding-video-all-in-one",
    "kofi_shop": "https://ko-fi.com/harupress",
    "email": "01091433368z@gmail.com",
    "kmong_profile": "https://kmong.com/@%ED%95%98%EB%A3%A8%ED%94%84%EB%A0%88%EC%8A%A4",  # 공개 프로필 @하루프레스
    "coupang_partners": None,   # 쿠파 파트너스 링크 확정 시
}

OFFERS = [
    {
        "id": "free",
        "kicker": "먼저 공짜로",
        "badge": "$0 · 9쪽 PDF",
        "title": "AI 실전 맛보기 키트",
        "desc": "9쪽 PDF · 유튜브·릴스 훅 문형 5종 + 1인 사업 AI 세팅 체크리스트 + 상세페이지 카피 프롬프트 3종 + 하루프레스 판매 중 상품 13곳 안내. 이메일만 있으면 받습니다.",
        "featured": True,
        "images": [
            {"src": "assets/offers/free.jpg", "alt": "AI 실전 맛보기 키트 무료 PDF 표지 (9쪽)"},
            {"src": "assets/offers/free-1.jpg", "alt": "무료 키트 3쪽: 유튜브·릴스 훅 문형 5종"},
            {"src": "assets/offers/free-2.jpg", "alt": "무료 키트 5쪽: 상세페이지 카피 1분 프롬프트"},
        ],
        "links": [
            {"label": "한국어판 받기 · 9쪽 PDF", "href": "free_kit_kr", "primary": True},
            {"label": "English: The Gentle Brain 무료 5쪽", "href": "free_kit_global", "primary": False},
        ],
    },
    {
        "id": "intl",
        "kicker": "해외 · 고단가",
        "badge": "$29 / $49",
        "title": "AI Solo Business OS",
        "desc": "Run quotes, invoices, overdue reminders and client follow-ups from one Google Sheet (Apps Script included). Standard $29 / Complete $49.",
        "featured": False,
        "images": [
            {"src": "assets/offers/intl.jpg", "alt": "AI Solopreneur Automation Kit 표지"},
            {"src": "assets/offers/intl-1.jpg", "alt": "100개 프롬프트 라이브러리 미리보기"},
            {"src": "assets/offers/intl-2.jpg", "alt": "구글시트 워크북 미리보기"},
        ],
        "links": [
            {"label": "Gumroad $29", "href": "kit_standard_gumroad", "primary": True},
            {"label": "Gumroad $49", "href": "kit_complete_gumroad", "primary": False},
            {"label": "Ko-fi $29", "href": "kit_standard_kofi", "primary": False},
            {"label": "Ko-fi $49", "href": "kit_complete_kofi", "primary": False},
            {"label": "itch.io $29", "href": "kit_standard_itch", "primary": False},
            {"label": "itch.io $49", "href": "kit_complete_itch", "primary": False},
        ],
    },
    {
        "id": "gentle",
        "kicker": "영문 · 인쇄용",
        "badge": "$7.99 / $19.99",
        "title": "The Gentle Brain",
        "desc": "30 Printable Activity & Planner Pages $7.99 · Complete Collection 115 pages $19.99.",
        "featured": False,
        "images": [
            {"src": "assets/offers/gentle.jpg", "alt": "The Gentle Brain Activity & Planner Book 표지"},
            {"src": "assets/offers/gentle-1.jpg", "alt": "The Gentle Brain 안쪽 4쪽 미리보기"},
            {"src": "assets/offers/gentle-2.jpg", "alt": "The Gentle Brain 플래너 페이지 미리보기"},
        ],
        "links": [
            {"label": "Gumroad $7.99", "href": "gentle_basic_gumroad", "primary": True},
            {"label": "Gumroad $19.99", "href": "gentle_complete_gumroad", "primary": False},
            {"label": "itch.io $7.99", "href": "gentle_basic_itch", "primary": False},
            {"label": "itch.io $19.99", "href": "gentle_complete_itch", "primary": False},
        ],
    },
    {
        "id": "kids",
        "kicker": "영문 · 유아·초등",
        "badge": "$9.99",
        "title": "Kids Early Math, Tracing & Coloring Workbook",
        "desc": "52 Printable Pages · Ages 4-8 · US Letter + A4 · 정답지·수료증 포함.",
        "featured": False,
        "images": [
            {"src": "assets/offers/kids.jpg", "alt": "Kids Early Math, Tracing & Coloring Workbook 표지"},
            {"src": "assets/offers/kids-1.jpg", "alt": "Kids Workbook 안쪽 1 미리보기"},
            {"src": "assets/offers/kids-2.jpg", "alt": "Kids Workbook 안쪽 2 미리보기"},
        ],
        "links": [
            {"label": "Gumroad $9.99", "href": "kids_workbook_gumroad", "primary": True},
            {"label": "itch.io $9.99", "href": "kids_workbook_itch", "primary": False},
        ],
    },
    {
        "id": "solo_book",
        "kicker": "영문 · 전자책",
        "badge": "$14.99",
        "title": "The Solo Operating System",
        "desc": "30-Day Field Manual for One-Person Builders · 48 pages · 4 systems, 30-day protocol, 5 worksheets.",
        "featured": False,
        "images": [
            {"src": "assets/offers/solo.jpg", "alt": "The Solo Operating System 표지"},
            {"src": "assets/offers/solo-1.jpg", "alt": "The Solo Operating System 챕터 미리보기"},
            {"src": "assets/offers/solo-2.jpg", "alt": "The Solo Operating System 워크시트 미리보기"},
        ],
        "links": [
            {"label": "Gumroad $14.99", "href": "solo_book_gumroad", "primary": True},
            {"label": "itch.io $14.99", "href": "solo_book_itch", "primary": False},
        ],
    },
    {
        "id": "wall_art",
        "kicker": "영문 · 인쇄용",
        "badge": "$12.99",
        "title": "Minimalist Printable Wall Art Bundle",
        "desc": "6 designs · 5 sizes · 300 DPI PNG + vector PDF · 60 print files.",
        "featured": False,
        "images": [
            {"src": "assets/offers/wall-art.jpg", "alt": "Minimalist Printable Wall Art Bundle 표지"},
            {"src": "assets/offers/wall-art-1.jpg", "alt": "벽아트 프린트 구성 미리보기"},
            {"src": "assets/offers/wall-art-2.jpg", "alt": "벽아트 5가지 사이즈 미리보기"},
        ],
        "links": [
            {"label": "Gumroad $12.99", "href": "wall_art_gumroad", "primary": True},
            {"label": "itch.io $12.99", "href": "wall_art_itch", "primary": False},
        ],
    },
    {
        "id": "storybook",
        "kicker": "영문 · 유아·초등",
        "badge": "$9.99",
        "title": "Olive the Little Owl and the Big Night Sky",
        "desc": "32-page bedtime picture book + coloring & activity pages · Ages 3 to 7 · US Letter + A4 · 300 DPI.",
        "featured": False,
        "images": [
            {"src": "assets/offers/story.jpg", "alt": "Olive the Little Owl and the Big Night Sky 표지"},
            {"src": "assets/offers/story-1.jpg", "alt": "이야기 페이지 미리보기"},
            {"src": "assets/offers/story-2.jpg", "alt": "활동 페이지 미리보기"},
        ],
        "links": [
            {"label": "Gumroad $9.99", "href": "storybook_gumroad", "primary": True},
            {"label": "itch.io $9.99", "href": "storybook_itch", "primary": False},
        ],
    },
    {
        "id": "wedding",
        "kicker": "해외 · 웨딩 DIY",
        "badge": "$29 / $49",
        "title": "AI Wedding Video 4-in-1 DIY Kit",
        "desc": "60s split-screen AI opener, 3-5 min reception film, parent tribute, Save the Date & interactive web workbook. Standard $29 / All-in-One $49.",
        "featured": False,
        "images": [
            {"src": "assets/offers/wedding.jpg?v=20261218v3", "alt": "AI Wedding Video 4-in-1 DIY Kit v3.0 표지"},
            {"src": "assets/offers/wedding-1.jpg?v=20261218v3", "alt": "v3.0 성장 타임라인 6컷 미리보기"},
            {"src": "assets/offers/wedding-2.jpg?v=20261218v3", "alt": "v3.0 첫 만남 장면 스틸컷"},
        ],
        "links": [
            {"label": "Gumroad $49", "href": "wedding_allinone_gumroad", "primary": True},
            {"label": "Gumroad $29", "href": "wedding_standard_gumroad", "primary": False},
            {"label": "itch.io $49", "href": "wedding_allinone_itch", "primary": False},
            {"label": "itch.io $29", "href": "wedding_standard_itch", "primary": False},
        ],
    },
]

# 크몽: url 이 있으면 '판매 중' 카드, 없으면 '심사 중' 목록.
# 2026-12-26 크몽 판매관리 실측: 전체 18 = 판매 중 15 · 승인 전 2(#943731·#968742) · 비승인 1(#930225).
# 판매 중 15건 중 #891489·#800221 2건은 루센트(인테리어) 상품이라 하루프레스 아카이브에는 넣지 않는다.
# 그래서 하루프레스 판매 중 = 13건(아래 url 있는 13건) · 승인 대기 2건(url 없음). 2026-12-27 대조 확인.
KMONG = [
    {"no": "#927662", "title": "AI 콘텐츠 공장: 하루 30분 30일치 콘텐츠", "price": "29,000원", "note": "PDF 158쪽", "url": "https://kmong.com/gig/927662"},
    {"no": "#928836", "title": "AI 사무실: 1인 사업 문서 자동화 프롬프트 150", "price": "29,000원", "note": "PDF 144쪽", "url": "https://kmong.com/gig/928836"},
    {"no": "#930507", "title": "팔리는 상세페이지 카피: AI 시트 프롬프트 100", "price": "39,000원~", "note": "PDF 138쪽", "url": "https://kmong.com/gig/930507"},
    {"no": "#931224", "title": "업무 자동화 세팅: 반복 업무 2일 만에 자동화", "price": "199,000원~", "url": "https://kmong.com/gig/931224"},
    {"no": "#936118", "title": "소상공인 리뷰·문의 AI 답변 초안 세팅 및 월정액", "price": "49,000원~", "url": "https://kmong.com/gig/936118"},
    {"no": "#946410", "title": "AI 웨딩 식전영상 4종 올인원 셀프 키트", "price": "29,000원~", "url": "https://kmong.com/gig/946410"},
    {"no": "#966269", "title": "부모님 감사영상: 사진이 움직이는 AI 식중·식전영상", "price": "49,000원~", "url": "https://kmong.com/gig/966269"},
    {"no": "#966332", "title": "AI 웨딩 스냅: 시안 고르고 완성하는 웨딩 화보", "price": "39,000원~", "url": "https://kmong.com/gig/966332"},
    {"no": "#966386", "title": "웰컴보드/포토테이블 액자: 웨딩 인쇄용 PDF", "price": "49,000원~", "url": "https://kmong.com/gig/966386"},
    {"no": "#968138", "title": "2027 정미년 신년운세 셀프리딩 가이드 34쪽 PDF", "price": "9,000원", "url": "https://kmong.com/gig/968138"},
    {"no": "#968336", "title": "2027 정미년 나의 맞춤 사주 리포트 PDF", "price": "19,000원~", "url": "https://kmong.com/gig/968336"},
    {"no": "#968518", "title": "견적 계산기 + 상담 접수 웹앱 제작: 3일 납품", "price": "69,000원~", "url": "https://kmong.com/gig/968518"},
    {"no": "#968859", "title": "릴스·쇼츠·틱톡 숏폼 월정액: 8·16·30편", "price": "149,000원~", "url": "https://kmong.com/gig/968859"},
    {"no": "#943731", "title": "1인 사업 운영 자동화: 견적·정산·응대 구글시트", "price": "49,000원~", "url": None},
    {"no": "#968742", "title": "인스타 DM 키워드 응답 세팅", "price": "190,000원~", "url": None},
]


def build():
    return {
        "brand": {
            "name": "HARU PRESS",
            "tagline": "복사해서 바로 쓰는 AI 프롬프트 & 도구",
            "updated": "2026-12-27",
        },
        "meta": {
            "count_ko": sum(1 for p in PROMPTS if p["lang"] == "ko"),
            "count_en": sum(1 for p in PROMPTS if p["lang"] == "en"),
            "source_ko": "HARU PRESS 오리지널 프롬프트 (2026-12 작성)",
            "source_en": "HARU PRESS original prompts (written 2026-12)",
        },
        "categories": CATEGORIES,
        "prompts": PROMPTS,
        "links": LINKS,
        "offers": OFFERS,
        "kmong": KMONG,
    }


def validate(data):
    problems = []
    for c in CATEGORIES:
        n = sum(1 for p in data["prompts"] if p["cat"] == c["id"])
        if n != 10:
            problems.append("category %s has %d (want 10)" % (c["id"], n))
    ko = sum(1 for p in data["prompts"] if p["lang"] == "ko")
    en = sum(1 for p in data["prompts"] if p["lang"] == "en")
    if (ko, en) != (30, 20):
        problems.append("lang counts %d/%d (want 30/20)" % (ko, en))
    if len(data["prompts"]) != 50:
        problems.append("total %d (want 50)" % len(data["prompts"]))
    ids = [p["id"] for p in data["prompts"]]
    if len(set(ids)) != len(ids):
        problems.append("duplicate ids")
    titles = [p["title"] for p in data["prompts"]]
    if len(set(titles)) != len(titles):
        problems.append("duplicate titles")
    for lang in ("ko", "en"):
        seq = [p["id"] for p in data["prompts"] if p["lang"] == lang]
        if seq != sorted(seq):
            problems.append("ids not in order for %s: %s" % (lang, seq[:4]))
    for p in data["prompts"]:
        blocks = ("[역할]", "[입력]", "[규칙]", "[출력]") if p["lang"] == "ko" else ("Role:", "Input:", "Rules:", "Output:")
        for b in blocks:
            if b not in p["text"]:
                problems.append("%s missing %s" % (p["id"], b))
        if len(p["text"]) < 280:
            problems.append("%s too short (%d)" % (p["id"], len(p["text"])))
    # 크몽 상품명(kmong)은 실제 등록된 상품 이름을 그대로 옮긴 것이라 금지어 검사에서 제외한다
    scan = {k: v for k, v in data.items() if k != "kmong"}
    blob = json.dumps(scan, ensure_ascii=False)
    for w in FORBIDDEN:
        if w in blob:
            where = [p["id"] for p in data["prompts"] if w in json.dumps(p, ensure_ascii=False)]
            problems.append("forbidden word '%s' in %s" % (w, where or "site copy"))
    # AI 티 나는 짝대기 금지: em-dash, en-dash, box-drawing (U+2014 / U+2013 / U+2500)
    dash_re = re.compile("[\u2014\u2013\u2015\u2500]")
    hits = dash_re.findall(blob)
    if hits:
        where = [p["id"] for p in data["prompts"] if dash_re.search(json.dumps(p, ensure_ascii=False))]
        problems.append("dash-like char x%d in %s" % (len(hits), where or "site copy"))
    return problems


def main():
    data = build()
    problems = validate(data)
    out = os.path.join(HERE, "data.json")
    if problems:
        print("VALIDATION FAILED")
        for p in problems:
            print("  -", p)
        raise SystemExit(1)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("wrote %s" % out)
    print("prompts: %d (ko %d / en %d)" % (len(data["prompts"]), data["meta"]["count_ko"], data["meta"]["count_en"]))
    print("categories: " + ", ".join("%s=%d" % (c["ko"], sum(1 for p in data["prompts"] if p["cat"] == c["id"])) for c in CATEGORIES))
    print("forbidden words: 0")
    print("dash-like chars: 0")

    # data.json 이 바뀌면 정적 HTML(index.html·en.html·sitemap.xml·robots.txt)을 같은 값으로 다시 심는다.
    import prerender
    prerender.main()


if __name__ == "__main__":
    main()
