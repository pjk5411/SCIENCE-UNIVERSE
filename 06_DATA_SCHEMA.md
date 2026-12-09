# SCIENCE UNIVERSE — DATA SCHEMA

- **문서명**: `06_DATA_SCHEMA.md`
- **버전**: 1.4
- **문서 상태**: `REVIEWED`
- **작성일**: 2026-12-08
- **최종 수정일**: 2026-12-09
- **프로젝트 소유자**: pjk5411

---

## 1. 목적

이 문서는 SCIENCE UNIVERSE에서 사용하는 과학 지식 데이터의 구조와 작성 규칙을 정의하는 **스키마 정본**이다.

데이터 구조를 통일하여 서로 다른 현상과 개념을 일관된 방식으로 연결하고, HTML 뷰어와 데이터가 독립적으로 작동하도록 하는 것이 목적이다.

`02_MASTER_DESIGN.md` §9는 데이터 구조의 설계 의도만 설명하고, 필드·ID·파일명·폴더 구조·enum의 정본은 이 문서다. 같은 JSON 예시를 두 문서에 중복해 적지 않는다.

`10_PHASE1_DATA_DESIGN.md`는 Phase 1의 설계 과정과 검증 결과를 보존하는 **설계 기록**이며 스키마 정본이 아니다. 두 문서가 어긋나면 이 문서가 우선한다(D-029).

이 문서는 초기 설계안이며 실제 콘텐츠를 작성하면서 검증하고 개선한다.

## 2. 데이터 설계 원칙

1. 데이터와 화면을 분리한다.
2. 모든 항목에 고유 ID를 부여한다.
3. 중복 개념 생성을 방지한다.
4. 관계의 방향과 의미를 명확히 한다.
5. 과학적 근거와 출처를 기록한다.
6. 학습 수준별 콘텐츠를 구분한다.
7. 데이터 구조는 가능한 한 단순하게 시작한다.
8. 변경 이력을 유지한다.
9. 표기(대소문자·구분자)는 §4를 따른다.

## 3. 기본 데이터 유형

데이터는 다음 여섯 유형으로 구성한다.

| `type` 값 | 설명 | ID 접두어 |
| --- | --- | --- |
| `phenomenon` | 자연현상 | `phen-` |
| `concept` | 과학 개념·원리 | `concept-` |
| `activity` | 실험 및 탐구 활동 | `activity-` |
| `curriculum_path` | 교육과정 및 학습 경로 | `path-` |
| `edge` | 항목 사이의 관계 | `edge-` |
| `source` | 과학적 근거와 출처 | `source-` |

**노드와 데이터 유형의 구분**

- 노드는 앞의 네 가지(`phenomenon`, `concept`, `activity`, `curriculum_path`)다.
- `edge`와 `source`는 노드가 아니다. 각각 노드 사이의 관계와 노드의 근거를 표현하는 데이터 유형이다.
- 문서에서 "노드 유형"이라 쓰면 네 가지를, "데이터 유형"이라 쓰면 여섯 가지를 가리킨다.

## 4. ID와 표기 규칙

### 4-1. ID 규칙

- ID는 영문 소문자, 숫자, 하이픈만 쓴다. 밑줄과 대문자를 쓰지 않는다.
- 형식은 `<접두어>-<슬러그>`다. 접두어는 §3의 표를 따른다.
- 파일명은 ID에 `.json`을 붙인다.
- ID는 한 번 생성하면 가급적 변경하지 않는다. 명칭이 바뀌어도 ID는 유지한다.

예시:

- `phen-rainbow`
- `concept-refraction`
- `concept-dispersion`
- `activity-dispersion-observe`
- `path-middle-school-light`
- `source-optics-textbook`

**Edge ID 규칙**: `edge-` + 출발 항목의 접두어를 뗀 이름 + `-` + 도착 항목의 접두어를 뗀 이름.

예: `concept-refraction` → `phen-rainbow`의 관계는 `edge-refraction-rainbow`이다. 같은 두 항목 사이에 관계 유형이 다른 Edge가 둘 이상 필요하면 뒤에 `-2`처럼 일련번호를 붙인다.

### 4-2. 대소문자 규칙

| 대상 | 규칙 | 예 |
| --- | --- | --- |
| `type` 값 | 소문자 스네이크 케이스 | `phenomenon`, `curriculum_path` |
| ID와 파일명 | 소문자 + 하이픈 | `concept-refraction.json` |
| 상태 값 (`review_status`, `scientific_status`) | 대문자 스네이크 케이스 | `REVIEW_PENDING`, `ESTABLISHED` |
| 관계 유형 (`relation_type`) | 대문자 스네이크 케이스 | `EXPLAINS` |
| 개념 분류 (`category`) | 대문자 스네이크 케이스 | `PRINCIPLE` |
| 그 밖의 enum (`direction`, `source_type`, `sequence`, 수준 ID, 영역 ID) | 소문자 | `directed`, `book`, `ordered`, `middle`, `field-wave-em` |

- 한 필드 안에서 대소문자를 섞지 않는다.
- 결정 상태(`APPROVED` 등)와 검수 상태(`DRAFT` 등)는 서로 다른 체계다. 하나의 필드에 섞지 않는다(§13·§14, `00_START_HERE.md` §12).

## 5. 과학 영역 enum (`primary_domain`)

`primary_domain`과 `secondary_domains`는 다음 여섯 값 중에서 쓴다(D-008 `APPROVED`).

| 영역 ID | 영역 이름 |
| --- | --- |
| `matter-microscopic` | 물질과 미시 세계 |
| `force-motion` | 힘·상호작용과 운동 |
| `field-wave-em` | 장·파동과 전자기 |
| `energy-thermal` | 에너지·열과 평형 |
| `life-complex-system` | 생명·정보와 복잡계 |
| `earth-space` | 지구와 우주 |

- 이 여섯 값은 D-008(`APPROVED`, 2026-12-09)로 확정한 분류다. 영역 명칭은 `지구와 우주`로 쓴다('지구·우주와 계'가 아니다).
- `secondary_domains`에도 같은 값을 쓴다. `primary_domain`과 같은 값을 중복해 넣지 않는다.
- `secondary_domains`는 **실제 탐험 모듈에서 다루는 영역에 한해 최대 3개** 지정한다(D-027, 2026-12-09 확정. 상한은 D-032로 2개에서 3개로 완화). 필수 입력이 아니며, 모듈이 다루지 않는 영역은 넣지 않는다. 자동 검증(§17)은 현상의 보조 영역마다 그 영역을 `primary_domain`으로 하는 개념을 모듈이 최소 1개 참조하는지 확인한다.
- 물리적 대상(OBJECT) 노드의 대표 영역 판정 기준(예: 대기 중 물방울을 `earth-space`로 두는 근거)은 아직 확정되지 않았다(§18).
- 지구과학(대기·해양·지권·천체)은 `earth-space`로 둔다. 다만 무지개(대기광학)처럼 `field-wave-em`·`energy-thermal`에 걸치는 현상은 주·보조 영역으로 연결한다.
- 영역은 지식을 가두는 분류가 아니라 탐색 출발점이다. 영역 간 중복·경계 규칙은 계속 검토해 본 문서에 반영한다(`02` §16).
- 자동 검증(§17)은 이 목록에 없는 `primary_domain` 값을 오류로 보고한다.

### 5-1. 교차 원리 레지스트리 (`cross_principles`)

교차 원리는 여러 영역에 걸치는 사고 원리로, **영역 분류와 분리된 독립 필드**다(안건 1 규칙 4, 레지스트리 구조는 D-030). 레지스트리는 별도 파일(예: `pilot/rainbow/cross-principles.json`)에 두고 다음 구조를 쓴다.

```json
{
  "version": "0.2",
  "status": "PROPOSED",
  "note": "항목 목록·개수 미확정",
  "cross_principles": [
    {
      "id": "crosspr-scale-proportion",
      "name": "규모와 비례",
      "definition": "대상의 크기·거리·시간 규모를 비교해 어떤 근사가 성립하는지 판단하는 원리",
      "status": "PROPOSED"
    }
  ]
}
```

| 필드 | 필수 | 의미 |
| --- | --- | --- |
| `id` | ✔ | `crosspr-` 접두어를 쓰는 고유 ID |
| `name` | ✔ | 이름 |
| `definition` | ✔ | 정의 |
| `status` | ✔ | `PROPOSED` 또는 `APPROVED` |

- 교차 원리의 **목록과 개수는 확정되지 않았다.** 무지개·번개·오로라·일식 파일럿과 앞으로 추가할 역학·열·에너지·생명과학 파일럿을 검토한 뒤 공통 원리를 도출한다. 현재 항목은 모두 `PROPOSED`다(D-030).
- 교차 원리 ID를 `primary_domain`·`secondary_domains`에 넣지 않는다. 교차 원리는 영역이 아니다.
- 교차 원리를 개념 노드로도 중복 등록하지 않는다. 개념으로 승격해야 하면 레지스트리에서 빼고 개념 ID로 옮긴다.
- 현상·개념의 `cross_principles`는 이 레지스트리의 ID만 참조한다. 레지스트리에 없는 ID는 검증 오류다.

## 6. Phenomenon 구조

현상 데이터의 콘텐츠 구조는 **`modules` 배열 하나**다. 과거의 `observation` / `core_mechanism` / `deep_dive` 고정 3필드는 폐기했다(D-027, 2026-12-09). 현상 탐험은 현상마다 경로가 다르므로, 모듈의 추가·삭제·순서 변경·분기가 **JSON 수정만으로** 가능해야 한다.

현상 데이터 예시(요약):

```json
{
  "id": "phen-rainbow",
  "type": "phenomenon",
  "title": "무지개",
  "summary": "공기 중 물방울에 햇빛이 굴절·반사·분산되어 색 띠로 보이는 현상",
  "primary_domain": "field-wave-em",
  "secondary_domains": [
    "earth-space"
  ],
  "cross_principles": [
    "crosspr-scale-proportion"
  ],
  "observation_conditions": [
    "태양이 관측자의 등 뒤에 있고 반대태양점이 지평선 위에 있을 때",
    "관측자 앞쪽 공기 중에 물방울이 떠 있을 때(비가 그친 직후, 소나기, 폭포 물보라, 분무기)"
  ],
  "safety_notes": [
    "무지개를 찾을 때 태양을 직접 바라보지 않는다."
  ],
  "start_module_id": "mod-rainbow-observe",
  "modules": [
    {
      "id": "mod-rainbow-observe",
      "type": "observe",
      "principle_tag": "from-phenomenon",
      "order": 10,
      "next_ids": [
        "mod-rainbow-question"
      ],
      "title": "무지개를 관찰하기",
      "learner_prompt": "색은 어떤 순서로 늘어서 있나요? 해는 내 어느 쪽에 있나요?",
      "concept_ids": [
        "concept-atmospheric-water-droplet"
      ],
      "activity_ids": []
    },
    {
      "id": "mod-rainbow-question",
      "type": "question",
      "principle_tag": "from-phenomenon",
      "order": 20,
      "next_ids": [
        "mod-rainbow-sun-position",
        "mod-rainbow-color-order"
      ],
      "title": "궁금한 것 고르기",
      "concept_ids": [],
      "activity_ids": [],
      "next_options": [
        {
          "option_id": "opt-sun",
          "label": "왜 해를 등지고 서야 무지개가 보일까?",
          "target_id": "mod-rainbow-sun-position"
        },
        {
          "option_id": "opt-color",
          "label": "색은 왜 순서대로 늘어설까?",
          "target_id": "mod-rainbow-color-order"
        }
      ]
    }
  ],
  "level_content": {
    "preschool": { "explanation": "", "equation": null, "analogy": null },
    "elementary": { "explanation": "", "equation": null, "analogy": null },
    "middle": { "explanation": "공기 중 물방울에 들어간 햇빛이 굴절·반사·굴절을 거치며 색마다 다른 각도로 나온다.", "equation": null, "analogy": null },
    "high": { "explanation": "", "equation": null, "analogy": null },
    "university": { "explanation": "", "equation": null, "analogy": null },
    "advanced": { "explanation": "", "equation": null, "analogy": null }
  },
  "activity_ids": [],
  "source_ids": [],
  "review_status": "DRAFT"
}
```

### 6-1. 현상 필드

| 필드 | 필수 | 형식 | 의미 |
| --- | --- | --- | --- |
| `id` | ✔ | `phen-` | 현상 ID |
| `type` | ✔ | `phenomenon` | 데이터 유형 |
| `title` | ✔ | 문자열 | 이름 |
| `summary` | ✔ | 문자열 | 한 문장 요약 |
| `primary_domain` | ✔ | 영역 enum | 대표 영역 하나(§5) |
| `secondary_domains` | ✔ | 영역 enum 배열, 최대 3개 | 실제 탐험 모듈이 다루는 보조 영역 |
| `cross_principles` | ✔ | `crosspr-` 배열 | 교차 원리 참조(§5-1). 영역 필드와 분리한다 |
| `observation_conditions` | | 문자열 배열 | 관측이 가능한 조건(시간·위치·날씨·계절 등). **선택** |
| `safety_notes` | | 문자열 배열 | 탐험 시작 전에 보여줄 안전 안내. **선택** |
| `start_module_id` | ✔ | `mod-` | 탐험 시작 모듈 |
| `modules` | ✔ | 모듈 배열(1개 이상) | 탐험 콘텐츠의 유일한 구조 |
| `level_content` | ✔ | 6키 객체 | 수준별 설명(§14) |
| `activity_ids` | ✔ | `activity-` 배열 | 현상 전체에 연결된 활동 |
| `source_ids` | ✔ | `source-` 배열 | 근거 |
| `review_status` | ✔ | 검수 상태 | §13 |
| `notes` | | 문자열 | 작성 메모 |

### 6-2. `observation_conditions`와 `safety_notes`

두 필드는 이름이 비슷해 보이지만 역할이 다르다. **관계·조건을 적는 곳과 위험을 알리는 곳을 섞지 않는다.**

| 필드 | 답하는 질문 | 예 | 화면에서의 쓰임 |
| --- | --- | --- | --- |
| `observation_conditions` | "언제, 어디서, 어떤 상태일 때 이 현상을 볼 수 있는가?" | 태양 고도, 계절, 위도, 날씨, 필요한 장비 | 검색·필터, 관측 가능 시점 안내, 같은 현상을 볼 수 있는 다른 상황 제시 |
| `safety_notes` | "관측·탐험 전에 반드시 조심해야 할 것은 무엇인가?" | 태양 직시 금지, 번개 대피, 레이저 눈 노출 금지, 미끄럼 | 탐험 시작 전 안전 안내 표시, 활동 화면의 경고 |

- 두 필드 모두 **선택**이다. 안전 위험이 없는 현상은 `safety_notes`를 빈 배열로 둔다.
- 초기에는 문자열 배열로 시작한다. 항목이 `{ "text": ..., "applies_to": ... }` 같은 구조화 객체로 확장될 수 있도록, 검증기는 배열 항목의 문자열 여부만 검사하고 스키마는 배열 형을 유지한다. 확장 시 이 절과 스키마를 함께 고친다.
- `observation_conditions`는 **관측 조건**이며, 활동 데이터의 `variables`나 Edge의 `conditions`(관계 적용 조건)와 다른 개념이다.

### 6-3. 모듈(`modules`) 필드

| 필드 | 필수 | 형식 | 의미 |
| --- | --- | --- | --- |
| `id` | ✔ | `mod-` | 현상 안에서 유일한 모듈 ID |
| `type` | ✔ | 6종 enum | 모듈의 역할(§6-4) |
| `principle_tag` | ✔ | 3종 enum | 공통 탐험 원칙(§6-5) |
| `order` | ✔ | 정수 | 표시 기본 순서. **이동에는 쓰지 않는다** |
| `next_ids` | ✔ | `mod-` 배열 | 다음 모듈. 빈 배열이면 종료 |
| `next_options` | | 객체 배열 | 학생 선택지. `option_id`, `label`, `target_id` |
| `title` | | 문자열 | 화면 제목 |
| `learner_prompt` | | 문자열 | 학생에게 보여줄 안내·설명·질문 |
| `concept_ids` | | `concept-` 배열 | 이 모듈이 다루는 개념(참조만) |
| `activity_ids` | | `activity-` 배열 | 이 모듈에서 하는 활동(참조만) |

- `concept_ids`와 `activity_ids`는 **ID 참조만** 한다. 개념 설명을 모듈에 복사하지 않는다.
- 모듈 본문을 담을 별도 `body` 필드를 둘지는 미확정이다(§18). 파일럿은 `learner_prompt`에 설명을 담았다.
- `title`의 필수 여부도 미확정이다. 파일럿은 모든 모듈에 넣었다.

### 6-4. 모듈 유형 6종

| `type` | 역할 | 전형적 내용 |
| --- | --- | --- |
| `observe` | 현상 관찰 | 관찰 포인트, 조건, 첫 질문 |
| `question` | 질문 생성·선택 | 학생이 궁금한 갈래 고르기(분기의 시작) |
| `mechanism` | 원리 이해 | 개념 참조, 메커니즘 설명 |
| `experiment` | 직접 탐구 | 활동 참조, 변수와 측정 |
| `deep_dive` | 심화 | 미시·거시, 수학적 표현, 한계 |
| `extension` | 연결·확장 | 다른 현상·분야·활용 |

### 6-5. 공통 탐험 원칙 태그

`principle_tag`는 `07_CONTENT_STANDARDS.md` §3의 세 원칙과 1:1로 대응한다.

| `principle_tag` | `07` §3 대응 | 권장 모듈 유형 |
| --- | --- | --- |
| `from-phenomenon` | 현상에서 출발하기 | `observe`, `question` |
| `understand-investigate` | 이해하고 탐구하기 | `mechanism`, `experiment` |
| `connect-extend` | 연결하고 확장하기 | `deep_dive`, `extension` |

값 이름은 제안값이며 확정 전이다(§18). 모듈 유형과 태그는 별도 축이다. 같은 `mechanism` 모듈이라도 현상 소개에 쓰면 `from-phenomenon`이 될 수 있다.

### 6-6. 탐험 이동 규칙

```text
현재 = start_module_id
반복:
  현재 모듈을 방문 목록에 추가
  next_options가 있으면: 학생이 고른 option의 target_id로 이동 (선택 없으면 첫 선택지)
  아니고 next_ids가 있으면: next_ids[0]으로 이동
  아니면: 종료
```

- **`order`는 표시용이고, 실제 이동은 `next_ids`·`next_options`가 정한다.** `order`를 모두 뒤집어도 경로는 같아야 한다.
- 분기는 `next_options`, 합류는 여러 모듈의 `next_ids`가 같은 모듈을 가리키는 것으로 표현한다.
- `concept_ids`에 적힌 개념은 그 모듈이 실제로 다루는 개념이어야 한다. 현상의 `secondary_domains`도 이 참조로 근거를 확인한다(§5).
- 분기 대상은 반드시 같은 모듈의 `next_ids` 안에 있어야 한다.

## 7. Concept 구조

개념 데이터 예시:

```json
{
  "id": "concept-refraction",
  "type": "concept",
  "title": "빛의 굴절",
  "definition": "빛이 서로 다른 매질의 경계면을 지날 때 진행 방향이 변하는 현상",
  "category": "PRINCIPLE",
  "primary_domain": "field-wave-em",
  "secondary_domains": [],
  "cross_principles": [],
  "scientific_status": "ESTABLISHED",
  "level_content": {
    "preschool": {
      "explanation": "",
      "equation": null,
      "analogy": null
    },
    "elementary": {
      "explanation": "",
      "equation": null,
      "analogy": {
        "text": "",
        "matched_aspects": [],
        "limits": []
      }
    },
    "middle": {
      "explanation": "",
      "equation": "",
      "analogy": null
    },
    "high": {
      "explanation": "",
      "equation": "",
      "analogy": null
    },
    "university": {
      "explanation": "",
      "equation": "",
      "analogy": null
    },
    "advanced": {
      "explanation": "",
      "equation": "",
      "analogy": null
    }
  },
  "common_misconceptions": [
    {
      "misconception": "빛은 매질이 바뀌어도 같은 속력으로 나아간다.",
      "why_wrong": "빛의 속력은 매질의 굴절률에 따라 달라진다.",
      "correct_explanation": "빛은 굴절률이 큰 매질에서 더 느리게 진행하고, 그 차이가 진행 방향을 바꾼다.",
      "check_question": "물속에서 빛이 느려진다면 빨대는 어떻게 보일까?"
    }
  ],
  "source_ids": [],
  "review_status": "DRAFT"
}
```

### 개념 분류 (`category`) — 7종 확정

`OBJECT`, `CONCEPT`, `PROCESS`, `PRINCIPLE`, `LAW`, `THEORY`, `MODEL` **7종을 확정한다**(D-028 6종 확정, 2026-12-09 → D-032로 `PROCESS` 추가·`PRINCIPLE`·`LAW` 정의 보완, 2026-12-09).

| `category` | 정의 |
| --- | --- |
| `OBJECT` | 관찰·측정·이론적으로 특정할 수 있는 **물리적 실체 또는 대상** |
| `CONCEPT` | **물리량, 성질, 상태** 등 과학적 사고의 대상이 되는 개념 |
| `PROCESS` | 시간에 따라 **물질·에너지·상태·정보가 이동·변환·조절되는 동적 과정**(반응 경로·순환·전달·상태 변화 등) |
| `PRINCIPLE` | **여러 현상과 과정에 공통으로 적용되는 일반적인 작동 원리** |
| `LAW` | 경험적·실험적으로 반복 검증되어 보편적으로 성립하는 **자연의 규칙적 관계, 보존 조건, 또는 방향성 제약** |
| `THEORY` | 여러 현상·원리·법칙을 **통합적으로 설명하는 이론 체계** |
| `MODEL` | 실제 대상을 특정 목적에 맞게 **단순화하거나 이상화한 표현** |

**`PROCESS` 판정 — 3대 필수 조건**

다음 세 조건을 모두 만족하면 `PROCESS`다(D-032).

1. **시간성**: 일어나는 일을 시간의 흐름에 따라 서술할 수 있다.
2. **변환·이동의 실체**: 이동·변환·조절되는 대상(물질·에너지·상태·정보)을 지목할 수 있다.
3. **과정 서술 가능성**: "무엇이 → 어떻게 → 무엇으로" 바뀌는지 문장으로 설명할 수 있다.

- **최소 2단계(입력→출력) 강제 조건은 폐기했다.** 열전도·증발처럼 단일 단계가 연속해 일어나는 이동도 `PROCESS`다. 입력/출력 구분·다단계·순환 구조는 **보조 조건**으로만 쓴다(단계가 여럿이면 `PRECEDES` Edge로 순서를 드러낸다).
- 하나의 단계만 지목한 개념(예: `concept-activation-energy`의 에너지 장벽 높이)은 과정이 아니라 `CONCEPT`다.
- 여러 현상에 공통으로 쓰는 작동 원리인지, 특정 경로의 단계인지가 `PROCESS`와 `PRINCIPLE`을 가르는 실질 기준이다. 경계 사례의 판정은 사람이 검토한다(§18).

**판정 기준**

| 헷갈리는 쌍 | 구별 질문 | 예 |
| --- | --- | --- |
| `OBJECT` vs `CONCEPT` | "특정할 수 있는 실체인가" vs "측정하는 양·성질인가" | 물방울 vs 파장 |
| `CONCEPT` vs `PROCESS` | "값을 가진 양·상태인가" vs "일어나는 일인가" | 열평형 vs 열전도 |
| `PROCESS` vs `PRINCIPLE` | "시간에 따라 무엇이 바뀌는가" vs "여러 현상에 공통으로 작용하는 원리인가" | 명반응 vs 굴절 |
| `CONCEPT` vs `PRINCIPLE` | "값을 가진 양인가" vs "왜 그렇게 되는가" | 굴절률 vs 굴절 |
| `PRINCIPLE` vs `LAW` | "메커니즘 설명인가" vs "검증된 규칙적 관계·보존·방향 제약인가" | 굴절 vs 스넬 법칙 |
| `THEORY` vs `MODEL` | "여러 현상을 통합 설명하는가" vs "목적에 맞게 단순화한 표현인가" | 전자기파 이론 vs 광선 모델 |
| `LAW` vs `MODEL` | "실험적으로 검증된 관계인가" vs "근사적 표현인가" | 스넬 법칙 vs 광선 모델 |

- 현상은 별도 데이터 유형이므로 `category` 값이 아니다. 현상 데이터에 `category`가 있으면 검증 오류다.
- **학문 분야와 `category`를 혼동하지 않는다.** "물리학", "광학", "화학"은 `category`가 아니다.
- 검증기가 확인하는 구조 규칙: `LAW`는 `formula_required`(선택, 생략 시 `true`)가 `false`가 아니면 어떤 수준에든 식(`equation`)이 있어야 하고 `ESTABLISHED`다(D-033: 정의 문구의 키워드로 수식을 면제하지 않고 속성으로 명시한다). `MODEL`은 `STANDARD_MODEL`/`APPROXIMATION`이고 정의에 단순화·이상화 표현이 있다. `THEORY`는 통합 설명 문구와 `ESTABLISHED`/`FRONTIER`다. `PRINCIPLE`·`OBJECT`는 `ESTABLISHED`다. `PROCESS`는 구조 규칙을 두지 않고 3대 필수 조건으로 사람이 판정한다. 의미 판정(예: 굴절률은 `CONCEPT`인가 `PRINCIPLE`인가)은 사람이 검토한다.

### 수식 필수 여부 (`formula_required`) — `LAW` 전용 (D-033)

`LAW`는 식으로 제시되지 않는 방향성·제약 법칙(예: 열역학 제2법칙)을 포함하므로, 수식 제시 여부를 선택 속성으로 명시한다.

| 항목 | 규칙 |
| --- | --- |
| 허용 범위 | `category: "LAW"`인 개념에만 허용한다. 다른 `category`(`OBJECT`·`CONCEPT`·`PROCESS`·`PRINCIPLE`·`THEORY`·`MODEL`)에 이 속성이 있으면 검증 실패다. |
| 타입 | `boolean`. 문자열 `"false"`나 `0`·`1` 같은 값은 검증 실패다. |
| 생략 시 | 기본값 `true`로 본다. Python 검증기는 `obj.get("formula_required", True)`로 처리하며, `default` 선언만으로 값이 자동 삽입된다고 가정하지 않는다. |
| `true`(또는 생략) | 어떤 수준에든 `equation`이 있어야 한다. 없으면 검증 실패다. |
| `false` | 수식이 없어도 통과한다. 방향성·제약 법칙처럼 식 하나로 정리되지 않는 `LAW`에만 검토·승인 후 쓴다. |
| `false` + `equation` 존재 | 오류가 아니라 **검토 알림(warning/info)** 이다. 수식의 존재 여부만으로 법칙의 성격을 판정하지 않는다(예: `concept-second-law`). |

`pilot/schema/phase1.schema.json`(Draft 2020-12)은 `if (category == "LAW")`이면 `formula_required`를 선택 속성으로 허용하고, `else`에서는 `not: { required: ["formula_required"] }`로 비-`LAW` 사용을 스키마 수준에서 막는다. `pilot/validate_pilot.py`·`phase1-universality-pilot/check_domains.py`도 같은 규칙을 직접 검사한다.

### 오개념·비유 필드 규칙

- `common_misconceptions`의 각 항목은 네 요소(`misconception`, `why_wrong`, `correct_explanation`, `check_question`)를 모두 채운다(`07` §7).
- `analogy`는 `text`(비유 문장), `matched_aspects`(비슷한 점), `limits`(비유가 설명하지 못하는 부분)를 가진 객체다(`07` §6). 비유를 쓰지 않는 수준은 `null`로 둔다.
- 비유를 실제 물리적 구조처럼 서술하지 않는다.

## 8. Activity 구조

탐구 활동 예시:

```json
{
  "id": "activity-dispersion-observe",
  "type": "activity",
  "title": "빛의 분산 관찰",
  "purpose": "빛이 여러 색으로 나뉘는 현상을 관찰한다.",
  "question": "빛은 왜 여러 색으로 나뉠까?",
  "phenomenon_ids": [
    "phen-rainbow"
  ],
  "concept_ids": [
    "concept-dispersion"
  ],
  "levels": [
    "elementary",
    "middle"
  ],
  "materials": [],
  "procedure": [],
  "variables": {
    "manipulated": [],
    "controlled": [],
    "measured": []
  },
  "observation_points": [],
  "interpretation": "",
  "scientific_explanation": "",
  "safety_notes": [],
  "source_ids": [],
  "review_status": "DRAFT"
}
```

- 활동은 관련 현상(`phenomenon_ids`)과 관련 개념(`concept_ids`)을 모두 가진다(`02_MASTER_DESIGN.md` §11, `07` §8).
- `variables`는 조작·통제·측정 변수를 나누어 적는다. 변수를 다루지 않는 관찰 활동은 세 배열을 비운다.
- `scientific_explanation`에는 관찰 결과를 설명하는 과학적 근거를 적고, 가능한 경우 `source_ids`로 출처를 연결한다.
- 활동 데이터에는 안전 관련 내용을 포함한다.

## 9. Curriculum Path 구조

교육과정 및 학습 경로 예시:

```json
{
  "id": "path-middle-school-light",
  "type": "curriculum_path",
  "title": "중학교 빛의 성질 학습 경로",
  "target_level": "middle",
  "curriculum_reference": "",
  "node_ids": [
    "concept-reflection",
    "concept-refraction",
    "concept-dispersion"
  ],
  "sequence": "ordered",
  "review_status": "DRAFT"
}
```

- `target_level`은 경로 하나가 대상으로 하는 대표 수준 하나다. 수준이 여러 개인 활동은 `levels`(배열)를 쓴다. 이 차이는 §14의 표에 정리했다.
- `sequence`의 허용값은 `ordered`(순서 있음)와 `free`(순서 없음)다.
- `node_ids`에는 현상·개념·활동 ID를 넣을 수 있다. 개념만 잇는 경로는 `concept_ids`가 아니라 `node_ids`를 쓴다.
- 교육과정의 실제 성취기준과 연결할 때는 공식 자료를 확인하고 `curriculum_reference`와 `source_ids`(필요 시)에 기록한다.

## 10. Edge 구조

관계 데이터 예시(`concept-refraction`이 `phen-rainbow`를 설명한다 = `edge-refraction-rainbow`):

```json
{
  "id": "edge-refraction-rainbow",
  "type": "edge",
  "source_id": "concept-refraction",
  "target_id": "phen-rainbow",
  "relation_type": "EXPLAINS",
  "description": "담당 역할: 입사면·출사면의 굴절이 편향각을 만들고 띠의 위치를 정한다.",
  "conditions": [],
  "source_ids": [],
  "review_status": "DRAFT"
}
```

- 방향은 `source → target`이며 "**source가 target을 [관계]한다**"로 읽는다.
- Edge ID는 `edge-` + 출발 ID의 접두어를 뗀 이름 + `-` + 도착 ID의 접두어를 뗀 이름이다. 위 예시는 `edge-refraction-rainbow`이며, 과거 §10 예시의 `edge-rainbow-refraction`(현상 → 개념)은 방향 규칙에 어긋나므로 고쳤다(C-01).
- `EXPLAINS` Edge에는 그 개념이 현상의 어느 부분을 설명하는지 **담당 역할**을 `description`에 적는다. 여러 개념이 함께 설명하는 현상에서는 역할이 겹치지 않게 나눈다.

### 10-1. 관계 유형 8종

| `relation_type` | 읽는 법 | `direction` | 쓰는 경우 | 쓰지 않는 경우 |
| --- | --- | --- | --- | --- |
| `CAUSES` | source가 target을 일으킨다 | `directed` | 실제 인과관계 | 단순 설명(→ `EXPLAINS`), 교육적 비유(→ `ANALOGY`), 속도·범위 조절(→ `REGULATES`) |
| `COMPOSED_OF` | source가 target으로 구성된다 | `directed` | 전체 → 구성 요소 | 부분 → 전체(방향을 뒤집어 쓰지 않는다) |
| `EXPLAINS` | source가 target을 설명한다 | `directed` | **개념·법칙·이론 → 현상** | 현상 → 개념, **개념 → 개념** |
| `PREREQUISITE` | source가 target의 선수 지식이다 | `directed` | 학습 순서의 실질적 의존 | 단순 연관, 같은 단원이라는 이유 |
| `PRECEDES` | source가 target보다 앞선 단계로 작동한다 | `directed` | **`PROCESS` → `PROCESS`** 자연적 작동 경로의 순서 | 학습 순서(→ `PREREQUISITE`), 인과(→ `CAUSES`), 순환(A→B→A) |
| `REGULATES` | source가 target의 속도·방향·범위를 조절한다 | `directed` | 촉매·억제·되먹임 등 조절 관계 | 일어남 자체를 뜻할 때(→ `CAUSES`) |
| `SHARES_MATH` | 두 항목이 수학적 구조를 공유한다 | `undirected` | 같은 변분·미분 구조 | 인과관계(→ `CAUSES`) |
| `ANALOGY` | 두 항목이 교육적으로 유사하다 | `undirected` | 비유·대조 | 실제 물리적 인과로 오해될 관계 |

**`PRECEDES`의 정의**(D-032)

특정 자연적 작동 경로에서 상류 `PROCESS`가 하류 `PROCESS`보다 앞선 단계로 작동해, 상태 전환이나 산출물이 후속 `PROCESS`로 이어지는 순서 관계다.

- **양 끝점(`source_id`·`target_id`)의 `category`가 모두 `PROCESS`여야 한다.** 하나라도 아니면 검증 오류다.
- `PREREQUISITE`(학습 순서)·`CAUSES`(인과)와 혼용하지 않는다. 자연적 순서인지 학습 순서인지 먼저 구분한다.
- 빛 반응과 캘빈 회로처럼 **동시에 진행**되는 경우, 또는 조건에 따라 갈리는 경우는 `conditions`와 `description`에 명시한다.
- **순환 사이클(A → B → A)을 만들지 않는다.** 순환 경로 자체는 `PROCESS` 노드의 정의(예: 시트르산 회로)에서 설명하고, `PRECEDES`는 그 안의 한 방향 단계만 잇는다.

**`REGULATES`의 정의**(D-032)

발생(`CAUSES`)이 아니라 **속도·방향·범위를 조절·촉매·억제·되먹임**하는 관계다.

- 온도가 증발의 속도를 정하는 경우, 효소가 반응 속도를 높이거나 억제되는 경우처럼 "일어남"과 "빠르기"가 다른 관계에 쓴다.
- **작동 장소는 `OCCURS_IN` Edge를 만들지 않고** 노드 정의·`conditions`·모듈 설명에 유지한다(D-032: 장소 관계는 Edge 유형으로 세우지 않는다).
- **`EXPLAINS`의 세분화(`PARTICIPATES_IN` 등)는 현행 유지**다. 새 관계 유형은 기존 8종으로 표현할 수 없는 사례를 근거와 함께 제안하고 승인을 받은 뒤 추가한다.

### 10-2. 방향·중복 규칙

- `EXPLAINS`는 **`concept → phenomenon` 전용**이다(D-027, 2026-12-09 확정). `concept → concept`(예: 이론 → 원리) 설명 관계는 허용하지 않는다. 필요해지면 새 관계 유형을 제안하고 소유자 승인을 받은 뒤 이 절을 고친다. 검증기는 방향 위반을 오류로 보고한다.
- `SHARES_MATH`·`ANALOGY`는 `undirected`로 저장하고 **역방향 중복을 만들지 않는다.** 같은 두 항목 사이에 같은 유형의 Edge는 하나만 둔다.
- 나머지 여섯 유형(`CAUSES`·`COMPOSED_OF`·`EXPLAINS`·`PREREQUISITE`·`PRECEDES`·`REGULATES`)은 `directed`다.
- `direction` 값은 `relation_type`에서 **시스템이 자동으로 정한다.** 파일에 적어 두었다면 자동 규칙과 같아야 하며, 다르면 검증 오류다. `direction`을 저장하지 않아도 된다.
- **`activity`와 `curriculum_path`는 Edge의 끝점이 될 수 없다.** 이들은 `activity_ids`·`node_ids` 같은 자체 참조 필드를 쓴다.
- 과학적 인과관계가 성립하지 않는다면 `CAUSES`를 만들지 않는다. 설명상 필요하다는 이유만으로 억지 Edge를 만들지 않는다. 예: 광선 모델은 실제로 인과 작용을 하는 대상이 아니므로 다른 개념을 `CAUSES`하는 출발점으로 쓰지 않는다.
- 관계 유형을 새로 추가하려면 기존 8종으로 표현할 수 없는 사례를 근거와 함께 `03_DECISION_LOG.md`에 제안한다(D-027, D-032).

## 11. Source 구조

출처 데이터 예시:

```json
{
  "id": "source-optics-textbook",
  "type": "source",
  "title": "",
  "author": "",
  "institution": "",
  "publisher": "",
  "publication_year": null,
  "doi": "",
  "url": "",
  "source_type": "book",
  "access_date": "",
  "notes": ""
}
```

- `author`(저자)와 `institution`(기관)을 모두 둔다. 저자가 없는 기관 자료는 `institution`만 채운다(`02_MASTER_DESIGN.md` §10-3).
- `doi`와 `url`을 모두 둔다. DOI가 있으면 `doi`에 적고 `url`은 비워도 된다.
- `source_type`의 허용값: `paper`, `book`, `textbook`, `report`, `institution-web`, `curriculum`, `encyclopedia`, `other`.
- 출처는 교과서, 학술 자료, 대학 및 연구기관 자료, 공신력 있는 교육 자료 등을 활용한다.
- 출처를 확인하지 못한 내용은 확정된 사실처럼 쓰지 않는다.

## 12. 공통 메타데이터

모든 데이터에는 다음 공통 정보를 적용하는 방안을 검토한다.

- `id`
- `type`
- `title`
- `review_status`
- `created_at`
- `updated_at`
- `version`

- 초기 구현에서 불필요한 항목은 생략할 수 있다.
- `created_at`·`updated_at`·`version`은 항목 단위로 선택 적용한다. 여러 관계를 `edges/rainbow-edges.json`처럼 한 파일에 묶는 경우에는 파일 최상위에 `updated_at`을 두고 항목마다 넣지 않아도 된다.
- `title`은 모든 데이터 유형에서 같은 이름을 쓴다. 개념의 이름을 `name`으로 따로 두지 않는다.

## 13. 과학적 지위와 검수 상태

과학적 지위(`scientific_status`)와 검수 상태(`review_status`)는 별도로 관리한다(D-014 `APPROVED`).

**과학적 지위**

- `ESTABLISHED`: 확립된 지식
- `STANDARD_MODEL`: 표준적으로 사용하는 모델
- `APPROXIMATION`: 근사 또는 제한된 조건에서 사용하는 설명
- `FRONTIER`: 현재 연구가 진행 중인 영역

**검수 상태**

- `DRAFT`: 작성 중
- `REVIEW_PENDING`: 검수 대기
- `REVIEWED`: 검수 완료

`REVIEWED`는 지정된 검수 절차를 거쳤다는 뜻이며 모든 과학적 논쟁이 종결되었다는 의미는 아니다.

문서 헤더의 `문서 상태`도 `DRAFT`/`REVIEW_PENDING`/`REVIEWED` 세 값을 쓴다. 결정 상태(`APPROVED`/`PROPOSED`/`NEEDS_REVIEW`/`DEFERRED`/`REJECTED`/`SUPERSEDED`)는 `03_DECISION_LOG.md`에서만 쓴다.

## 14. 수준별 콘텐츠

### 14-1. 수준 ID

여섯 수준을 쓴다(D-012 `APPROVED`, 보강안).

6수준은 설명 깊이를 구분하는 데이터 구조이며, 모든 현상에 6수준 콘텐츠를 반드시 제작하지 않는다(필요한 수준부터 순차 제작). 같은 개념을 수준별로 다르게 설명하고, 학습 수준과 실제 나이를 고정해 일치시키지 않는다.

- `preschool`
- `elementary`
- `middle`
- `high`
- `university`
- `advanced`

### 14-2. `level_content` 구조

- `level_content`는 여섯 키를 모두 가진 객체다(6키 구조 확정, D-028). 사용하지 않는 수준도 키를 두고 `explanation`을 빈 문자열로 둔다.
- 모든 수준의 하위 키 집합을 같게 맞춘다: `explanation`(필수, 문자열), `equation`(선택, 문자열 또는 `null`), `analogy`(선택, 객체 또는 `null`).
- `analogy`의 하위 키는 `text`, `matched_aspects`, `limits`다(§7).

### 14-3. "수준"을 표현하는 세 필드

| 위치 | 필드 | 형태 | 의미 |
| --- | --- | --- | --- |
| Concept, Phenomenon | `level_content` | 객체(6키) | 수준별 설명 본문 |
| Activity | `levels` | 배열 | 활동을 적용할 수 있는 수준 목록 |
| Curriculum Path | `target_level` | 문자열 | 경로가 대상으로 하는 대표 수준 하나 |

세 필드의 이름과 형태가 다른 것은 의도된 구분이며, 같은 이름을 다른 형태로 쓰지 않는다.

## 15. 데이터 파일 구성

```text
data/
  manifest.json

  phenomena/
    phen-rainbow.json

  concepts/
    concept-refraction.json
    concept-dispersion.json
    concept-reflection.json

  activities/
    activity-dispersion-observe.json

  curricula/
    path-middle-school-light.json

  edges/
    rainbow-edges.json

  sources/
    sources.json

  content-links/
    (기존 프로젝트·외부 콘텐츠 연결 정보. 스키마는 D-005 후속 검토)
```

저장소 전체 구성은 다음과 같다. 데이터 폴더 밖의 요소를 함께 둔다.

```text
SCIENCE-UNIVERSE/
  index.html
  assets/            (css, js, images, icons)
  data/              (§15의 데이터 폴더)
  docs/
  tools/validation/
```

- `00_START_HERE.md` §8, `02_MASTER_DESIGN.md` §9-3, 이 문서 §15는 같은 폴더 집합을 쓴다: `phenomena/`, `concepts/`, `activities/`, `curricula/`, `edges/`, `sources/`, `content-links/`.
- 별도의 `learning-paths/` 폴더는 두지 않는다. 학습 경로는 `curricula/`에 쓴다. 독립 데이터 유형으로 분리하기로 결정되면 이 절을 먼저 고친다.
- 실제 파일 구조는 구현 단계에서 조정할 수 있다. 조정하면 세 문서를 함께 갱신한다.

## 16. Manifest 구조

Manifest는 전체 데이터 파일을 찾기 위한 경량 인덱스다. 여섯 데이터 유형을 모두 색인한다.

```json
{
  "version": "1.0",
  "phenomena": [
    {
      "id": "phen-rainbow",
      "file": "phenomena/phen-rainbow.json"
    }
  ],
  "concepts": [
    {
      "id": "concept-refraction",
      "file": "concepts/concept-refraction.json"
    }
  ],
  "activities": [],
  "curricula": [],
  "edges": [
    {
      "id": "rainbow-edges",
      "file": "edges/rainbow-edges.json"
    }
  ],
  "sources": [
    {
      "id": "sources",
      "file": "sources/sources.json"
    }
  ]
}
```

- 항목을 한 파일에 묶는 경우(`edges/`, `sources/`)에는 파일 단위 항목으로 색인하고, 그 파일 안의 각 항목은 `id`로 찾는다.
- Manifest에 모든 설명 데이터를 넣지 않는다.

## 17. 자동 검증 규칙

자동 검증 시스템은 다음을 검사한다(D-026 `APPROVED`, D-027~D-033 반영).

- JSON 문법 오류
- 필수 필드 누락
- 중복 ID
- 잘못된 ID 형식(대문자·밑줄·접두어 불일치 포함)
- 존재하지 않는 참조 ID
- 허용되지 않은 `type` 값
- 허용되지 않은 `relation_type`과 `direction` 값
- `direction`과 `relation_type`의 자동 규칙 불일치
- `SHARES_MATH`·`ANALOGY`의 역방향 중복
- **`EXPLAINS`가 `concept → phenomenon`이 아닌 경우(특히 `concept → concept`)**
- 허용되지 않은 `primary_domain`·`secondary_domains` 값, 보조 영역 4개 이상, `primary_domain` 중복
- 현상의 `secondary_domains`가 어떤 탐험 모듈에서도 다뤄지지 않는 경우
- **교차 원리 레지스트리 구조(`id`·`name`·`definition`·`status`) 위반, 영역 필드 혼입, 개념 노드와의 중복 등록**
- **`observation_conditions`·`safety_notes`가 문자열 배열이 아니거나 빈 항목·중복 항목이 있는 경우**
- **Edge `conditions`가 문자열 배열이 아니거나 빈 항목이 있는 경우(출처 ID 배열로 쓰지 않는다)**
- **`PRECEDES`의 양 끝점이 `PROCESS`가 아닌 경우, `PRECEDES`에 순환 사이클이 생기는 경우**
- `modules` 필수 5필드 누락, `start_module_id` 불일치, `next_ids`·`next_options` 대상 오류, 도달 불가능한 모듈, 종료 모듈 없음
- **어떤 모듈·활동·경로·Edge에서도 참조되지 않는 고아 노드**
- 허용되지 않은 수준 ID와 `level_content`의 키 집합 불일치
- `category` 7종 위반, 현상에 `category`가 들어간 경우, `category` 정의에 어긋나는 구조(`LAW`의 식 누락 등)
- **`formula_required`가 `boolean`이 아닌 경우, `LAW`가 아닌 개념에 이 속성이 있는 경우, `LAW`에서 `formula_required`가 `false`가 아닌데 `equation`이 없는 경우**(D-033). `formula_required: false`인데 `equation`이 있으면 실패가 아니라 검토 알림으로 남긴다.
- 잘못된 검수 상태·과학적 지위 값
- 파일 경로 오류

자동 검증은 과학적 설명의 타당성을 보증하지 않는다.

## 18. 미확정 항목

이 문서의 다음 항목은 확정 전이며, `02_MASTER_DESIGN.md` §16과 `03_DECISION_LOG.md`에 연결되어 있다.

| 항목 | 상태 | 관련 결정 |
| --- | --- | --- |
| 6대 영역 간 중복·경계 정리 규칙 (§5) | `NEEDS_REVIEW` | D-008 후속 (6대 영역·`earth-space`는 확정) |
| 물리적 대상(OBJECT) 노드의 대표 영역 판정 기준 (§5) | `NEEDS_REVIEW` | D-027 후속 |
| `PROCESS`·`PRINCIPLE` 경계 판정의 세부 기준 (§7) | `NEEDS_REVIEW` | D-032 후속 (3대 필수 조건까지만 확정) |
| `REGULATES` 예시 범위 — 어떤 조절 관계까지 인정할지 (§10-1) | `NEEDS_REVIEW` | D-032 후속 |
| 교차 원리의 최종 목록·개수 (§5-1) | `PROPOSED` | D-030 (구조만 확정) |
| `title` 필수 여부 (§6-3) | `NEEDS_REVIEW` | D-027 후속 |
| 모듈 본문을 담을 `body` 필드 신설 여부 (§6-3) | `NEEDS_REVIEW` | D-027 후속 |
| `principle_tag` 값 이름 (§6-5) | `NEEDS_REVIEW` | D-011 후속 |
| 쌍무지개·부현상을 별도 현상으로 둘지 (§6) | `NEEDS_REVIEW` | D-027 후속 |
| 교육과정 경로 폴더 이름(`curricula/` vs `paths/`) (§15) | `NEEDS_REVIEW` | D-007 후속 |
| 사용자 화면 모드와 수준 선택 (§14) | `NEEDS_REVIEW` | D-013 |
| 현상의 `scientific_status` 관리 여부 | `NEEDS_REVIEW` | D-012 후속 |
| 근거 등록 범위(초안 단계에서 출처 필수 여부) | `NEEDS_REVIEW` | D-015 후속 |
| `content-links/` 스키마 (§15) | `NEEDS_REVIEW` | D-005 후속 |
| 학습 경로의 독립 데이터 유형 여부 (§15, §9) | `NEEDS_REVIEW` | D-007 후속 |

2026-12-09 확정으로 해소된 항목: 관계 유형·방향 값 집합(§10, D-027), 개념 `category` 목록(§7, D-028), 현상 `modules` 구조와 고정 3필드 폐기(§6, D-027), `EXPLAINS` 방향과 §10 예시 ID(C-01), `observation_conditions`·`safety_notes` 도입(D-027), `PROCESS` category와 `PRECEDES`·`REGULATES` Edge·보조 영역 상한 3개·Edge `conditions` 타입 정정(§5·§7·§10, D-032), `LAW` 수식 필수 여부의 속성화(`formula_required`, §7, D-033).

## 19. 변경 관리

데이터 구조를 변경하려면 다음을 수행한다.

1. 변경 이유 기록
2. 기존 데이터 영향 분석
3. 이전 버전과 비교
4. 변경 제안 작성
5. 승인 후 반영
6. 관련 문서(`02`, `07`, `00` §8) 갱신 및 `08_CHANGELOG.md` 기록

대규모 구조 변경은 데이터 마이그레이션 계획을 포함한다.

---

데이터 구조의 목표는 과학 지식을 단순히 저장하는 것이 아니라, 현상과 개념 사이의 연결을 정확하고 지속적으로 확장할 수 있게 하는 것이다.
