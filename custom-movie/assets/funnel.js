/* HARU PRESS · Custom 3D Animated Movie Funnel — shared app logic (ko + en)
 * No external dependencies. Canvas poster renderer, 7-question story brief,
 * pre-checkout preview, price anchoring + upsells, order brief (copy / mailto / txt).
 */
(function () {
  'use strict';

  var LANG = document.body.dataset.lang === 'en' ? 'en' : 'ko';
  var ROOT = document.body.dataset.root || '.';
  var CFG = window.HARU_FUNNEL_CONFIG || {};

  /* =====================================================================
   * 1. CONTENT DATA
   * ===================================================================== */

  var THEMES = {
    couple: {
      art: 'assets/poster-couple.jpg',
      accent: '#FFB9AC', accent2: '#FFD98F', scrim: '#2A0F1C',
      ko: {
        name: '커플 기념일', sub: '1주년·100일·결혼기념일',
        n1: '주인공 1', n2: '주인공 2', p1: '민준', p2: '서연',
        defaultTitle: '우리들의 365일',
        titles: ['우리들의 365일', '첫눈이 오던 날', '너와 걷는 계절', '두 번째 봄', '오늘도 맑음'],
        genre: 'ROMANTIC COMEDY', edition: 'ANNIVERSARY EDITION',
        tagline: '우리, 이렇게 웃으며 오래오래.'
      },
      en: {
        name: 'Couple Anniversary', sub: '1st year · 100 days · Wedding day',
        n1: 'Star 1', n2: 'Star 2', p1: 'Minjun', p2: 'Seoyeon',
        defaultTitle: 'Our 365 Days',
        titles: ['Our 365 Days', 'The First Snow', 'A Season With You', 'Our Second Spring', 'Sunny Again Today'],
        genre: 'ROMANTIC COMEDY', edition: 'ANNIVERSARY EDITION',
        tagline: 'Us — laughing like this, for a long, long time.'
      }
    },
    parents: {
      art: 'assets/poster-parents.jpg',
      accent: '#F6C877', accent2: '#FBE0A8', scrim: '#261605',
      ko: {
        name: '부모님 감사', sub: '환갑·칠순·어버이날·생신',
        n1: '아버지 성함', n2: '어머니 성함', p1: '영수', p2: '순자',
        defaultTitle: '당신의 청춘에게',
        titles: ['당신의 청춘에게', '50년의 편지', '아버지의 계절', '함께 걸어온 길', '감나무 아래'],
        genre: 'FAMILY DRAMA', edition: 'GOLDEN YEARS EDITION',
        tagline: '평생 당신은 내 청춘이었습니다.'
      },
      en: {
        name: 'Parents & Gratitude', sub: 'Birthdays · 70th · Parents\' Day',
        n1: 'Dad\'s name', n2: 'Mom\'s name', p1: 'Youngsu', p2: 'Sunja',
        defaultTitle: 'To Your Youth',
        titles: ['To Your Youth', 'Fifty Years of Letters', 'Seasons of You', 'The Road We Walked', 'Under the Persimmon Tree'],
        genre: 'FAMILY DRAMA', edition: 'GOLDEN YEARS EDITION',
        tagline: 'All my life, you were my springtime.'
      }
    },
    family: {
      art: 'assets/poster-family.jpg',
      accent: '#A6DDF2', accent2: '#FFE5AC', scrim: '#0A2031',
      ko: {
        name: '아이·가족 성장', sub: '돌·입학·생일·가족 앨범',
        n1: '엄마 이름', n2: '아이 이름', p1: '지연', p2: '하준',
        defaultTitle: '우리 집 작은 별',
        titles: ['우리 집 작은 별', '하준이의 첫 여름', '자라는 동안', '연 날리던 오후', '우리의 첫 계절'],
        genre: 'FAMILY ANIMATION', edition: 'GROWING UP EDITION',
        tagline: '천천히 커도 괜찮아, 다 기다릴게.'
      },
      en: {
        name: 'Child & Family Growth', sub: 'First birthday · School · Family album',
        n1: 'Mom\'s name', n2: 'Child\'s name', p1: 'Jiyun', p2: 'Hajun',
        defaultTitle: 'Our Little Star',
        titles: ['Our Little Star', 'Hajun\'s First Summer', 'While You Grow', 'The Kite Afternoon', 'Our First Season'],
        genre: 'FAMILY ANIMATION', edition: 'GROWING UP EDITION',
        tagline: 'Take your time growing — I\'ll wait for every step.'
      }
    }
  };

  var MOODS = {
    romcom: {
      ko: { name: '유쾌한 로맨틱 코미디', desc: '밝고 경쾌한 음악, 통통 튀는 3D 캐릭터, 웃음 포인트', music: '경쾌한 어쿠스틱 팝', look: '채도 높은 파스텔 3D' },
      en: { name: 'Playful Romantic Comedy', desc: 'Bright upbeat score, bouncy 3D characters, punchlines', music: 'Playful acoustic pop', look: 'Vivid pastel 3D' }
    },
    family: {
      ko: { name: '따뜻한 가족 드라마', desc: '잔잔한 피아노, 따뜻한 조명, 뭉클한 결말', music: '잔잔한 피아노', look: '따뜻한 골든 조명 3D' },
      en: { name: 'Warm Family Drama', desc: 'Gentle piano, warm lighting, a tear-jerking ending', music: 'Gentle solo piano', look: 'Warm golden-lit 3D' }
    },
    docu: {
      ko: { name: '감동 다큐', desc: '나레이션 중심의 담백한 기록, 진솔한 사연', music: '잔잔한 기타와 낭독', look: '담백한 필름 톤 3D' },
      en: { name: 'Touching Documentary', desc: 'Narration-led, honest and calm', music: 'Quiet guitar & narration', look: 'Natural film-tone 3D' }
    }
  };

  var SAMPLES = {
    ko: {
      couple: {
        mood: 'romcom',
        q1: '비 오는 10월의 금요일, 회사 앞 카페에서 우산을 빌려주며 처음 인사했어요.',
        q2: '집 근처 작은 카페 모아, 매주 금요일 저녁 일곱 시에 앉던 창가 자리.',
        q3: '우산을 돌려주러 간 자리에서 세 시간을 수다 떨었고, 그날부터 매일 밤 통화했어요.',
        q4: '첫 데이트에서 길을 잃고 공원 벤치에서 편의점 김밥을 나눠 먹은 일.',
        q5: '내가 지친 날 아무 말 없이 따뜻한 국물을 끓여 주던 저녁.',
        q6: '너랑 있으면 평범한 하루가 영화 같아.'
      },
      parents: {
        mood: 'family',
        q1: '1968년 봄, 장날 시장 골목에서 뒤돌아 웃어 주던 그 얼굴에 첫눈이 왔지요.',
        q2: '40년을 함께 돌본 마당의 감나무 아래, 늘 저녁상을 차리던 집.',
        q3: '매일 아침 서로의 밥상을 먼저 챙기며 한평생을 나란히 걸었어요.',
        q4: '리모컨 하나로 늘 다투시다가도 끝내 국 한 그릇을 나눠 드시던 저녁.',
        q5: '수술실에 들어가기 전날 밤, 어머니 손을 꼭 잡고 내일도 같이 밥 먹자 하시던 말씀.',
        q6: '평생 당신은 내 청춘이었습니다.'
      },
      family: {
        mood: 'docu',
        q1: '2021년 4월, 병원 복도에서 작고 붉은 얼굴로 처음 인사했어요.',
        q2: '해 질 무렵 놀이터 옆 잔디밭, 연을 띄우며 뛰던 동네 공원.',
        q3: '첫 겨울을 둘이서 나며 매일 밤 동화책을 한 권씩 읽었어요.',
        q4: '목욕 후 도망치는 아이를 쫓다가 욕실에서 둘이 나란히 넘어진 날.',
        q5: '첫 유치원에 가던 날, 엄마 손을 놓고 뛰어가며 뒤돌아 웃어 주던 순간.',
        q6: '천천히 커도 괜찮아, 엄마가 다 기다릴게.'
      }
    },
    en: {
      couple: {
        mood: 'romcom',
        q1: 'A rainy Friday in October — you lent me your umbrella outside the café on 5th Street.',
        q2: 'The window seat at Moa, a tiny café near home, every Friday at seven.',
        q3: 'I came back to return the umbrella and we talked for three hours straight — then every night.',
        q4: 'We got lost on our first date and ended up sharing convenience-store kimbap on a park bench.',
        q5: 'The night I was completely drained, you cooked me soup without saying a single word.',
        q6: 'With you, an ordinary day feels like a movie.'
      },
      parents: {
        mood: 'family',
        q1: 'A spring market day in 1968, when you looked back over your shoulder and smiled.',
        q2: 'Under the persimmon tree in the yard where you laid out dinner for forty years.',
        q3: 'Every morning you set the other\'s table first, and walked side by side through a lifetime.',
        q4: 'Arguing over the TV remote every evening, then sharing the last bowl of soup anyway.',
        q5: 'The night before surgery, holding her hand tight: "Tomorrow we eat dinner together again."',
        q6: 'All my life, you were my springtime.'
      },
      family: {
        mood: 'docu',
        q1: 'April 2021, a tiny red face in the hospital hallway said hello for the first time.',
        q2: 'The lawn by the playground at sunset, where we ran with a kite in the sky.',
        q3: 'Through our first winter just the two of us, we read one picture book every night.',
        q4: 'The day we both slipped in the bathroom while chasing you out of the tub.',
        q5: 'The morning you let go of my hand at kindergarten, ran ahead and turned back grinning.',
        q6: 'Take your time growing up — I\'ll wait for every step.'
      }
    }
  };

  var SCENES = {
    ko: {
      couple: [
        { t: '첫 장면 · {placeShort}', shot: '와이드 → 미디엄 · 골든아워', vis: '{placeShort}의 공기를 3D로 빚어낸 오프닝. 부드러운 역광 속에서 {n1wa} {n2i} 처음으로 눈을 맞춘다.', vo: '{q1}' },
        { t: '어쩌다 우리', shot: '미디엄 투샷 · 따뜻한 창가', vis: '창가에 나란히 앉은 {n1wa} {n2} 사이로 김이 피어오른다. 대화가 길어질수록 표정이 조금씩 가까워진다.', vo: '{q3}' },
        { t: '웃음 한 스푼', shot: '코미디 몽타주 · 경쾌한 리듬', vis: '{q4Short} — 이 장면을 통통 튀는 3D 슬랩스틱으로 되살린다. 과장된 표정과 빠른 컷 전환.', vo: '{q4}' },
        { t: '가장 빛나던 순간', shot: '클로즈업 · 따뜻한 실내 조명', vis: '조명이 부드럽게 번지는 저녁. 한 사람이 다른 사람의 어깨에 기대어 조용히 웃는다. 시간이 잠깐 멈춘 듯한 롱테이크.', vo: '{q5}' },
        { t: '그 한마디', shot: '익스트림 클로즈업 → 정면 투샷', vis: '배경 음악이 잦아들고, {n1wa} {n2i} 카메라를 바라보며 그 한마디를 건넨다. 화면 아래 자막처럼 대사가 떠오른다.', dlg: '{q6}' },
        { t: '그리고, 다음 장면', shot: '엔딩 샷 · 별이 쏟아지는 밤하늘', vis: '두 사람의 실루엣이 걸어가는 길 위로 별이 쏟아진다. 화면 가운데 “{title}” 타이틀이 떠오르며 본편으로 이어진다.', vo: '“{title}” — 오늘의 평범한 하루가 영원히 남을 한 편의 영화가 된다.' }
      ],
      parents: [
        { t: '첫 장면 · {placeShort}', shot: '풍경 와이드 → 투샷 · 노을', vis: '{placeShort}에 저녁 빛이 내려앉는다. {n1} 님과 {n2} 님이 나란히 걸으며 서로를 바라보고, 바람에 낙엽이 흩날린다.', vo: '{q1}' },
        { t: '함께 걸어온 길', shot: '트래킹 샷 · 계절이 바뀌는 길', vis: '봄·여름·가을·겨울이 순식간에 지나가고, 같은 길을 걸어온 두 사람의 발자국이 차곡차곡 쌓인다.', vo: '{q3}' },
        { t: '우리 집 저녁 시간', shot: '미디엄 · 따뜻한 식탁', vis: '{q4Short} — 소소한 다툼 뒤에도 끝내 국 한 그릇을 나눠 드시는 두 사람. 웃음이 번지는 식탁을 따뜻한 조명으로 담는다.', vo: '{q4}' },
        { t: '당신의 손', shot: '클로즈업 · 손과 눈가', vis: '주름진 두 손이 서로를 꼭 잡는다. 카메라가 천천히 올라가 {n1} 님과 {n2} 님의 미소를 비춘다. 오케스트라가 잔잔하게 깔린다.', vo: '{q5}' },
        { t: '그 한마디', shot: '정면 투샷 · 정적', vis: '음악이 멎고, {n1} 님과 {n2} 님이 카메라를 바라보며 평생 담아 두었던 한마디를 건넨다.', dlg: '{q6}' },
        { t: '감사의 제목', shot: '하늘로 상승하는 엔딩 샷', vis: '나무 아래 두 사람의 실루엣 위로 낙엽이 흩날리고, 구름 사이로 “{title}” 타이틀이 떠오른다.', vo: '“{title}” — 긴 세월을 함께한 당신에게 바치는 영화.' }
      ],
      family: [
        { t: '첫 장면 · {placeShort}', shot: '로우 앵글 → 미디엄 · 아침 햇살', vis: '{placeShort}의 반짝이는 공기. {n1wa} {n2i} 처음으로 서로를 알아보는 순간을 말랑한 3D 표정으로 담는다.', vo: '{q1}' },
        { t: '우리 둘의 계절', shot: '미디엄 · 창가', vis: '햇살이 드는 방에서 둘이 나란히 앉아 있다. 아이의 웃음에 엄마의 표정이 천천히 녹아내린다.', vo: '{q3}' },
        { t: '웃음 한 조각', shot: '코미디 몽타주 · 발랄한 리듬', vis: '{q4Short} — 엄마와 아이가 나란히 넘어지는 장면을 발랄한 3D 슬랩스틱으로 되살린다.', vo: '{q4}' },
        { t: '자라는 동안', shot: '클로즈업 · 오후의 잔디', vis: '아이의 키가 한 뼘씩 자라는 시간을 이어 붙인다. {n1}의 시선이 늘 {n2}의 뒤를 따라간다.', vo: '{q5}' },
        { t: '그 한마디', shot: '정면 투샷 · 부드러운 역광', vis: '{n2wa} {n1i} 마주 보고 웃으며 그 한마디를 주고받는다. 아이의 목소리로 먼저, 엄마의 목소리로 다시.', dlg: '{q6}' },
        { t: '우리 집 작은 별', shot: '하늘로 올라가는 엔딩 샷', vis: '연이 하늘 높이 오르고, 구름 위로 “{title}” 타이틀이 반짝인다.', vo: '“{title}” — 함께 자라는 모든 날을 위한 영화.' }
      ]
    },
    en: {
      couple: [
        { t: 'Scene One · {placeShort}', shot: 'Wide → Medium · Golden Hour', vis: 'The opening shot sculpts {placeShort} in 3D. In soft backlight, {n1} and {n2} finally meet each other\'s eyes.', vo: '{q1}' },
        { t: 'How We Happened', shot: 'Medium two-shot · warm window seat', vis: 'Steam rises between {n1} and {n2}, sitting side by side. The longer they talk, the closer their smiles drift.', vo: '{q3}' },
        { t: 'A Spoonful of Laughter', shot: 'Comedy montage · playful rhythm', vis: '{q4Short} — replayed as bouncy 3D slapstick with oversized expressions and quick cuts.', vo: '{q4}' },
        { t: 'The Brightest Night', shot: 'Close-up · warm interior light', vis: 'An evening of softly blooming lamps. One leans on the other\'s shoulder and laughs quietly in a long take where time stops.', vo: '{q5}' },
        { t: 'That One Line', shot: 'Extreme close-up → front two-shot', vis: 'The music fades. {n1} and {n2} look into the camera and say it — the line appears like a subtitle.', dlg: '{q6}' },
        { t: 'And, The Next Scene', shot: 'Ending shot · star-falling night sky', vis: 'Stars pour over the road the two silhouettes walk. The title “{title}” rises at center and leads into the film.', vo: '“{title}” — an ordinary day that becomes a movie kept forever.' }
      ],
      parents: [
        { t: 'Scene One · {placeShort}', shot: 'Landscape wide → two-shot · sunset', vis: 'Evening light settles over {placeShort}. {n1} and {n2} walk side by side, silver-haired, looking at each other as leaves drift by.', vo: '{q1}' },
        { t: 'The Road We Walked', shot: 'Tracking shot · a road changing seasons', vis: 'Spring, summer, autumn and winter pass in a breath; footprints of two people pile up along the same road.', vo: '{q3}' },
        { t: 'Dinner Time at Home', shot: 'Medium · warm dining table', vis: '{q4Short} — after the small quarrel they still share the last bowl of soup. The table glows in warm light.', vo: '{q4}' },
        { t: 'Your Hand', shot: 'Close-up · hands and eyes', vis: 'Two wrinkled hands hold tight. The camera rises slowly to the smiles of {n1} and {n2} as strings swell softly.', vo: '{q5}' },
        { t: 'That One Line', shot: 'Front two-shot · silence', vis: 'The music stops. {n1} and {n2} look into the camera and say the line kept for a lifetime.', dlg: '{q6}' },
        { t: 'A Title of Thanks', shot: 'Ending shot rising to the sky', vis: 'Leaves scatter over the two silhouettes under the tree, and “{title}” appears through the clouds.', vo: '“{title}” — a film offered to you, who walked beside me through a lifetime.' }
      ],
      family: [
        { t: 'Scene One · {placeShort}', shot: 'Low angle → medium · morning sun', vis: 'The shimmering air of {placeShort}. {n1} and {n2} recognize each other for the first time, rendered with soft 3D animation expressions.', vo: '{q1}' },
        { t: 'Our Two Seasons', shot: 'Medium · window light', vis: 'The two sit side by side in a sunlit room. The mother\'s face melts slowly at the child\'s laugh.', vo: '{q3}' },
        { t: 'A Slice of Laughter', shot: 'Comedy montage · bouncy rhythm', vis: '{q4Short} — mother and child tumbling together, revived as playful 3D slapstick.', vo: '{q4}' },
        { t: 'While You Grow', shot: 'Close-up · afternoon lawn', vis: 'The child grows a hand-span at a time, cut in sequence. {n1}\'s gaze always follows {n2} — one step behind.', vo: '{q5}' },
        { t: 'That One Line', shot: 'Front two-shot · soft backlight', vis: '{n2} and {n1} face each other smiling, exchanging the line — first in the child\'s voice, then again in the mother\'s.', dlg: '{q6}' },
        { t: 'Our Little Star', shot: 'Ending shot rising to the sky', vis: 'The kite climbs high and “{title}” sparkles above the clouds.', vo: '“{title}” — a film for every day we grow together.' }
      ]
    }
  };

  var PRICING = {
    ko: { plans: { '90': 59000, '120': 79000, '180': 89000 }, upsells: { song: 29000, book: 19000, letter: 15000 }, secs: { '90': 90, '120': 120, '180': 180 } },
    en: { plans: { '90': 49, '120': 64, '180': 69 }, upsells: { song: 25, book: 19, letter: 12 }, secs: { '90': 90, '120': 120, '180': 180 } }
  };
  var P = PRICING[LANG];

  var I18N = {
    ko: {
      docTitle: '하루프레스 맞춤 3D 애니메이션 영화',
      nameRequired: '두 주인공의 이름을 모두 입력해 주세요.',
      qRequired: '비어 있는 사연 질문을 모두 채워 주세요. 한 줄이면 충분합니다.',
      previewMetaTail: '3분 영화 · 도입부 6장면 미리보기',
      sceneLabel: 'SCENE',
      voLabel: '내레이션',
      dlgLabel: '대사',
      planNames: { '90': '90초 영화', '120': '2분 영화', '180': '3분 영화' },
      planShort: { '90': '90초', '120': '2분', '180': '3분' },
      upsellNames: { song: '엔딩 맞춤 노래', book: '그림책 PDF', letter: '낭독 편지' },
      totalLabel: '합계',
      perSec: function (n) { return '초당 ' + n.toLocaleString('ko-KR') + '원'; },
      orderCreated: '주문서가 만들어졌습니다. 아래 3단계로 보내 주세요.',
      copied: '사연서가 복사됐어요. 메일로 붙여넣어 보내 주세요.',
      copiedJson: 'JSON 사연서가 복사됐어요.',
      copyFail: '자동 복사가 막혔어요. 아래 사연서를 길게 눌러 전체 선택 후 복사해 주세요.',
      downloaded: '사연서 파일을 저장했어요.',
      posterSaved: '포스터 PNG를 저장했어요.',
      posterFail: '포스터 저장에 실패했어요. 이미지를 길게 눌러 저장해 보세요.',
      gumroadNote: 'Gumroad에서는 선택한 영화 길이만 결제됩니다. 업셀은 사연서에 함께 적어 메일로 보내 주세요.',
      mailSubject: function (ref, title) { return '[하루프레스 맞춤 영화 주문] ' + ref + ' · ' + title; },
      briefTitle: '하루프레스 맞춤 3D 애니메이션 영화 · 주문서',
      briefRef: '주문번호',
      briefTime: '주문일시',
      briefFilm: '[영화 정보]',
      briefTheme: '주제',
      briefStars: '주인공',
      briefTitleLabel: '제목',
      briefMood: '분위기',
      briefGift: '받는 분',
      briefGiftNone: '(미입력)',
      briefQA: '[사연 7문항]',
      qLabels: ['첫 만남', '기억에 남는 장소', '친해진 계기', '제일 웃겼던 에피소드', '가장 감동·고마웠던 순간', '꼭 넣고 싶은 대사'],
      briefOrder: '[주문 구성]',
      briefLength: '영화 길이',
      briefTotal: '합계',
      briefNext: '[결제·회신 안내]',
      briefNextLines: function (email) {
        return [
          '- 이 사연서를 ' + email + ' 으로 보내 주세요.',
          '- 확인 후 결제 링크를 회신드립니다. 입금 확인 뒤 3~5일 이내 제작합니다.',
          '- 회신받을 메일 주소를 사연서 맨 아래에 적어 주세요.'
        ];
      },
      briefFooter: 'HARU PRESS STUDIO · 맞춤 3D 애니메이션 영화',
      posterFilePrefix: '하루프레스_영화포스터_',
      briefFilePrefix: '하루프레스_주문서_',
      gumroadBtn: '카드 결제 (Gumroad) ↗',
      mailBtn: '메일 앱으로 보내기',
      copyBtn: '사연서 복사',
      copyDone: '✓ 복사됨'
    },
    en: {
      docTitle: 'HARU PRESS Custom 3D Animated Film',
      nameRequired: 'Please enter both names.',
      qRequired: 'Please fill in every empty story question. One line is enough.',
      previewMetaTail: '3-minute film · opening 6-scene preview',
      sceneLabel: 'SCENE',
      voLabel: 'NARRATION',
      dlgLabel: 'LINE',
      planNames: { '90': '90-second film', '120': '2-minute film', '180': '3-minute film' },
      planShort: { '90': '90 sec', '120': '2 min', '180': '3 min' },
      upsellNames: { song: 'Ending theme song', book: 'Storybook PDF', letter: 'Narrated letter' },
      totalLabel: 'Total',
      perSec: function (n, cents) { return '$' + cents + ' / sec'; },
      orderCreated: 'Your order brief is ready. Send it in 3 steps below.',
      copied: 'Order brief copied. Paste it into an email and send.',
      copiedJson: 'JSON brief copied.',
      copyFail: 'Automatic copy was blocked. Select the brief below and copy it manually.',
      downloaded: 'Order brief saved.',
      posterSaved: 'Poster PNG saved.',
      posterFail: 'Could not save the poster. Try long-pressing the image to save.',
      gumroadNote: 'Gumroad charges only for the selected film length. Note your add-ons in the brief and email it to us.',
      mailSubject: function (ref, title) { return '[HARU PRESS Custom Film Order] ' + ref + ' · ' + title; },
      briefTitle: 'HARU PRESS · Custom 3D Animated Film — Order Brief',
      briefRef: 'Order ref',
      briefTime: 'Created',
      briefFilm: '[Film]',
      briefTheme: 'Theme',
      briefStars: 'Stars',
      briefTitleLabel: 'Title',
      briefMood: 'Mood',
      briefGift: 'Gift for',
      briefGiftNone: '(not provided)',
      briefQA: '[Story — 7 answers]',
      qLabels: ['First meeting', 'A place to remember', 'What brought us close', 'Funniest memory', 'Most touching / grateful moment', 'A line that must be included'],
      briefOrder: '[Order]',
      briefLength: 'Film length',
      briefTotal: 'Total',
      briefNext: '[Next step]',
      briefNextLines: function (email) {
        return [
          '- Email this brief to ' + email + '.',
          '- We reply with a payment link. Production starts after payment and takes 3-5 days.',
          '- Please add your reply-to email address at the end of the brief.'
        ];
      },
      briefFooter: 'HARU PRESS STUDIO · Custom 3D Animated Film',
      posterFilePrefix: 'haru-press-movie-poster-',
      briefFilePrefix: 'haru-press-order-',
      gumroadBtn: 'Pay by card (Gumroad) ↗',
      mailBtn: 'Open in email app',
      copyBtn: 'Copy brief',
      copyDone: '✓ Copied'
    }
  };
  var T = I18N[LANG];

  /* =====================================================================
   * 2. UTILITIES
   * ===================================================================== */

  function $(s, el) { return (el || document).querySelector(s); }
  function $$(s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); }

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function fmtPrice(n) {
    if (LANG === 'en') return '$' + Number(n).toLocaleString('en-US');
    return Number(n).toLocaleString('ko-KR') + '원';
  }

  function trimText(s, n) {
    s = String(s || '').replace(/\s+/g, ' ').trim();
    if (s.length <= n) return s;
    var cut = s.slice(0, n - 1);
    var sp = cut.lastIndexOf(' ');
    if (sp >= Math.floor(n * 0.55)) cut = cut.slice(0, sp);
    cut = cut.replace(/[\s,.;:·\-]+$/, '');
    return cut + '…';
  }

  function josa(name, kind) {
    var s = String(name || '').trim();
    var ch = s ? s.charCodeAt(s.length - 1) : 0;
    var hasBatchim = (ch >= 0xAC00 && ch <= 0xD7A3) ? ((ch - 0xAC00) % 28 !== 0) : false;
    if (kind === 'wa') return s + (hasBatchim ? '과' : '와');
    if (kind === 'i') return s + (hasBatchim ? '이' : '가');
    return s;
  }

  function hashStr(str) {
    var h = 2166136261;
    for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }
  function mulberry32(a) {
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function fillTpl(str, map) {
    return str.replace(/\{(\w+)\}/g, function (m, k) { return map[k] != null ? map[k] : ''; });
  }

  function nowKst() {
    try {
      var s = new Date().toLocaleString('sv-SE', { timeZone: 'Asia/Seoul' });
      return s.slice(0, 16) + ' KST';
    } catch (e) {
      return new Date().toISOString().slice(0, 16).replace('T', ' ') + ' UTC';
    }
  }

  function genRef() {
    var d = new Date();
    var yy = String(d.getFullYear()).slice(2);
    var mm = String(d.getMonth() + 1).padStart(2, '0');
    var dd = String(d.getDate()).padStart(2, '0');
    var rnd = '';
    try {
      var arr = new Uint8Array(2); crypto.getRandomValues(arr);
      rnd = Array.prototype.map.call(arr, function (b) { return ('0' + b.toString(16)).slice(-2); }).join('').toUpperCase();
    } catch (e) {
      rnd = Math.random().toString(16).slice(2, 6).toUpperCase();
    }
    return 'HP-' + yy + mm + dd + '-' + rnd;
  }

  var STORE_KEY = 'haru_custom_movie_v1_' + LANG;

  /* =====================================================================
   * 3. STATE
   * ===================================================================== */

  var state = {
    step: 1, maxStep: 1, theme: 'couple',
    name1: '', name2: '', title: '', titleTouched: false, moodTouched: false,
    mood: 'romcom', q1: '', q2: '', q3: '', q4: '', q5: '', q6: '',
    receiver: '', plan: '180', upsells: { song: false, book: false, letter: false },
    orderRef: '', orderAt: '', orderCreated: false
  };

  function saveState() {
    try {
      var copy = JSON.parse(JSON.stringify(state));
      localStorage.setItem(STORE_KEY, JSON.stringify(copy));
    } catch (e) { /* storage may be unavailable */ }
  }
  function loadState() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      if (!raw) return;
      var s = JSON.parse(raw);
      if (!s || typeof s !== 'object') return;
      Object.keys(state).forEach(function (k) { if (s[k] !== undefined) state[k] = s[k]; });
      if (!THEMES[state.theme]) state.theme = 'couple';
      if (!MOODS[state.mood]) state.mood = 'romcom';
      if (!P.plans[state.plan]) state.plan = '180';
      state.upsells = Object.assign({ song: false, book: false, letter: false }, state.upsells || {});
      state.step = Math.min(Math.max(1, state.step | 0), 4);
      state.maxStep = Math.min(Math.max(state.step, state.maxStep | 0), 4);
    } catch (e) { /* ignore */ }
  }

  /* =====================================================================
   * 4. POSTER RENDERER (Canvas 1000x1500)
   * ===================================================================== */

  var CW = 1000, CH = 1500;
  var ART = {};
  var ART_READY = {};
  var FONT_SANS = '"HaruSans","Noto Sans CJK KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif';
  var FONT_SERIF = '"Noto Serif CJK KR","Noto Serif KR","Nanum Myeongjo",Georgia,"Times New Roman",serif';

  function preloadArt() {
    var keys = Object.keys(THEMES);
    return Promise.all(keys.map(function (k) {
      return new Promise(function (resolve) {
        var img = new Image();
        img.onload = function () { ART_READY[k] = img; resolve(); };
        img.onerror = function () { resolve(); };
        img.src = ROOT + '/' + THEMES[k].art;
      });
    }));
  }

  function setLS(ctx, px) {
    try { ctx.letterSpacing = px; } catch (e) { /* older browsers */ }
  }

  function measure(ctx, text, ls) {
    var w = ctx.measureText(text).width;
    if (ls) w += ls * Math.max(0, text.length - 1);
    return w;
  }

  function fitSize(ctx, text, maxW, startPx, minPx, weight, family, lsChar) {
    var px = startPx;
    while (px > minPx) {
      ctx.font = weight + ' ' + px + 'px ' + family;
      var ls = lsChar ? Math.round(px * lsChar) : 0;
      setLS(ctx, ls + 'px');
      if (measure(ctx, text, ls) <= maxW) break;
      px -= 2;
    }
    ctx.font = weight + ' ' + px + 'px ' + family;
    return px;
  }

  function drawCover(ctx, img) {
    if (!img) return false;
    var iw = img.naturalWidth || img.width, ih = img.naturalHeight || img.height;
    if (!iw || !ih) return false;
    var sc = Math.max(CW / iw, CH / ih);
    var dw = iw * sc, dh = ih * sc;
    ctx.drawImage(img, (CW - dw) / 2, (CH - dh) / 2 - 8, dw, dh);
    return true;
  }

  function drawStar(ctx, x, y, r, color, alpha) {
    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.fillStyle = color;
    ctx.beginPath();
    for (var i = 0; i < 8; i++) {
      var rr = (i % 2) ? r * 0.3 : r;
      var a = i * Math.PI / 4 - Math.PI / 2;
      var px = x + Math.cos(a) * rr, py = y + Math.sin(a) * rr;
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function splitTitle(ctx, title, family) {
    // returns array of lines. Prefer 1 line; else split at a space near the middle; else split by character count.
    var maxW = 880;
    ctx.font = '700 104px ' + family;
    setLS(ctx, '2px');
    if (measure(ctx, title, 2) <= maxW) return [title];
    var chars = Array.from(title);
    if (chars.length > 9) {
      var mid = Math.ceil(chars.length / 2);
      // try to find a space near the middle for Latin
      var sp = title.indexOf(' ');
      if (sp > 0) {
        var best = sp, bestDist = Math.abs(sp - title.length / 2);
        var idx = -1;
        while ((idx = title.indexOf(' ', idx + 1)) > -1) {
          var dist = Math.abs(idx - title.length / 2);
          if (dist < bestDist) { best = idx; bestDist = dist; }
        }
        return [title.slice(0, best).trim(), title.slice(best + 1).trim()];
      }
      return [chars.slice(0, mid).join('').trim(), chars.slice(mid).join('').trim()];
    }
    return [title];
  }

  function drawPoster(canvas, st, watermark) {
    if (!canvas) return;
    var ctx = canvas.getContext('2d');
    var th = THEMES[st.theme], loc = th[LANG];
    var n1 = (st.name1 || '').trim() || loc.p1;
    var n2 = (st.name2 || '').trim() || loc.p2;
    var title = (st.title || '').trim() || loc.defaultTitle;
    var moodLoc = MOODS[st.mood][LANG];

    ctx.save();
    ctx.clearRect(0, 0, CW, CH);

    /* --- background art --- */
    var didDraw = drawCover(ctx, ART_READY[st.theme]);
    if (!didDraw) {
      var g = ctx.createLinearGradient(0, 0, 0, CH);
      g.addColorStop(0, th.scrim); g.addColorStop(0.6, '#122033'); g.addColorStop(1, '#0A1320');
      ctx.fillStyle = g; ctx.fillRect(0, 0, CW, CH);
    }

    /* --- top scrim --- */
    var topG = ctx.createLinearGradient(0, 0, 0, 300);
    topG.addColorStop(0, 'rgba(5,9,16,.70)');
    topG.addColorStop(0.55, 'rgba(5,9,16,.34)');
    topG.addColorStop(1, 'rgba(5,9,16,0)');
    ctx.fillStyle = topG; ctx.fillRect(0, 0, CW, 300);

    /* --- bottom cinematic scrim --- */
    var botG = ctx.createLinearGradient(0, 760, 0, CH);
    botG.addColorStop(0, 'rgba(6,10,18,0)');
    botG.addColorStop(0.38, hexA(th.scrim, .80));
    botG.addColorStop(0.72, hexA('#060A12', .95));
    botG.addColorStop(1, 'rgba(5,8,14,.985)');
    ctx.fillStyle = botG; ctx.fillRect(0, 760, CW, CH - 760);

    /* accent glow behind title */
    var glow = ctx.createRadialGradient(500, 1150, 20, 500, 1150, 520);
    glow.addColorStop(0, hexA(th.accent2, .16));
    glow.addColorStop(1, hexA(th.accent2, 0));
    ctx.fillStyle = glow; ctx.fillRect(0, 760, CW, CH - 760);

    /* side vignette */
    var vg = ctx.createLinearGradient(0, 0, 140, 0);
    vg.addColorStop(0, 'rgba(5,9,16,.42)'); vg.addColorStop(1, 'rgba(5,9,16,0)');
    ctx.fillStyle = vg; ctx.fillRect(0, 0, 140, CH);
    var vg2 = ctx.createLinearGradient(CW, 0, CW - 140, 0);
    vg2.addColorStop(0, 'rgba(5,9,16,.42)'); vg2.addColorStop(1, 'rgba(5,9,16,0)');
    ctx.fillStyle = vg2; ctx.fillRect(CW - 140, 0, 140, CH);

    /* --- seeded sparkles / bokeh (personalised by names + title) --- */
    var seed = hashStr(st.theme + '|' + n1 + '|' + n2 + '|' + title);
    var rnd = mulberry32(seed);
    ctx.save();
    for (var b = 0; b < 9; b++) {
      var bx = rnd() * CW, by = 120 + rnd() * 720, br = 26 + rnd() * 70;
      var rg = ctx.createRadialGradient(bx, by, 0, bx, by, br);
      rg.addColorStop(0, hexA(th.accent2, .12));
      rg.addColorStop(1, hexA(th.accent2, 0));
      ctx.fillStyle = rg; ctx.fillRect(bx - br, by - br, br * 2, br * 2);
    }
    for (var i = 0; i < 34; i++) {
      var sx = rnd() * CW, sy = 110 + rnd() * 760, sr = 3 + rnd() * 8;
      var col = rnd() > 0.45 ? th.accent2 : '#FFFFFF';
      drawStar(ctx, sx, sy, sr, col, 0.22 + rnd() * 0.55);
    }
    ctx.restore();

    /* --- top studio line --- */
    ctx.textAlign = 'center';
    ctx.textBaseline = 'alphabetic';
    ctx.fillStyle = 'rgba(255,250,240,.88)';
    ctx.font = '500 21px ' + FONT_SANS;
    setLS(ctx, '7px');
    ctx.fillText('HARU PRESS STUDIO PRESENTS', 500, 76);

    ctx.fillStyle = hexA(th.accent2, .95);
    ctx.font = '500 15px ' + FONT_SANS;
    setLS(ctx, '4px');
    ctx.fillText('A HARU PRESS ORIGINAL  ·  ' + loc.edition, 500, 110);

    /* thin gold rules left/right of top line */
    ctx.fillStyle = hexA(th.accent2, .5);
    ctx.fillRect(330, 106, 56, 1.5);
    ctx.fillRect(614, 106, 56, 1.5);

    /* --- tagline --- */
    var tgSize = fitSize(ctx, loc.tagline, 800, 31, 20, '500', FONT_SERIF, 0.02);
    setLS(ctx, '1px');
    ctx.font = '500 ' + tgSize + 'px ' + FONT_SERIF;
    ctx.fillStyle = hexA(th.accent2, .96);
    ctx.shadowColor = 'rgba(0,0,0,.55)'; ctx.shadowBlur = 12; ctx.shadowOffsetY = 2;
    ctx.fillText('“' + loc.tagline + '”', 500, 992);
    ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;

    /* divider diamond */
    ctx.fillStyle = hexA(th.accent2, .8);
    ctx.fillRect(430, 1018, 140, 1.5);
    ctx.save();
    ctx.translate(500, 1018.75); ctx.rotate(Math.PI / 4);
    ctx.fillRect(-5, -5, 10, 10);
    ctx.restore();

    /* --- title --- */
    var titleLines = splitTitle(ctx, title, FONT_SERIF);
    var maxLine = titleLines.reduce(function (m, l) { return Math.max(m, l.length); }, 0);
    var startPx = titleLines.length > 1 ? 86 : 108;
    var minPx = 44;
    var linePx = startPx;
    for (var li = 0; li < titleLines.length; li++) {
      var s = fitSize(ctx, titleLines[li], 860, linePx, minPx, '700', FONT_SERIF, 0.02);
      if (s < linePx) linePx = s;
    }
    linePx = Math.min(linePx, startPx);
    var lineH = Math.round(linePx * 1.13);
    var titleBaseline = titleLines.length > 1 ? 1108 : 1150;
    ctx.font = '700 ' + linePx + 'px ' + FONT_SERIF;
    setLS(ctx, Math.round(linePx * 0.02) + 'px');
    ctx.textAlign = 'center';
    ctx.fillStyle = '#FFF9EC';
    ctx.shadowColor = 'rgba(0,0,0,.65)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 5;
    for (var k = 0; k < titleLines.length; k++) {
      ctx.fillText(titleLines[k], 500, titleBaseline + k * lineH);
    }
    ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
    var titleBottom = titleBaseline + (titleLines.length - 1) * lineH;

    /* --- names --- */
    var nameY = titleBottom + 86;
    if (nameY > 1310) nameY = 1310;
    var sep = LANG === 'ko' ? '  &  ' : '  &  ';
    var fullNames = n1 + sep + n2;
    var namePx = fitSize(ctx, fullNames, 840, 54, 30, '700', FONT_SERIF, 0.02);
    setLS(ctx, '3px');
    ctx.font = '700 ' + namePx + 'px ' + FONT_SERIF;
    var w1 = measure(ctx, n1, 3) + 3, ws = measure(ctx, '  &  ', 3) + 3, w2 = measure(ctx, n2, 3) + 3;
    var totalW = w1 + ws + w2;
    var startX = 500 - totalW / 2;
    ctx.textAlign = 'left';
    ctx.fillStyle = '#FFF9EC';
    ctx.fillText(n1, startX, nameY);
    ctx.fillStyle = hexA(th.accent2, .98);
    ctx.fillText('  &  ', startX + w1, nameY);
    ctx.fillStyle = '#FFF9EC';
    ctx.fillText(n2, startX + w1 + ws, nameY);

    /* short rule under names */
    ctx.fillStyle = hexA(th.accent2, .55);
    ctx.fillRect(500 - 60, nameY + 26, 120, 1.5);

    /* --- credits --- */
    ctx.textAlign = 'center';
    ctx.fillStyle = 'rgba(255,255,255,.68)';
    ctx.font = '500 17px ' + FONT_SANS;
    setLS(ctx, '5px');
    ctx.fillText(loc.genre + '  ·  A 3D ANIMATED SHORT FILM', 500, 1392);

    ctx.fillStyle = 'rgba(255,255,255,.5)';
    ctx.font = '500 15px ' + FONT_SANS;
    setLS(ctx, '4px');
    ctx.fillText((LANG === 'ko' ? '당신의 사연으로 만든 한 편의 영화' : 'A FILM MADE FROM YOUR STORY') + '  ·  ' + moodLoc.name.toUpperCase(), 500, 1424);

    ctx.fillStyle = hexA(th.accent2, .8);
    ctx.font = '500 15px ' + FONT_SANS;
    setLS(ctx, '6px');
    ctx.fillText('HARU PRESS STUDIO  ·  HARUPRESS', 500, 1460);

    /* --- watermark for preview canvas (optional) --- */
    if (watermark) {
      ctx.save();
      ctx.translate(500, 750);
      ctx.rotate(-Math.PI / 9);
      ctx.globalAlpha = 0.06;
      ctx.fillStyle = '#FFFFFF';
      ctx.font = '700 92px ' + FONT_SANS;
      setLS(ctx, '10px');
      ctx.fillText('HARU PRESS', 0, 0);
      ctx.restore();
    }

    ctx.restore();
  }

  function hexA(hex, a) {
    var h = hex.replace('#', '');
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    var r = parseInt(h.slice(0, 2), 16), g = parseInt(h.slice(2, 4), 16), b = parseInt(h.slice(4, 6), 16);
    return 'rgba(' + r + ',' + g + ',' + b + ',' + a + ')';
  }

  function redrawPosters() {
    drawPoster($('#posterCanvas1'), state, false);
    if (!$('[data-step-panel="3"]').hidden) drawPoster($('#posterCanvas2'), state, false);
  }

  /* =====================================================================
   * 5. WIZARD / STEP 1
   * ===================================================================== */

  var panels = {}; // step -> element
  var stepEls = {};

  function setTheme(theme) {
    if (!THEMES[theme]) return;
    var prevDefaultTitles = THEMES[state.theme][LANG].titles.concat([THEMES[state.theme][LANG].defaultTitle]);
    state.theme = theme;
    var loc = THEMES[theme][LANG];
    if (!state.titleTouched || !state.title.trim()) {
      state.title = loc.defaultTitle;
      state.titleTouched = false;
    }
    if (!state.moodTouched) {
      state.mood = SAMPLES[LANG][theme].mood;
    }
    $$('.theme-card').forEach(function (el) {
      var on = el.dataset.theme === theme;
      el.classList.toggle('is-on', on);
      el.setAttribute('aria-checked', on ? 'true' : 'false');
    });
    $('#name1Label').textContent = loc.n1;
    $('#name2Label').textContent = loc.n2;
    $('#name1').placeholder = loc.p1;
    $('#name2').placeholder = loc.p2;
    $('#title').value = state.title;
    syncMoodUI();
    drawPoster($('#posterCanvas1'), state, false);
    saveState();
  }

  function syncMoodUI() {
    $$('.mood-opt').forEach(function (el) {
      var inp = $('input', el);
      var on = inp.value === state.mood;
      inp.checked = on;
      el.classList.toggle('is-on', on);
    });
  }

  function setStep(step, opts) {
    opts = opts || {};
    step = Math.min(Math.max(1, step | 0), 4);
    if (step > state.maxStep && !opts.force) return;
    state.step = step;
    if (step > state.maxStep) state.maxStep = step;

    for (var s = 1; s <= 4; s++) {
      panels[s].hidden = (s !== step);
      var li = $('.stepper li[data-step="' + s + '"]');
      li.classList.toggle('active', s === step);
      li.classList.toggle('done', s < step);
      li.classList.toggle('locked', s > state.maxStep);
      li.setAttribute('aria-current', s === step ? 'step' : 'false');
    }

    if (step === 2) syncStep2Inputs();
    if (step === 3) buildPreview();
    if (step === 4) { renderSummary(); if (state.orderCreated) refreshOrder(); }

    saveState();
    if (!opts.noScroll) {
      var top = $('#funnel').getBoundingClientRect().top + window.pageYOffset - 68;
      window.scrollTo({ top: Math.max(0, top), behavior: opts.instant ? 'auto' : 'smooth' });
    }
  }

  function fieldError(el, on) {
    el.classList.toggle('is-invalid', !!on);
    el.setAttribute('aria-invalid', on ? 'true' : 'false');
  }

  function validateStep1() {
    var ok = true;
    var a = $('#name1'), b = $('#name2');
    if (!state.name1.trim()) { fieldError(a, true); ok = false; } else fieldError(a, false);
    if (!state.name2.trim()) { fieldError(b, true); ok = false; } else fieldError(b, false);
    var err = $('#step1Err');
    err.textContent = ok ? '' : T.nameRequired;
    err.hidden = ok;
    if (!ok) (!state.name1.trim() ? a : b).focus();
    return ok;
  }

  function validateStep2() {
    var ids = ['q1', 'q2', 'q3', 'q4', 'q5', 'q6'];
    var firstBad = null;
    ids.forEach(function (id) {
      var el = $('#' + id);
      var bad = state[id].trim().length < 2;
      fieldError(el, bad);
      if (bad && !firstBad) firstBad = el;
    });
    var err = $('#step2Err');
    var ok = !firstBad;
    err.textContent = ok ? '' : T.qRequired;
    err.hidden = ok;
    if (firstBad) { firstBad.focus(); firstBad.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
    return ok;
  }

  function syncStep2Inputs() {
    ['q1', 'q2', 'q3', 'q4', 'q5', 'q6'].forEach(function (id) {
      $('#' + id).value = state[id] || '';
    });
    $('#receiver').value = state.receiver || '';
    syncMoodUI();
  }

  function fillSample() {
    var smp = SAMPLES[LANG][state.theme];
    ['q1', 'q2', 'q3', 'q4', 'q5', 'q6'].forEach(function (id) {
      state[id] = smp[id];
      var el = $('#' + id);
      el.value = smp[id];
      fieldError(el, false);
    });
    state.mood = smp.mood;
    state.moodTouched = true;
    syncMoodUI();
    $('#step2Err').hidden = true;
    saveState();
    toast(LANG === 'ko' ? '예시 사연을 채웠어요. 자유롭게 고쳐 보세요.' : 'Sample story filled in — edit it freely.');
  }

  /* =====================================================================
   * 6. STEP 3 — PREVIEW
   * ===================================================================== */

  function buildPreview() {
    drawPoster($('#posterCanvas2'), state, false);
    var th = THEMES[state.theme][LANG];
    var mood = MOODS[state.mood][LANG];
    var n1 = state.name1.trim() || th.p1;
    var n2 = state.name2.trim() || th.p2;
    var title = state.title.trim() || th.defaultTitle;

    $('#previewTitle').textContent = title;
    $('#previewMeta').textContent = n1 + ' & ' + n2 + ' · ' + mood.name + ' · ' + T.previewMetaTail;
    $('#previewChips').innerHTML =
      '<span>' + esc(th.name) + '</span>' +
      '<span>' + esc(LANG === 'ko' ? '음악 · ' : 'Music · ') + esc(mood.music) + '</span>' +
      '<span>' + esc(LANG === 'ko' ? '화풍 · ' : 'Look · ') + esc(mood.look) + '</span>';
    $('#previewLine').innerHTML = '<small>' + esc(T.dlgLabel) + '</small>' + esc('“' + state.q6.trim() + '”');

    var map = {
      n1: n1, n2: n2, n1wa: josa(n1, 'wa'), n2wa: josa(n2, 'wa'), n1i: josa(n1, 'i'), n2i: josa(n2, 'i'),
      placeShort: trimText(state.q2, LANG === 'ko' ? 18 : 32),
      q1: trimText(state.q1, 150),
      q2: trimText(state.q2, 150),
      q3: trimText(state.q3, 150),
      q4Short: trimText(state.q4, LANG === 'ko' ? 24 : 42),
      q4: trimText(state.q4, 150),
      q5: trimText(state.q5, 150),
      q6: trimText(state.q6, 150),
      title: title
    };
    var tpls = SCENES[LANG][state.theme];
    var html = tpls.map(function (sc, i) {
      var num = ('0' + (i + 1)).slice(-2);
      var body = '<h5>' + esc(fillTpl(sc.t, map)) + '</h5>' +
        '<span class="shot">' + esc(fillTpl(sc.shot, map)) + '</span>' +
        '<p class="vis">' + esc(fillTpl(sc.vis, map)) + '</p>';
      if (sc.dlg) {
        body += '<p class="dlg"><b>' + esc(T.dlgLabel) + '</b> ' + esc('“' + fillTpl(sc.dlg, map) + '”') + '</p>';
      } else {
        body += '<p class="vo"><b>' + esc(T.voLabel) + '</b>' + esc(fillTpl(sc.vo, map)) + '</p>';
      }
      return '<li class="scene"><div class="snum">' + esc(T.sceneLabel) + '<b>' + num + '</b></div><div class="sbody">' + body + '</div></li>';
    }).join('');
    $('#sceneList').innerHTML = html;
  }

  /* =====================================================================
   * 7. STEP 4 — PRICING, UPSELLS, ORDER
   * ===================================================================== */

  function currentTotals() {
    var planPrice = P.plans[state.plan] || 0;
    var lines = [{ key: 'plan', label: T.planNames[state.plan], price: planPrice }];
    ['song', 'book', 'letter'].forEach(function (k) {
      if (state.upsells[k]) lines.push({ key: k, label: T.upsellNames[k], price: P.upsells[k] });
    });
    var total = lines.reduce(function (s, l) { return s + l.price; }, 0);
    return { lines: lines, total: total, planPrice: planPrice };
  }

  function perSecText(plan) {
    var secs = P.secs[plan], price = P.plans[plan];
    if (LANG === 'en') {
      var cents = (price / secs).toFixed(2);
      return '$' + cents + ' / sec';
    }
    return T.perSec(Math.round(price / secs));
  }

  function renderSummary() {
    var tot = currentTotals();
    $('#osLines').innerHTML = tot.lines.map(function (l) {
      return '<div class="os-line"><span>' + esc(l.label) + '</span><span>' + fmtPrice(l.price) + '</span></div>';
    }).join('');
    $('#osTotal').textContent = fmtPrice(tot.total);
    $$('.plan').forEach(function (el) {
      var on = el.dataset.plan === state.plan;
      el.classList.toggle('is-on', on);
      var inp = $('input', el); if (inp) inp.checked = on;
      el.setAttribute('aria-checked', on ? 'true' : 'false');
    });
    // per-second rates are static in HTML but confirm plan labels dynamically
    $$('.upsell').forEach(function (el) {
      var inp = $('input', el);
      inp.checked = !!state.upsells[inp.dataset.up];
      el.classList.toggle('is-on', !!state.upsells[inp.dataset.up]);
    });
    saveState();
    if (state.orderCreated && !$('#orderPanel').hidden) refreshOrder();
  }

  function buildBriefData() {
    var th = THEMES[state.theme][LANG], mood = MOODS[state.mood][LANG];
    var n1 = state.name1.trim() || th.p1, n2 = state.name2.trim() || th.p2;
    var title = state.title.trim() || th.defaultTitle;
    var tot = currentTotals();
    return {
      ref: state.orderRef, createdAt: state.orderAt, lang: LANG,
      theme: { key: state.theme, name: th.name },
      stars: [state.name1.trim(), state.name2.trim()],
      title: title,
      mood: { key: state.mood, name: mood.name },
      giftFor: state.receiver.trim(),
      answers: { q1: state.q1.trim(), q2: state.q2.trim(), q3: state.q3.trim(), q4: state.q4.trim(), q5: state.q5.trim(), q6: state.q6.trim() },
      plan: { seconds: P.secs[state.plan], name: T.planNames[state.plan], price: P.plans[state.plan] },
      upsells: ['song', 'book', 'letter'].filter(function (k) { return state.upsells[k]; }).map(function (k) { return { key: k, name: T.upsellNames[k], price: P.upsells[k] }; }),
      total: tot.total,
      currency: LANG === 'ko' ? 'KRW' : 'USD',
      contactEmail: CFG.email || '01091433368z@gmail.com'
    };
  }

  function buildBriefText() {
    var d = buildBriefData();
    var L = [];
    L.push(T.briefTitle);
    L.push(T.briefRef + ': ' + d.ref);
    L.push(T.briefTime + ': ' + d.createdAt);
    L.push('');
    L.push(T.briefFilm);
    L.push(T.briefTheme + ': ' + d.theme.name);
    L.push(T.briefStars + ': ' + (d.stars[0] || d.stars.length ? d.stars.join(' & ') : ''));
    L.push(T.briefTitleLabel + ': ' + d.title);
    L.push(T.briefMood + ': ' + d.mood.name);
    L.push(T.briefGift + ': ' + (d.giftFor || T.briefGiftNone));
    L.push('');
    L.push(T.briefQA);
    for (var i = 0; i < 6; i++) {
      var v = d.answers['q' + (i + 1)] || '';
      L.push((i + 1) + '. ' + T.qLabels[i] + ': ' + (i === 5 ? '“' + v + '”' : v));
    }
    L.push('');
    L.push(T.briefOrder);
    L.push(T.briefLength + ': ' + d.plan.name + ' (' + d.plan.seconds + (LANG === 'ko' ? '초' : ' sec') + ') · ' + fmtPrice(d.plan.price));
    d.upsells.forEach(function (u) { L.push(u.name + ': +' + fmtPrice(u.price)); });
    L.push(T.briefTotal + ': ' + fmtPrice(d.total));
    L.push('');
    L.push(T.briefNext);
    T.briefNextLines(CFG.email || '01091433368z@gmail.com').forEach(function (s) { L.push(s); });
    L.push('');
    L.push(T.briefFooter);
    return L.join('\n');
  }

  function refreshOrder() {
    if (!state.orderRef) {
      state.orderRef = genRef();
      state.orderAt = nowKst();
      state.orderCreated = true;
    }
    var d = buildBriefData();
    var brief = buildBriefText();
    $('#orderRef').textContent = state.orderRef;
    $('#btnBriefText').value = brief;
    $('#briefJson').textContent = JSON.stringify(d, null, 2);
    var subject = T.mailSubject(state.orderRef, d.title);
    $('#btnMailto').href = 'mailto:' + encodeURIComponent(CFG.email || '01091433368z@gmail.com') +
      '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(brief);

    // Gumroad (only when configured for this plan)
    var gUrl = CFG.gumroad && CFG.gumroad[LANG] && CFG.gumroad[LANG].plans && CFG.gumroad[LANG].plans[state.plan];
    var gBtn = $('#btnGumroad');
    if (gUrl) { gBtn.href = gUrl; gBtn.hidden = false; $('#gumroadNote').hidden = false; }
    else { gBtn.hidden = true; $('#gumroadNote').hidden = true; }

    // Kmong (국내 결제 버튼: config.js에 URL이 있을 때만 표시)
    var kUrl = CFG.kmong && CFG.kmong[LANG];
    var kBtn = $('#btnKmong');
    if (kBtn) {
      var kNote = $('#kmongNote');
      if (kUrl) { kBtn.href = kUrl; kBtn.hidden = false; if (kNote) kNote.hidden = false; }
      else { kBtn.hidden = true; if (kNote) kNote.hidden = true; }
    }

    $('#copyStatus').textContent = '';
    $('#btnCopyBrief').textContent = T.copyBtn;
    saveState();
  }

  function createOrder() {
    if (!state.orderRef) { state.orderRef = genRef(); state.orderAt = nowKst(); }
    state.orderCreated = true;
    refreshOrder();
    var panel = $('#orderPanel');
    panel.hidden = false;
    $('#orderStatus').textContent = T.orderCreated;
    setTimeout(function () { panel.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 60);
    saveState();
  }

  /* =====================================================================
   * 8. CLIPBOARD / FILES / TOAST
   * ===================================================================== */

  var toastTimer = null;
  function toast(msg) {
    var el = $('#toast');
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove('show'); }, 2600);
  }

  function copyFallback(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed'; ta.style.left = '-9999px'; ta.style.top = '0';
    document.body.appendChild(ta);
    ta.focus(); ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  async function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      try { await navigator.clipboard.writeText(text); return true; } catch (e) { /* fall through */ }
    }
    return copyFallback(text);
  }

  function downloadBlob(blob, filename) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url; a.download = filename;
    document.body.appendChild(a); a.click();
    setTimeout(function () { document.body.removeChild(a); URL.revokeObjectURL(url); }, 400);
  }

  function sanitizeName(s) {
    return String(s || '').trim().replace(/[\\/:*?"<>|]+/g, '').replace(/\s+/g, '-').slice(0, 24);
  }

  function posterFileName() {
    var a = sanitizeName(state.name1) || 'A', b = sanitizeName(state.name2) || 'B';
    return T.posterFilePrefix + a + '_' + b + '.png';
  }

  function downloadPoster(canvas) {
    try {
      canvas.toBlob(function (blob) {
        if (!blob) { toast(T.posterFail); return; }
        downloadBlob(blob, posterFileName());
        toast(T.posterSaved);
      }, 'image/png');
    } catch (e) {
      toast(T.posterFail);
    }
  }

  function downloadBrief() {
    if (!state.orderCreated) createOrder();
    var brief = buildBriefText();
    var blob = new Blob([brief], { type: 'text/plain;charset=utf-8' });
    downloadBlob(blob, T.briefFilePrefix + state.orderRef + '.txt');
    toast(T.downloaded);
  }

  async function copyBrief() {
    if (!state.orderCreated) createOrder();
    var ok = await copyText(buildBriefText());
    var btn = $('#btnCopyBrief');
    if (ok) {
      $('#copyStatus').textContent = T.copied;
      btn.textContent = T.copyDone;
      toast(T.copied);
    } else {
      $('#copyStatus').textContent = T.copyFail;
      var ta = $('#btnBriefText'); ta.focus(); ta.select();
    }
  }

  async function copyJson() {
    if (!state.orderCreated) createOrder();
    var ok = await copyText(JSON.stringify(buildBriefData(), null, 2));
    toast(ok ? T.copiedJson : T.copyFail);
  }

  /* =====================================================================
   * 9. BINDINGS + INIT
   * ===================================================================== */

  function bind() {
    // stepper
    $$('.stepper li').forEach(function (li) {
      li.addEventListener('click', function () {
        var to = parseInt(li.dataset.step, 10);
        if (to <= state.maxStep) setStep(to);
        else if (to === 2 && validateStep1()) { state.maxStep = 2; setStep(2); }
      });
    });

    // theme cards
    $$('.theme-card').forEach(function (el) {
      el.addEventListener('click', function () { setTheme(el.dataset.theme); });
    });

    // step 1 inputs
    var name1 = $('#name1'), name2 = $('#name2'), title = $('#title');
    function clearStep1ErrorIfOk() { if (state.name1.trim() && state.name2.trim()) { var e = $('#step1Err'); e.hidden = true; e.textContent = ''; } }
    name1.addEventListener('input', function () { state.name1 = name1.value; fieldError(name1, false); clearStep1ErrorIfOk(); drawPoster($('#posterCanvas1'), state, false); saveState(); });
    name2.addEventListener('input', function () { state.name2 = name2.value; fieldError(name2, false); clearStep1ErrorIfOk(); drawPoster($('#posterCanvas1'), state, false); saveState(); });
    title.addEventListener('input', function () { state.title = title.value; state.titleTouched = true; drawPoster($('#posterCanvas1'), state, false); saveState(); });

    function cycleTitle() {
      var loc = THEMES[state.theme][LANG];
      var list = loc.titles;
      var cur = (state.title || '').trim();
      var idx = list.indexOf(cur);
      var next = list[(idx + 1) % list.length];
      if (next === cur) next = loc.defaultTitle === cur ? list[0] : loc.defaultTitle;
      state.title = next; state.titleTouched = true;
      title.value = next;
      drawPoster($('#posterCanvas1'), state, false); saveState();
    }
    $('#titleSuggest').addEventListener('click', cycleTitle);
    $('#btnShuffleTitle').addEventListener('click', cycleTitle);

    $('#btnDownloadPoster').addEventListener('click', function () { downloadPoster($('#posterCanvas1')); });
    $('#btnDownloadPoster2').addEventListener('click', function () { downloadPoster($('#posterCanvas2')); });

    $('#btnToStep2').addEventListener('click', function () {
      if (!validateStep1()) return;
      state.maxStep = Math.max(state.maxStep, 2);
      setStep(2);
    });

    // step 2
    $('#btnSampleFill').addEventListener('click', fillSample);
    ['q1', 'q2', 'q3', 'q4', 'q5', 'q6'].forEach(function (id) {
      var el = $('#' + id);
      el.addEventListener('input', function () {
        state[id] = el.value; fieldError(el, false);
        if ($('.is-invalid', panels[2]) === null) { var e = $('#step2Err'); e.hidden = true; e.textContent = ''; }
        saveState();
      });
    });
    $('#receiver').addEventListener('input', function () { state.receiver = this.value; saveState(); });
    $$('.mood-opt').forEach(function (el) {
      var inp = $('input', el);
      inp.addEventListener('change', function () {
        if (inp.checked) { state.mood = inp.value; state.moodTouched = true; syncMoodUI(); saveState(); }
      });
      el.addEventListener('click', function () {
        state.mood = inp.value; state.moodTouched = true; syncMoodUI(); saveState();
      });
    });
    $('#btnToStep3').addEventListener('click', function () {
      if (!validateStep2()) return;
      state.maxStep = Math.max(state.maxStep, 3);
      setStep(3);
    });

    // step 3
    $('#btnToStep4').addEventListener('click', function () {
      state.maxStep = Math.max(state.maxStep, 4);
      setStep(4);
    });

    // generic back buttons
    $$('[data-goto]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var to = parseInt(btn.dataset.goto, 10);
        if (to === 2) syncStep2Inputs();
        setStep(to);
      });
    });

    // step 4 plans
    $$('.plan').forEach(function (el) {
      el.addEventListener('click', function () {
        state.plan = el.dataset.plan;
        renderSummary();
        $('#orderStatus').textContent = '';
      });
      var inp = $('input', el);
      inp.addEventListener('change', function () { state.plan = el.dataset.plan; renderSummary(); });
    });
    $$('.upsell input').forEach(function (inp) {
      inp.addEventListener('change', function () {
        state.upsells[inp.dataset.up] = inp.checked;
        renderSummary();
      });
    });

    $('#btnOrder').addEventListener('click', createOrder);
    $('#btnCopyBrief').addEventListener('click', copyBrief);
    $('#btnCopyJson').addEventListener('click', copyJson);
    $('#btnDownloadBrief').addEventListener('click', downloadBrief);

    // reset link
    var resetBtn = $('#btnReset');
    if (resetBtn) resetBtn.addEventListener('click', function () {
      if (!window.confirm(LANG === 'ko' ? '입력한 내용을 모두 지우고 처음부터 다시 시작할까요?' : 'Clear everything and start over?')) return;
      try { localStorage.removeItem(STORE_KEY); } catch (e) { /* noop */ }
      window.location.reload();
    });
  }

  function hydrateFromState() {
    // step1
    $$('.theme-card').forEach(function (el) {
      var on = el.dataset.theme === state.theme;
      el.classList.toggle('is-on', on);
      el.setAttribute('aria-checked', on ? 'true' : 'false');
    });
    var loc = THEMES[state.theme][LANG];
    $('#name1Label').textContent = loc.n1;
    $('#name2Label').textContent = loc.n2;
    $('#name1').placeholder = loc.p1;
    $('#name2').placeholder = loc.p2;
    $('#name1').value = state.name1;
    $('#name2').value = state.name2;
    if (!state.title.trim()) state.title = loc.defaultTitle;
    $('#title').value = state.title;
    syncMoodUI();
    ['q1', 'q2', 'q3', 'q4', 'q5', 'q6'].forEach(function (id) { $('#' + id).value = state[id] || ''; });
    $('#receiver').value = state.receiver || '';
    // fix per-second rate chips (safety: keep static HTML consistent)
    $$('.p-rate').forEach(function (el) {
      var p = el.dataset.plan;
      if (p && P.plans[p]) el.textContent = perSecText(p);
    });
  }

  async function init() {
    panels[1] = $('[data-step-panel="1"]'); panels[2] = $('[data-step-panel="2"]');
    panels[3] = $('[data-step-panel="3"]'); panels[4] = $('[data-step-panel="4"]');

    loadState();
    bind();
    hydrateFromState();

    // fonts: make sure HaruSans & serif are ready before painting text on canvas
    if (document.fonts && document.fonts.load) {
      try {
        await Promise.race([
          Promise.all([
            document.fonts.load('700 40px HaruSans'),
            document.fonts.load('500 40px HaruSans'),
            document.fonts.load('400 40px HaruSans')
          ]),
          new Promise(function (res) { setTimeout(res, 1500); })
        ]);
      } catch (e) { /* ignore */ }
    }

    await preloadArt();
    redrawPosters();

    // initial step
    var startStep = state.step || 1;
    if (startStep > state.maxStep) startStep = state.maxStep;
    setStep(startStep, { noScroll: true, force: true });
    if (state.orderCreated && state.orderRef) {
      // restore order panel
      refreshOrder();
      $('#orderPanel').hidden = false;
    }

    // year in footer
    $$('.js-year').forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

    document.body.classList.add('is-ready');
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
