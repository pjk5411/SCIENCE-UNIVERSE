# SCIENCE UNIVERSE — DATA SCHEMA

- **문서명**: `06_DATA_SCHEMA.md`
- **버전**: 1.1
- **문서 상태**: `REVIEW_PENDING`
- **작성일**: 2026-12-08
- **최종 수정일**: 2026-12-09
- **프로젝트 소유자**: pjk5411

---

## 1. 목적

이 문서는 SCIENCE UNIVERSE에서 사용하는 과학 지식 데이터의 구조와 작성 규칙을 정의하는 **스키마 정본**이다.

데이터 구조를 통일하여 서로 다른 현상과 개념을 일관된 방식으로 연결하고, HTML 뷰어와 데이터가 독립적으로 작동하도록 하는 것이 목적이다.

`02_MASTER_DESIGN.md` §9는 데이터 구조의 설계 의도만 설명하고, 필드·ID·파일명·폴더 구조·enum의 정본은 이 문서다. 같은 JSON 예시를 두 문서에 중복해 적지 않는다.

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

예: `phen-rainbow` → `concept-refraction`의 관계는 `edge-rainbow-refraction`이다. 같은 두 항목 사이에 관계 유형이 다른 Edge가 둘 이상 필요하면 뒤에 `-2`처럼 일련번호를 붙인다.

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
- 보조 영역을 지정하는 기준(예: 물방울은 왜 `matter-microscopic`인가)은 아직 확정되지 않았다(`02` §16). 기준을 세우지 못한 항목은 `secondary_domains`를 비운다.
- 지구과학(대기·해양·지권·천체)은 `earth-space`로 둔다. 다만 무지개(대기광학)처럼 `field-wave-em`·`energy-thermal`에 걸치는 현상은 주·보조 영역으로 연결한다.
- 영역은 지식을 가두는 분류가 아니라 탐색 출발점이다. 영역 간 중복·경계 규칙은 계속 검토해 본 문서에 반영한다(`02` §16).
- 자동 검증(§17)은 이 목록에 없는 `primary_domain` 값을 오류로 보고한다.

## 6. Phenomenon 구조

현상 데이터 예시:

```json
{
  "id": "phen-rainbow",
  "type": "phenomenon",
  "title": "무지개",
  "summary": "비가 온 뒤 하늘에 여러 색의 띠가 나타나는 자연현상",
  "primary_domain": "field-wave-em",
  "secondary_domains": [
    "matter-microscopic",
    "energy-thermal"
  ],
  "observation": {
    "observable": [
      "태양 반대편 하늘에 여러 색이 늘어선 띠가 보인다",
      "무지개의 바깥쪽은 붉고 안쪽은 보라에 가깝다"
    ],
    "conditions": [
      "비가 그친 뒤 공기 중에 물방울이 남아 있을 때",
      "태양이 관찰자의 뒤쪽에 있을 때"
    ]
  },
  "questions": [
    "무지개는 왜 여러 색으로 보일까?",
    "태양과 관찰자의 위치는 어떤 관계일까?"
  ],
  "core_mechanism": {
    "explanation": "물방울에 들어간 빛이 굴절·반사·분산을 거치면서 색깔별로 다른 각도로 나온다.",
    "concept_ids": [
      "concept-refraction",
      "concept-dispersion",
      "concept-reflection"
    ]
  },
  "deep_dive": {
    "microscopic": "물 분자의 전자 분극이 파장에 따라 다른 굴절률을 만든다.",
    "macroscopic": "관찰자마다 보이는 무지개의 위치가 다르고, 쌍무지개에서는 색 순서가 뒤집힌다.",
    "limits": "설명은 구형 물방울과 기하광학 근사를 전제로 한다."
  },
  "activity_ids": [],
  "level_content": {},
  "source_ids": [],
  "review_status": "DRAFT",
  "notes": ""
}
```

`07_CONTENT_STANDARDS.md` §3의 단계와 필드의 대응은 다음과 같다. **D-011 수정안 확정으로 이 3필드 고정 구조는 모듈 배열 구조로 개편할 대상이다**(Phase 1). 아래 대응은 개편 전까지의 잠정 매핑이다.

| `07` §3 단계 | 필드 |
| --- | --- |
| 현상 관찰 | `observation`(관찰 내용·조건), `questions` |
| 핵심 메커니즘 | `core_mechanism` |
| 심층 확장 | `deep_dive`, `level_content`의 고등·대학·심화 항목 |

- `mechanisms`처럼 개념 목록을 자유 문자열로 따로 적는 필드는 두지 않는다. 개념은 반드시 `concept_ids`로 참조한다. 서술형 요약이 필요하면 `core_mechanism.explanation`을 쓴다.
- **탐험 모듈 구조(D-011 `APPROVED` 후속)**: 현상 탐험은 현상별 맞춤 경로를 쓰므로, 개편 후에는 `observation` / `core_mechanism` / `deep_dive` 고정 필드 대신 모듈 배열을 둔다. 각 모듈은 `type`, `principle_tag`(현상에서 출발하기·이해하고 탐구하기·연결하고 확장하기), `order`, `next_ids`를 갖고, JSON만으로 모듈 추가·삭제·순서 변경·분기가 가능해야 한다. 스키마 확정은 Phase 1이다.
- `level_content`가 빈 객체(`{}`)인 것은 해당 현상에 자체 수준별 서술을 아직 두지 않았다는 뜻이다. 채울 때는 §14의 6키 구조를 쓴다.
- 위 예시의 과학적 내용과 영역 배정은 구조 설명용이며 별도로 검토한다.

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

### 개념 분류 후보 (`category`)

- `OBJECT`: 과학적 대상
- `CONCEPT`: 개념
- `PRINCIPLE`: 원리
- `LAW`: 법칙
- `THEORY`: 이론
- `MODEL`: 모델

현상은 별도 데이터 유형이므로 `category` 값이 아니다. 최종 분류 체계는 Phase 1에서 확정한다.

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

관계 데이터 예시:

```json
{
  "id": "edge-rainbow-refraction",
  "type": "edge",
  "source_id": "phen-rainbow",
  "target_id": "concept-refraction",
  "relation_type": "EXPLAINS",
  "direction": "directed",
  "description": "빛의 굴절은 무지개가 형성되는 과정의 핵심 메커니즘 중 하나다.",
  "conditions": [],
  "source_ids": [],
  "review_status": "DRAFT"
}
```

### 관계 유형 후보 (`relation_type`)

| 관계 | 의미 | 방향 |
| --- | --- | --- |
| `CAUSES` | 원인과 결과 | `directed` |
| `COMPOSED_OF` | 구성 요소 | `directed` |
| `EXPLAINS` | 현상이나 개념을 설명 | `directed` |
| `PREREQUISITE` | 학습 선행 관계 | `directed` |
| `SHARES_MATH` | 수학적 구조 공유 | `undirected` |
| `ANALOGY` | 교육적 비유 또는 유사성 | `undirected` |

- `direction`의 허용값은 `directed`와 `undirected`다. 양방향이 같은 의미인 관계는 `undirected`로 기록하고 한 번만 만든다.
- 관계 유형은 서로 다른 의미를 혼동하지 않도록 관리한다.
- 특히 `ANALOGY`는 실제 물리적 인과관계를 의미하지 않는다.
- 관계 유형의 값 집합과 방향 규칙은 Phase 1에서 확정한다. 새 값이 필요하면 `03_DECISION_LOG.md`에 제안으로 기록한다.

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

- `level_content`는 여섯 키를 모두 가진 객체다. 사용하지 않는 수준도 키를 두고 `explanation`을 빈 문자열로 둔다.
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

자동 검증 시스템은 다음을 검사한다(D-026 `APPROVED`).

- JSON 문법 오류
- 필수 필드 누락
- 중복 ID
- 잘못된 ID 형식(대문자·밑줄·접두어 불일치 포함)
- 존재하지 않는 참조 ID
- 허용되지 않은 `type` 값
- 허용되지 않은 `relation_type`과 `direction` 값
- 허용되지 않은 `primary_domain`·`secondary_domains` 값
- 허용되지 않은 수준 ID와 `level_content`의 키 집합 불일치
- 잘못된 검수 상태·과학적 지위 값
- 파일 경로 오류

자동 검증은 과학적 설명의 타당성을 보증하지 않는다.

## 18. 미확정 항목

이 문서의 다음 항목은 확정 전이며, `02_MASTER_DESIGN.md` §16과 `03_DECISION_LOG.md`에 연결되어 있다.

| 항목 | 상태 | 관련 결정 |
| --- | --- | --- |
| 6대 영역 간 중복·경계 정리 규칙 (§5) | `NEEDS_REVIEW` | D-008 후속 (6대 영역·`earth-space`는 확정) |
| 관계 유형·방향 값 집합 (§10) | `NEEDS_REVIEW` | D-007 후속 (구조는 `APPROVED`) |
| 개념 분류 `category` 목록 (§7) | `NEEDS_REVIEW` | D-007 후속 |
| 탐험 모듈 구조와 현상 필드 (§6) | `NEEDS_REVIEW` | D-011 후속 (원칙은 `APPROVED`) |
| 6수준 `level_content` 세부 필드 (§14) | `NEEDS_REVIEW` | D-012 후속 (6키 구조는 `APPROVED`) |
| 사용자 화면 모드와 수준 선택 (§14) | `NEEDS_REVIEW` | D-013 (③ 유력 후보) |
| `content-links/` 스키마 (§15) | `NEEDS_REVIEW` | D-005 후속 |
| 학습 경로 독립 유형 여부 (§15, §9) | `NEEDS_REVIEW` | D-007 후속 |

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
