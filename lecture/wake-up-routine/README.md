# 기상 루틴 1분 — 세로형 강의 애니메이션

강의 슬라이드 **"01 기상 루틴 (1분)"** 의 내용을 설명하는 세로(9:16, 1080×1920) 애니메이션 영상입니다.

- **결과물**: `wake-up-routine_1080x1920.mp4` (1080×1920, 30fps, 58초, H.264)
- **썸네일**: `thumbnail.png`

## 구성 (총 58초)

| 구간 | 내용 |
|---|---|
| 00:00–00:05 | 인트로 — "01 기상 루틴 · 아침을 여는 1분" |
| 00:05–00:19 | STEP 1 누운 채 뇌와 자율신경 깨우기 — 손가락 잼잼 · 손발목 돌리기 · 심호흡 3회 |
| 00:19–00:31 | STEP 2 척추 및 관절 이완 — 기지개 켜기 · 무릎 안기 |
| 00:31–00:45 | STEP 3 단계적 일어나기 — 옆으로 돌아눕기 → 침대가에 걸터앉기 → 천천히 일어서기 |
| 00:45–00:52 | STEP 4 양치하기 |
| 00:52–00:58 | 마무리 — 4단계 요약 체크리스트 |

## 파일

- `animation.html` — 애니메이션 본체. 모든 장면이 `window.seek(t)` 로 시간 `t`(초)에 따라 결정적으로 그려집니다.
  브라우저에서 `animation.html?play=1` 로 열면 실시간 미리보기가 됩니다.
- `render.mjs` — Chromium(Playwright)으로 프레임을 캡처해 ffmpeg(libx264)로 인코딩하는 렌더러.
- `fonts/` — Pretendard 서체(SIL Open Font License 1.1, © Kil Hyung-jin).

## 다시 렌더링하기

```bash
cd lecture/wake-up-routine
npm install                 # playwright-core, @ffmpeg-installer/ffmpeg
node render.mjs             # → wake-up-routine_1080x1920.mp4
```

Chromium 경로는 기본값 `/opt/pw-browsers/chromium` 이며, 다른 환경에서는
`CHROMIUM_PATH=/path/to/chrome node render.mjs` 처럼 지정하면 됩니다.
(시스템 ffmpeg을 쓰려면 `FFMPEG_PATH` 지정)

내용(문구·타이밍·색상)은 `animation.html` 상단의 CSS/마크업과
`TIMELINE` 주석 아래의 장면 함수(`s0`~`s5`)에서 수정할 수 있습니다.
