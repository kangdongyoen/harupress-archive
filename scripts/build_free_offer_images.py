# -*- coding: utf-8 -*-
"""아카이브 'AI 실전 맛보기 키트' 오퍼 이미지 3장 재생성 (9쪽 무료판 기준, 2026-12-25).

- assets/offers/free.jpg   (800×450)   대표 이미지 — 9쪽 표지 + 안쪽 2쪽 팬
- assets/offers/free-1.jpg (420×630)   3쪽 유튜브·릴스 훅 문형 5종
- assets/offers/free-2.jpg (420×630)   5쪽 상세페이지 카피 1분 프롬프트
원본: freebie-funnel/preview/kr_p01..p09.png (9쪽 PDF 렌더)
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
AP = os.path.dirname(SITE)
PREV = os.path.join(AP, "freebie-funnel", "preview")
OUT = os.path.join(SITE, "assets", "offers")
F = os.path.join(AP, "pilot-01", "fonts") + "/"

NAVY = (20, 36, 61)
NAVY_D = (12, 22, 38)
GOLD = (168, 128, 60)
GOLD_L = (198, 158, 88)
GOLD_LL = (226, 196, 138)
WHITE = (247, 245, 240)
MUTED = (150, 160, 175)
SOFT = (214, 220, 230)


def ft(name, size):
    return ImageFont.truetype(F + name, size)


def tracked(d, xy, text, font, fill, tracking=0):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + tracking
    return x


def page_card(im, path, x, y, w, border=GOLD_L):
    """PDF 페이지 이미지를 폭 w로 줄여 얇은 테두리·그림자와 함께 얹는다."""
    p = Image.open(path).convert("RGB")
    h = int(p.height * w / p.width)
    p = p.resize((w, h), Image.LANCZOS)
    # subtle shadow
    sh = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([10, 10, w + 10, h + 10], fill=(0, 0, 0, 70))
    from PIL import ImageFilter
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    im.paste(sh, (x - 12, y - 12), sh)
    im.paste(p, (x, y))
    ImageDraw.Draw(im).rectangle([x, y, x + w, y + h], outline=border, width=2)
    return x, y, w, h


def free_cover():
    S = 2
    W, H = 800 * S, 450 * S
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)

    # 왼쪽 골드 스트립
    d.rectangle([0, 0, 8 * S, H], fill=GOLD_L)

    tracked(d, (44 * S, 34 * S), "HARU PRESS", ft("NanumGothic-Bold.ttf", 15 * S), GOLD_L, 4 * S)
    d.line([44 * S, 68 * S, 392 * S, 68 * S], fill=GOLD, width=2 * S)

    d.text((42 * S, 86 * S), "AI 실전", font=ft("NanumMyeongjo-Bold.ttf", 46 * S), fill=WHITE)
    d.text((42 * S, 140 * S), "맛보기 키트", font=ft("NanumMyeongjo-Bold.ttf", 46 * S), fill=WHITE)

    d.text((44 * S, 250 * S), "1인 사업자가 오늘 바로 쓰는", font=ft("NanumMyeongjo-Regular.ttf", 20 * S), fill=SOFT)
    d.text((44 * S, 280 * S), "훅 · 세팅 · 카피", font=ft("NanumMyeongjo-Regular.ttf", 24 * S), fill=GOLD_LL)

    badge = "무료 $0 · PDF 9쪽"
    bf = ft("NanumGothic-Bold.ttf", 15 * S)
    tw = d.textlength(badge, font=bf)
    d.rounded_rectangle([44 * S, 338 * S, 44 * S + tw + 30 * S, 372 * S], radius=6 * S, fill=GOLD_L)
    d.text((59 * S, 347 * S), badge, font=bf, fill=NAVY)

    d.text((44 * S, 400 * S), "판매 중 상품 13곳 안내 + FAQ·응대 5종 수록 · HARU PRESS",
           font=ft("NanumGothic-Regular.ttf", 12 * S), fill=MUTED)

    # 오른쪽 페이지 팬 (뒤: 5쪽 카피 프롬프트, 가운데: 3쪽 훅 문형, 앞: 9쪽 표지)
    page_card(im, os.path.join(PREV, "kr_p05.png"), 470 * S, 104 * S, 168 * S)
    page_card(im, os.path.join(PREV, "kr_p03.png"), 530 * S, 86 * S, 184 * S)
    page_card(im, os.path.join(PREV, "kr_p01.png"), 592 * S, 52 * S, 164 * S, border=GOLD_LL)

    out = os.path.join(OUT, "free.jpg")
    im.resize((800, 450), Image.LANCZOS).save(out, "JPEG", quality=92, optimize=True)
    print("saved", out, (800, 450))


def free_pages():
    for src, name in [("kr_p03.png", "free-1.jpg"), ("kr_p05.png", "free-2.jpg")]:
        im = Image.open(os.path.join(PREV, src)).convert("RGB").resize((420, 630), Image.LANCZOS)
        out = os.path.join(OUT, name)
        im.save(out, "JPEG", quality=92, optimize=True)
        print("saved", out, im.size)


if __name__ == "__main__":
    free_cover()
    free_pages()
