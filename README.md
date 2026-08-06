# 길벗 · ROAD MATE

포르쉐 **911 카레라 4 GTS 카브리올레** 오너 모임 **길벗(ROAD MATE)** 을 위한 프라이빗 커뮤니티 웹앱입니다.
단일 `index.html` 로 동작하며, 폰에서 링크/QR로 바로 열립니다. (설치 불필요)

**라이브(배포 시):** `https://heegeun84-ai.github.io/roadmate911/`

## 기능

- 🏁 **멤버 전용 입장** — 공용 초대코드(기본 `GILBUT911`) → 명단에서 본인 선택
- 🏠 **홈 대시보드** — 다음 모임 D-day, 멤버/모임/코스 통계, 공지·자유게시판 피드
- 🏎️ **멤버 도감** — 14명 오너 카드(차 색상·연식·변속기·옵션·한줄소개)
- 📅 **모임 일정 + 참석(RSVP)** — 참석/미정/불참 실시간 집계, 참석자 명단
- 🛣️ **코스 & 맛집** — 드라이브·와인딩·맛집·카페·포토스팟 공유, 지도 링크, 카테고리 필터
- 📸 **갤러리** — 사진 업로드(자동 리사이즈) + 좋아요
- ⚙️ **관리자** — 초대코드·클럽명·PIN 변경, 초대 문구 공유

## 저장 모드

| 모드 | 조건 | 동작 |
|---|---|---|
| **실시간 공유** | `index.html`의 `FB_CONFIG` 채움 | 멤버 전원이 하나의 데이터를 실시간 공유 (권장) |
| **기기별(폴백)** | `FB_CONFIG` 비움(`___`) | 브라우저에만 저장 (혼자 미리보기용) |

## Firebase 실시간 공유 설정 (5~10분)

1. https://console.firebase.google.com → **프로젝트 만들기** (예: `roadmate911`)
2. **빌드 → Realtime Database → 데이터베이스 만들기** → 위치 선택 → **테스트 모드로 시작**
3. **규칙(Rules)** 탭에 아래 저장:
   ```json
   { "rules": { "gilbut": { ".read": true, ".write": true } } }
   ```
4. 프로젝트 설정(⚙️) → **내 앱 → 웹(</>)** 추가 → `firebaseConfig`에서 `apiKey`·`authDomain`·`databaseURL`·`projectId` 복사
5. `index.html` 상단 `FB_CONFIG`의 `"___"` 자리에 붙여넣기 → 커밋/푸시 → 자동 재배포

## GitHub Pages 배포

저장소 **Settings → Pages → Source: `main` / root** 로 설정하면
`https://heegeun84-ai.github.io/roadmate911/` 에서 열립니다.

## 기본값

| 항목 | 값 | 변경 |
|---|---|---|
| 초대코드 | `GILBUT911` | 관리자 ⚙ → 설정 |
| 관리자 PIN | `1911` | 관리자 ⚙ → 설정 |

## 로컬 실행

```bash
python3 -m http.server 8000
# http://localhost:8000
```
