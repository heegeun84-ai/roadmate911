# 2026 추석 선물세트 홍보 영상 (THE ONE HEALTHLAB)

SNS(인스타그램 릴스 / 유튜브 쇼츠 / 틱톡) 업로드용 세로형 애니메이션 영상입니다.

- **결과물**: `output/chuseok_promo_9x16.mp4` — 1080×1920(9:16 세로), 30fps, 20초, H.264, 무음
- **구성**: 후킹 질문 → 타이틀(秋夕 낙관 스탬프) → 1호 세트(59,900원) → 2호 세트(88,000원) → 3호 세트(37,900원) → 대량구매 혜택(최대 25%) → 네이버 "더원헬스랩" 검색 CTA
- 영상 속 가격·구성·할인율(21%/22~25%)은 추석 선물세트 전단지 수치 그대로이며, 제품 컷·달·낙관 도장은 전단지 원본에서 잘라낸 이미지입니다(`assets/`).

## 다시 렌더링하는 법

`video.html`이 애니메이션 원본입니다(모든 CSS 애니메이션을 일시정지해 두고
렌더러가 `window.__seek(ms)`로 타임라인을 프레임 단위로 이동시키는 결정적 렌더링 방식).

```bash
cd promo/chuseok-2026
npm i                                # playwright 설치
pip install imageio-ffmpeg           # 정적 ffmpeg 바이너리 (libx264 포함)
node render.mjs                      # -> output/chuseok_promo_9x16.mp4
node render.mjs --preview 1,5,10,18  # 특정 시점 스틸만 뽑아 확인
```

Chromium 경로는 `render.mjs`의 `executablePath`(기본 `/opt/pw-browsers/chromium`)를
환경에 맞게 바꾸면 됩니다. 시스템 ffmpeg를 쓰려면 `--ffmpeg <경로>`를 넘기세요.

## 문구를 수정할 때

`assets/fonts/`의 폰트(Noto Sans KR·Noto Serif KR·Black Han Sans)는 저장소 용량을 위해
현재 영상에 쓰인 글자만 남긴 **서브셋본**입니다(`_subset_chars.txt`가 포함 글자 목록).
`video.html`의 문구에 새 글자를 추가하면 해당 글자가 빠진 폰트로는 □로 표시되므로,
Google Fonts에서 전체 폰트를 다시 받아 교체한 뒤 렌더링하세요.
