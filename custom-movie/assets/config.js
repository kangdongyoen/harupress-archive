/* HARU PRESS · Custom Movie Funnel configuration
 * 결제·문의 경로를 바꾸려면 이 파일만 고치면 됩니다.
 * Gumroad 상품 URL을 넣으면 해당 길이 플랜 카드/주문 패널에 '카드 결제 (Gumroad)' 버튼이 자동으로 나타납니다.
 * 빈 문자열이면 나타나지 않고, 사연서 복사 + 메일 접수 동선만 사용합니다.
 */
window.HARU_FUNNEL_CONFIG = {
  brand: 'HARU PRESS',
  email: '01091433368z@gmail.com',
  kmongProfile: 'https://kmong.com/@%ED%95%98%EB%A3%A8%ED%94%84%EB%A0%88%EC%8A%A4',
  kakaoChat: '',
  gumroad: {
    en: {
      plans: {
        '90': 'https://3948226864941.gumroad.com/l/custom-movie-90',
        '120': 'https://3948226864941.gumroad.com/l/custom-movie-120',
        '180': 'https://3948226864941.gumroad.com/l/custom-movie-180'
      }
    },
    ko: {
      plans: {
        '90': '',
        '120': '',
        '180': ''
      }
    }
  },
  /* 크몽 결제 URL (국내 퍼널 전용). 2026-12-30 승인된 #1016351
   * 59,000원 90초 / 79,000원 2분 / 89,000원 3분. 비우면 버튼이 숨겨집니다. */
  kmong: {
    ko: 'https://kmong.com/gig/1016351',
    en: ''
  }
};
