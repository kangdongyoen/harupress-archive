# -*- coding: utf-8 -*-
"""HARU PRESS 아카이브 data.json 생성기.

출처(검증된 기존 산출물):
  - 한국어 30종: work/ai-publishing/pilot-03/kit/프롬프트팩/HARUPRESS_프롬프트120.csv (크몽 3호)
  - 영문 20종:   work/ai-publishing/global-ai-kit-01/kit/prompts/AI_Solopreneur_Prompt_Library_100.csv

이 스크립트는 data.json을 '한 번' 만들고, 이후 운영은 data.json을 직접 고친다
(링크·크몽 URL·쿠팡 링크는 data.json에서 한 줄만 바꾸면 켜진다).
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, ".."))

KR_CSV = os.path.join(BASE, "pilot-03/kit/프롬프트팩/HARUPRESS_프롬프트120.csv")
EN_CSV = os.path.join(BASE, "global-ai-kit-01/kit/prompts/AI_Solopreneur_Prompt_Library_100.csv")

CATEGORIES = [
    {"id": "quote", "ko": "견적·제안", "en": "Quote"},
    {"id": "money", "ko": "청구·수금", "en": "Money"},
    {"id": "reply", "ko": "응대·클레임", "en": "Reply"},
    {"id": "ops", "ko": "일정·발주", "en": "Ops"},
    {"id": "docs", "ko": "문서·계약", "en": "Docs"},
    {"id": "partner", "ko": "외주·협력", "en": "Partner"},
    {"id": "copy", "ko": "글·후기", "en": "Copy"},
]

# (번호, 카테고리, 카드 제목)
KR_SELECT = [
    (1, "quote", "현장 메모로 견적 항목 5~8줄 뽑기"),
    (2, "quote", "견적 메모를 품목·수량·단가 표로"),
    (7, "quote", "‘너무 비싸다’에 가격 안 내리고 답하기"),
    (61, "quote", "3문장 첫 제안 메시지"),
    (66, "quote", "답하고 싶게 만드는 제안 메시지로 다듬기"),
    (67, "quote", "‘지금은 괜찮다’에 3개월 뒤 명분 남기기"),
    (21, "money", "월 마감 메모 초안 (매출·매입·부가세·미수금)"),
    (23, "money", "분기 숫자 3분 요약 — 매출·마진·미수금·세금"),
    (31, "money", "미수금 1차 안내 문자"),
    (32, "money", "미수금 목록 표 — 경과일·단계까지"),
    (37, "money", "‘다음 달에 주겠다’ — 새 기한을 문서로 남기기"),
    (41, "reply", "고객 문의 답장 초안 (인사·답·다음 행동)"),
    (46, "reply", "답장을 더 정중하고 짧게 다듬기"),
    (47, "reply", "‘언제 되냐’ 반복 질문에 날짜 두 개로 답하기"),
    (51, "reply", "하자 클레임 첫 회신 (사과·확인·다음 단계)"),
    (55, "reply", "현장 방문 전 확인 8가지"),
    (57, "reply", "보상 요구에 ‘할 수 있는 것/없는 것’ 나눠 답하기"),
    (81, "ops", "이번 주 일정표 초안 (오전/오후·이동 시간)"),
    (83, "ops", "이번 주 일정 3문장 (확정·조정·위험)"),
    (87, "ops", "날짜 변경 요청에 대안 두 개로 답하기"),
    (12, "ops", "자재 목록을 발주표로 (합계 행 포함)"),
    (15, "ops", "발주 전 8가지 확인 체크리스트"),
    (92, "ops", "재고 표 — 안전재고·발주 필요 여부"),
    (95, "ops", "재고 실사 체크리스트 8개"),
    (71, "docs", "작업확인서 초안 (범위·기간·금액·서명란)"),
    (73, "docs", "계약서 3문장 요약 — 우리 일·상대 일·돈 조건"),
    (76, "docs", "문서에서 ‘적당히’를 숫자와 기한으로 바꾸기"),
    (101, "partner", "협력업체 요청 문자 (범위·기간·금액·준비물)"),
    (107, "partner", "‘우리 일이 아니다’에 계약 범위로 조정안"),
    (117, "copy", "낮은 별점 후기 답글 (사실과 조치만)"),
]

# (No, 카테고리)
EN_SELECT = [
    (1, "quote"),    # Quote from site notes
    (7, "quote"),    # Answer 'too expensive'
    (41, "quote"),   # First outreach message
    (47, "quote"),   # 'Not right now'
    (11, "money"),   # Invoice covering message
    (17, "money"),   # Client asks to pay later
    (21, "money"),   # Gentle first reminder
    (27, "money"),   # 'I'll pay next month'
    (31, "reply"),   # Reply to a new inquiry
    (37, "reply"),   # 'When can you come?'
    (81, "reply"),   # 20 pre-purchase questions
    (87, "reply"),   # Phone objection script
    (91, "ops"),     # Weekly operating checklist
    (95, "ops"),     # Call notes to action items
    (97, "docs"),    # 5-line client project update
    (51, "copy"),    # Outcome-first headlines
    (57, "copy"),    # FAQ from pre-purchase questions
    (61, "copy"),    # 20 hooks from customer words
    (67, "copy"),    # First 3 seconds for short video
    (71, "copy"),    # Reply to a 5-star review
]


def load_kr():
    with open(KR_CSV, encoding="utf-8-sig") as f:
        return {r["번호"]: r for r in csv.DictReader(f)}


def load_en():
    with open(EN_CSV, encoding="utf-8-sig") as f:
        return {r["No"]: r for r in csv.DictReader(f)}


def main():
    kr, en = load_kr(), load_en()
    prompts = []

    for i, (no, cat, title) in enumerate(KR_SELECT, start=1):
        row = kr[str(no)]
        prompts.append({
            "id": "kr-%02d" % i,
            "lang": "ko",
            "cat": cat,
            "title": title,
            "tag": row["업무"],
            "text": row["프롬프트"].strip(),
            "src": "HARU PRESS 프롬프트 120 · %03d" % int(no),
        })

    for i, (no, cat) in enumerate(EN_SELECT, start=1):
        row = en[str(no)]
        prompts.append({
            "id": "en-%02d" % i,
            "lang": "en",
            "cat": cat,
            "title": row["Title"],
            "tag": row["Category"],
            "text": row["Prompt"].strip(),
            "src": "AI Solopreneur Prompt Library · %03d" % int(no),
        })

    data = {
        "brand": {
            "name": "HARU PRESS",
            "tagline": "1인 사업자를 위한 AI 실전 도구",
            "updated": "2026-12-17",
        },
        "meta": {
            "count_ko": len(KR_SELECT),
            "count_en": len(EN_SELECT),
            "source_ko": "크몽 《1인 사업 운영 자동화》 프롬프트 120",
            "source_en": "AI Solopreneur Prompt Library (100 prompts)",
        },
        "categories": CATEGORIES,
        "prompts": prompts,
        # ── 여기부터가 '링크 스위치'. 공개 URL이 나오면 이 값만 바꾸면 바로 켜진다. ──
        "links": {
            "free_kit_kr": "https://3948226864941.gumroad.com/l/ai-starter-kit-free-kr",
            "free_kit_global": "https://3948226864941.gumroad.com/l/gentle-brain-free",
            "free_kit_itch": "https://harupress.itch.io/gentle-brain-free",
            "kit_standard_gumroad": "https://3948226864941.gumroad.com/l/ai-solopreneur-kit",
            "kit_complete_gumroad": "https://3948226864941.gumroad.com/l/ai-solopreneur-kit-complete",
            "kit_standard_kofi": "https://ko-fi.com/s/961f4f1b77",
            "kit_complete_kofi": "https://ko-fi.com/s/e32a90c6d7",
            "gentle_basic_gumroad": "https://3948226864941.gumroad.com/l/gentle-brain",
            "gentle_complete_gumroad": "https://3948226864941.gumroad.com/l/gentle-brain-complete",
            "gentle_basic_itch": "https://harupress.itch.io/gentle-brain",
            "gentle_complete_itch": "https://harupress.itch.io/gentle-brain-complete",
            "kofi_shop": "https://ko-fi.com/harupress",
            "email": "01091433368z@gmail.com",
            "kmong_profile": None,      # 공개 프로필 URL 확정 시 여기 한 줄
            "coupang_partners": None,   # 쿠팡 파트너스 링크 확정 시 여기 한 줄
        },
        "offers": [
            {
                "id": "free",
                "kicker": "먼저 공짜로",
                "badge": "$0",
                "title": "AI 실전 맛보기 키트",
                "desc": "7쪽 PDF — 프롬프트 12개 + 바로 쓰는 서식 3종. 이메일만 있으면 받습니다.",
                "featured": True,
                "links": [
                    {"label": "한국어판 받기", "href": "free_kit_kr", "primary": True},
                    {"label": "English sample", "href": "free_kit_global", "primary": False},
                ],
            },
            {
                "id": "intl",
                "kicker": "해외 · 고단가",
                "badge": "$29 / $49",
                "title": "AI Solopreneur Kit",
                "desc": "영문 100 프롬프트 + 워크북 + 스프레드시트. Standard $29 / Complete $49.",
                "featured": False,
                "links": [
                    {"label": "Gumroad $29", "href": "kit_standard_gumroad", "primary": True},
                    {"label": "Gumroad $49", "href": "kit_complete_gumroad", "primary": False},
                    {"label": "Ko-fi $29", "href": "kit_standard_kofi", "primary": False},
                    {"label": "Ko-fi $49", "href": "kit_complete_kofi", "primary": False},
                ],
            },
            {
                "id": "gentle",
                "kicker": "영문 · 인쇄용",
                "badge": "$7.99 / $19.99",
                "title": "The Gentle Brain",
                "desc": "30 Printable Activity & Planner Pages $7.99 · Complete Collection 115 pages $19.99.",
                "featured": False,
                "links": [
                    {"label": "Gumroad $7.99", "href": "gentle_basic_gumroad", "primary": True},
                    {"label": "Gumroad $19.99", "href": "gentle_complete_gumroad", "primary": False},
                    {"label": "itch.io $7.99", "href": "gentle_basic_itch", "primary": False},
                    {"label": "itch.io $19.99", "href": "gentle_complete_itch", "primary": False},
                ],
            },
        ],
        "kmong": [
            {"no": "#927662", "title": "AI 콘텐츠 공장 — 하루 30분 30일치 콘텐츠", "price": "29,000원", "url": None},
            {"no": "#928836", "title": "AI 사무실 — 하루 2시간 줄이는 1인 사업 자동화", "price": "29,000원", "url": None},
            {"no": "#930225", "title": "1인 사업 운영 자동화 — 견적·정산·응대 구글시트", "price": "49,000원~", "url": None},
            {"no": "#930507", "title": "팔리는 상세페이지 카피 — AI 시트 프롬프트 100", "price": "39,000원~", "url": None},
            {"no": "#931224", "title": "업무 자동화 세팅 — 반복 업무 2일 만에 자동화", "price": "문의", "url": None},
        ],
    }

    out = os.path.join(HERE, "data.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("wrote %s : %d prompts" % (out, len(prompts)))


if __name__ == "__main__":
    main()
