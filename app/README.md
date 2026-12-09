# SCIENCE UNIVERSE MVP 화면

`index.html` + `app/` 는 `pilot/`·`phase1-universality-pilot/` 의 JSON 만 읽어 만든 정적 화면이다.
데이터 파일은 읽기 전용이며, 화면 코드는 JSON 에 없는 설명·노드·수치를 만들지 않는다.

## 실행

저장소 루트에서:

```bash
python3 -m http.server 8000
# http://localhost:8000/
```

`index.html` 을 파일로 직접 열면(`file://`) 브라우저가 JSON 을 읽지 못한다. 화면은 이 경우
실행 안내를 대신 보여 준다.

GitHub Pages: `main` 브랜치 루트(`/`) 배포 → <https://pjk5411.github.io/SCIENCE-UNIVERSE/>

## 파일

| 파일 | 역할 |
| --- | --- |
| `app/manifest.json` | 화면이 읽는 데이터 파일 목록(`base` 기준 상대 경로) |
| `app/loader.js` | 파일 병합 로딩, ID 색인, 중복·참조 검사, 오류 진단 |
| `app/main.js` | 홈·탐험 화면, 모듈 이동 엔진, 관계망, 개념 드로어, 활동 모달, SVG/노드 지도 |
| `app/styles.css` | 코스믹 글래스 다크 UI |

## manifest 규칙

- `file` 경로는 `base`(저장소 루트) 기준이다.
- `concepts` 항목의 `scope: "reference"` 는 MVP 현상이 직접 쓰지 않고, 분야를 넘는 Edge 의
  끝점을 해석하기 위해 읽기 전용으로 싣는 개념이다(`phase1-universality-pilot/mechanics/concepts/*`).
- 현상(`phenomena`)에 넣은 것만 홈에 나타난다. MVP 는 `phen-rainbow`, `phen-cellular-respiration` 2개다.

## 검증

```bash
python3 tools/validation/verify_app.py      # 경로·참조·HTTP 200·보호 대상 무변경

LD_LIBRARY_PATH=/workspace/libs/usr/lib/x86_64-linux-gnu \
PLAYWRIGHT_BROWSERS_PATH=/workspace/pw-browsers \
python3 tools/validation/verify_browser.py  # 390×844 모바일·1280×900 데스크톱 화면
```

기존 데이터 검증기(`pilot/validate_pilot.py`, `pilot/negative_tests.py`,
`phase1-universality-pilot/check_domains.py`)는 그대로 통과해야 한다. 화면 작업은 그 파일들을
수정하지 않는다.

## 화면 규칙 요약

- 홈: 검색(현상 제목·요약·조건·개념), 6대 영역 칩, 지식 연결 지도(영역 6 + 현상 2, 현상 탭 시 개념 펼침),
  현상 카드. 현상이 없는 영역은 `준비 중 (빈 영역)` 으로 표시하고 없는 노드를 만들지 않는다.
- 탐험: 수준 탭(초등·중학·고등·대학 + 유아/심화), 개요 카드, 모듈 이동(`start_module_id` →
  `next_options`/`next_ids`), 방문 경로 빵부스러기(선형 % 없음), 개념 칩(7종 색), 활동 모달,
  관계망(직접 연결 우선 + 전체 보기, 방향/무방향 구분).
- 개념 드로어: 정의·분류·검수/과학적 지위·수준별 설명(식 포함)·오개념·비유·출처. 데이터가 없으면
  해당 섹션을 숨기고, 빈 수준은 안내 문구만 보여 준다.
