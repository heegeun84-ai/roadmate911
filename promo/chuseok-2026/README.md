# 2026 추석 선물세트 홍보 영상 (THE ONE HEALTHLAB)

SNS(인스타그램 릴스 / 유튜브 쇼츠 / 틱톡) 업로드용 세로형 애니메이션 영상입니다.
네이비 밤하늘 + 골드 톤의 추석 전단지 디자인을 그대로 따랐습니다.

- **결과물**: `output/chuseok_promo_9x16.mp4` — 1080×1920(9:16 세로), 30fps, 20초, H.264 + AAC
- **구성**: 후킹 질문 → 타이틀(秋夕 낙관 스탬프) → 1호 세트(인기상품·59,900원) → 2호 세트(강력추천·88,000원) → 3호 세트(프리미엄·37,900원) → 대량구매 혜택(최대 25%) → 네이버 "더원헬스랩" 검색 CTA
- **오디오**: 가야금 느낌의 오음계 플럭 멜로디 + 은은한 패드, 장면 전환 휘시·도장 쿵·가격 팝·타이핑 틱·검색 차임 효과음 (전부 `audio/make_audio.py`에서 numpy로 합성)
- 영상 속 가격·구성·할인율(21%/22~25%)은 전단지 수치 그대로이며, 제품 컷·달·전통 문양은 전단지 원본에서 잘라낸 이미지입니다(`assets/`).

## 다시 렌더링하는 법

`video.html`이 애니메이션 원본입니다(모든 CSS 애니메이션을 일시정지해 두고
렌더러가 `window.__seek(ms)`로 타임라인을 프레임 단위로 이동시키는 결정적 렌더링 방식).

```bash
cd promo/chuseok-2026
npm i                                # playwright 설치
pip install numpy imageio-ffmpeg     # 오디오 합성 + 정적 ffmpeg (libx264 포함)
( cd audio && python3 make_audio.py )  # -> audio/audio.wav (사운드트랙)
node render.mjs                      # -> output/chuseok_promo_9x16.mp4 (audio.wav이 있으면 자동 합성)
node render.mjs --preview 1,5,10,18  # 특정 시점 스틸만 뽑아 확인
```

Chromium 경로는 `render.mjs`의 `executablePath`(기본 `/opt/pw-browsers/chromium`)를
환경에 맞게 바꾸면 됩니다. 시스템 ffmpeg를 쓰려면 `--ffmpeg <경로>`를 넘기세요.

## 문구를 수정할 때

`assets/fonts/`의 폰트(Noto Sans KR·Noto Serif KR·Black Han Sans)는 저장소 용량을 위해
현재 영상에 쓰인 글자만 남긴 **서브셋본**입니다(`_subset_chars.txt`가 포함 글자 목록).
`video.html`의 문구에 새 글자를 추가하면 해당 글자가 빠진 폰트로는 □로 표시되므로,
Google Fonts에서 전체 폰트를 다시 받아 교체한 뒤 렌더링하세요.

효과음 타이밍은 `audio/make_audio.py`의 SFX cue 목록이 `video.html`의 애니메이션
딜레이와 초 단위로 맞춰져 있으니, 장면 타이밍을 바꾸면 함께 조정하세요.
