# SCIENCE UNIVERSE — PHASE 1 통합 데이터 설계

- **문서명**: `10_PHASE1_DATA_DESIGN.md`
- **버전**: 0.2
- **문서 상태**: `REVIEW_PENDING` (설계 기록 자체의 검수 상태. 기록된 결정 D-027~D-030은 소유자 승인으로 `APPROVED`다)
- **작성일**: 2026-12-09
- **작성자**: 피클(Pickle)
- **프로젝트 소유자**: pjk5411
- **근거**: 소유자가 2026-12-09 제시·확정한 Phase 1 안건 1~4 확정안, 그리고 같은 날의 최종 작업 지시(통합 설계 문서·무지개 파일럿·5대 자동 검증·과학적 정확성 검토)
- **대상 데이터**: `pilot/rainbow/`(무지개), `pilot/reusability/`(번개·오로라·일식·소리·자석)

> **이 문서의 지위 (2026-12-09 갱신)**
> 이 문서는 Phase 1의 **설계 과정과 검증 결과를 보존하는 설계 기록**이다. **스키마 정본은 `06_DATA_SCHEMA.md`(v1.2)**이며, 필드·ID·enum·검증 규칙이 어긋나면 `06`이 우선한다(D-029). 확정 규칙은 `06` v1.2와 `03_DECISION_LOG.md`(D-027~D-030)로 흡수했다. 이 문서는 "왜 그렇게 정했는가"와 파일럿 검증 이력을 남기는 역할을 한다.
>
> 아래 본문 중 §2·§8의 "기존 `00`~`09`를 수정하지 않았다"는 서술과 §11 충돌표의 '처리' 열은 **작성 시점(승인 전)의 기록**이다. 이후 반영 결과는 §11의 갱신 표시와 §12·§13, `pilot/reports/`를 따른다. `00`·`05`의 기준 문서 10종 목록은 그대로 유지하며, 이 문서는 그 10종에 포함하지 않는다.
>
> 표기: **[확정]** = 소유자가 확정한 규칙, **[제안]** = 이번 파일럿에서 제안한 값·운용 방식(승인 전), **[미결정]** = 아직 정하지 않은 항목.

---

## 1. 목적과 범위

### 1-1. 목적

하나의 현상(무지개)을 위한 임시 구조가 아니라, **과학 유니버스 전체(유아·초등·중등·고등·대학·심화)의 공통 데이터 구조**를 정의하고, 그 구조가 전혀 다른 현상에도 그대로 적용되는지 검증한다.

### 1-2. 이번 단계의 범위

- 포함: 안건 1~4 확정 규칙의 통합 정리, JSON Schema 초안, 무지개 파일럿 데이터, 5대 자동 검증, 과학적 정확성 검토, 타 현상 재사용성 스모크 테스트, 미결정·충돌 리포트.
- 제외: 기존 `00`~`09` 수정, 전체 시스템 구조 변경, 콘텐츠 일괄 생성, 화면(UI) 구현, 정식 스키마 확정.

### 1-3. 설계 원칙 (소유자 지시 6항)

1. 데이터 구조는 초등·중등·고등·대학 및 그 이상의 전문 지식까지 확장 가능해야 한다. **[확정]**
2. 과학적 정확성은 학습 수준과 무관하게 유지한다. **[확정]**
3. 학습자에게 제공되는 설명과 탐구 경로는 수준에 따라 달라질 수 있어야 한다. **[확정]**
4. 교육과정 연계 정보는 과학 개념 자체와 분리해 관리한다. **[확정]**
5. 특정 학교급 교육과정에 없는 개념(페르마의 원리, 양자전기역학, 파동 방정식 등)도 등록할 수 있어야 한다. **[확정]**
6. 개념의 난이도와 교육과정상 위치를 같은 기준으로 취급하지 않는다. **[확정]**

이 원칙에 따라 이 설계에는 **"중1"에 해당하는 필드나 기본값이 없다.** `level_content`의 6수준은 설명 깊이를 고르는 축이고, `curriculum_path`는 별도 데이터 유형이며, 둘은 서로를 제약하지 않는다.

---

## 2. 데이터 유형과 ID (기존 규칙 유지)

| `type` | 의미 | 접두어 | 노드 여부 |
| --- | --- | --- | --- |
| `phenomenon` | 자연현상 | `phen-` | 노드 |
| `concept` | 개념·원리·법칙·이론·모델·대상 | `concept-` | 노드 |
| `activity` | 탐구 활동 | `activity-` | 노드 |
| `curriculum_path` | 교육과정 경로 | `path-` | 노드 |
| `edge` | 노드 사이의 관계 | `edge-` | 노드 아님 |
| `source` | 근거·출처 | `source-` | 노드 아님 |

- ID는 소문자·숫자·하이픈만 쓴다(기존 `06` §4). **[확정]**
- Edge ID는 `edge-` + 출발 ID의 접두어를 뗀 이름 + `-` + 도착 ID의 접두어를 뗀 이름이다. **[확정]** 방향 규칙(§4)과 함께 쓰면 ID만 보고도 관계의 주체와 대상이 드러난다.
  - 예: `concept-refraction` → `phen-rainbow` = `edge-refraction-rainbow`
  - 기존 `06` §10의 예시 ID `edge-rainbow-refraction`은 방향 표기와 어긋난다(§11 충돌 C-01). 2026-12-09 확정으로 `06` 예시를 `edge-refraction-rainbow`로 고쳤다.
- 모듈 ID는 `mod-`, 분기 선택지는 `opt-` 접두어를 쓴다. **[제안]** (모듈은 데이터 유형이 아니라 현상 내부 요소이므로 별도 접두어가 필요하다.)
- 교차 원리 ID는 `crosspr-`를 쓴다. **[제안 · 미결정]** (§10-1)

---

## 3. 안건 1 — 6대 영역과 분류 규칙

### 3-1. 확정 규칙

1. 모든 개념 노드는 **핵심 과학 원리를 기준으로 대표 영역(`primary_domain`)을 하나만** 지정한다. **[확정]**
2. 보조 영역(`secondary_domains`)은 **실제 탐험 모듈에서 다루는 영역에 한해 최대 2개**까지 지정한다. 필수 입력이 아니다. **[확정]**
3. 영역 간 **중복 소속은 허용하지 않으며**, 다른 영역과의 연결은 Edge로 표현한다. **[확정]**
4. 교차 원리(`cross_principles`)는 영역 분류와 **분리된 독립 필드**로 관리한다. **[확정]**
5. 교차 원리는 가능한 한 **기존 원리 노드의 ID를 참조**한다. **[확정]**
6. 대표 영역 판정이 모호한 경우 **실제 학습 목표와 핵심 설명 원리**를 기준으로 결정한다. **[확정]**

### 3-2. 6대 영역 enum

| 영역 ID | 영역 | 주요 내용 |
| --- | --- | --- |
| `matter-microscopic` | 물질과 미시 세계 | 원자, 분자, 물질, 화학 반응, 입자 |
| `force-motion` | 힘·상호작용과 운동 | 힘, 운동, 중력, 충돌, 역학 |
| `field-wave-em` | 장·파동과 전자기 | 전기, 자기, 빛, 소리, 파동 |
| `energy-thermal` | 에너지·열과 평형 | 에너지 전환, 열, 온도, 평형 |
| `life-complex-system` | 생명·정보와 복잡계 | 생명 현상, 유전, 정보, 생태계, 복잡계 |
| `earth-space` | 지구와 우주 | 대기, 해양, 지권, 천체 |

### 3-3. 운용 규칙과 판정 절차

**[확정]** 규칙을 실제 데이터에 적용할 때의 절차다.

1. 그 노드가 **설명하는 핵심 원리**가 어느 영역인지 먼저 묻는다. (장소가 아니라 원리)
2. 그 원리를 실제 **탐험 모듈이 다루는가**를 확인해 보조 영역 후보를 고른다. 탐험하지 않는 영역은 넣지 않는다.
3. 보조 영역은 2개를 넘기지 않는다. 3개가 후보라면 2개를 고르고 나머지는 Edge로 잇는다.
4. 교차 원리는 영역이 아니므로 `cross_principles`에만 쓴다. 영역 필드에 교차 원리 ID를 넣지 않는다.

**탐험 모듈 기준을 자동 검증하는 방법 [제안]**: 현상의 `secondary_domains`에 든 영역마다, 그 현상의 모듈이 참조하는 개념 중 `primary_domain`이 그 영역인 개념이 **최소 1개** 있어야 한다(`validate_pilot.py` 검사 ①). 무지개는 대기 중 물방울 `concept-atmospheric-water-droplet`(earth-space)을 `mod-rainbow-observe`에서 참조해 이 조건을 만족한다.

### 3-4. 경계 사례 판정 (무지개)

| 항목 | primary | secondary | 판정 근거 |
| --- | --- | --- | --- |
| `phen-rainbow` (현상) | `field-wave-em` | `earth-space` | 띠를 만드는 원리는 빛의 굴절·분산이고, 하늘·물방울·태양 위치라는 대기 조건은 관찰 모듈에서 다룬다. |
| `concept-water-droplet` (대상) | `matter-microscopic` | — | 물방울은 물질(분자 집합)로 특정되는 실체다. 대기 조건은 현상 쪽에서 다룬다. |
| `concept-refractive-index` (개념) | `field-wave-em` | `matter-microscopic` | 굴절률은 빛의 전파 성질이지만, 그 값은 물질의 전자 분극 응답에서 나온다(심화 모듈에서 다룸). |
| `concept-prism` (대상) | `field-wave-em` | — | 프리즘은 광학 소자이며, 파일럿에서 다루는 역할은 분산이다. |

### 3-5. [미결정] 대상(OBJECT) 노드의 영역 판정

"핵심 과학 원리 기준"은 원리·법칙에는 잘 맞지만 **물리적 대상(Object)**에는 적용이 모호하다. 예: 물방울은 `matter-microscopic`(물질)인가, `field-wave-em`(광학 소자 역할)인가? 파일럿은 "그 대상이 무엇으로 특정되는가"를 기준으로 물질 영역을 택했으나, 규칙 6의 문구만으로는 판정이 갈린다. 대안은 (a) 대상은 소재 기준, 원리·법칙은 원리 기준으로 이원화, (b) 대상도 "그 대상이 등장하는 설명의 중심 영역" 기준. **소유자 결정 필요.**

---

## 4. 안건 2 — Edge 6종과 방향 규칙

### 4-1. 확정 규칙

1. 관계 유형은 `CAUSES`, `COMPOSED_OF`, `EXPLAINS`, `PREREQUISITE`, `SHARES_MATH`, `ANALOGY` **6종으로 시작**한다. **[확정]**
2. 기본 방향은 `source → target`이며, 관계 문장은 **"source가 target을 [관계]한다"**로 읽는다. **[확정]**
3. `SHARES_MATH`와 `ANALOGY`는 **무방향(undirected)**으로 저장하며 **역방향 중복 생성을 금지**한다. **[확정]**
4. 나머지 4종은 **방향(directed)**으로 저장한다. **[확정]**
5. `CAUSES`는 실제 인과관계, `EXPLAINS`는 과학적 설명 관계로 구별한다. **[확정]**
6. `PREREQUISITE`는 후속 개념의 이해에 필요한 **실질적인 선수 지식**에 한해 설정한다. **[확정]**
7. `activity`와 `curriculum_path`는 **기존 자체 참조 필드(`activity_ids`, `node_ids`)를 사용하고 별도 Edge를 만들지 않는다.** **[확정]**
8. 새로운 관계 유형은 기존 6종으로 표현할 수 없는 사례가 확인될 때만 추가 제안한다. **[확정]**
9. 관계 유형에 따른 `direction` 값은 **시스템이 자동 결정**한다. **[확정]**

### 4-2. 관계 유형 표

| `relation_type` | 읽는 법 | `direction` | 쓰는 경우 | 쓰지 않는 경우 |
| --- | --- | --- | --- | --- |
| `CAUSES` | source가 target을 일으킨다 | `directed` | 실제 인과(파장 변화 → 굴절률 변화) | 단순 설명(→ `EXPLAINS`), 교육적 비유(→ `ANALOGY`) |
| `COMPOSED_OF` | source가 target으로 구성된다 | `directed` | 전체 → 구성 요소(물방울 속 경로 → 굴절) | 부분 → 전체(방향을 뒤집어 쓰지 않는다) |
| `EXPLAINS` | source가 target을 설명한다 | `directed` | 개념·법칙·이론 → 현상 | 현상 → 개념(방향 위반, C-01) |
| `PREREQUISITE` | source가 target의 선수 지식이다 | `directed` | 학습 순서의 실질적 의존(파장 → 분산) | 단순 연관, 같은 단원이라는 이유 |
| `SHARES_MATH` | 두 항목이 수학적 구조를 공유한다 | `undirected` | 스넬 법칙 ↔ 페르마 원리 | 인과관계(→ `CAUSES`) |
| `ANALOGY` | 두 항목이 교육적으로 유사하다 | `undirected` | 프리즘 ↔ 물방울(비유·대조) | 실제 물리적 인과로 오해될 관계 |

### 4-3. `direction`은 저장하지 않고 계산한다 [제안]

규칙 9에 따라 `direction`은 `relation_type`에서 자동으로 정해진다. 따라서 파일에 `direction`을 중복 저장하지 않고 검증기가 계산해 표시한다. 파일에 값이 있으면 자동 규칙과 일치해야 한다(불일치는 오류). 이렇게 하면 같은 파일에 서로 다른 `direction`이 섞이는 사고를 막을 수 있다.

### 4-4. EXPLAINS의 범위 [미결정]

파일럿 검증기는 `EXPLAINS`를 **`concept → phenomenon`으로 제한**했다(소유자 지시 "EXPLAINS 방향 `concept -> phen` 준수"). 그러나 "이론이 원리를 설명한다", "법칙이 개념을 설명한다" 같은 concept → concept 설명 관계가 필요해질 수 있다. 이 경우 `EXPLAINS`를 concept 사이에도 허용할지, 아니면 `THEORY → PRINCIPLE`용 관계를 따로 둘지 정해야 한다. **현재는 파일럿 범위에서 concept → phenomenon만 허용한다.**

### 4-5. 무지개 파일럿 Edge 목록 (최종 8건)

2026-12-09 최종 결정으로 5건을 삭제하고 1건을 추가했다.

| Edge ID | source → target | 유형 | 의미·담당 역할 | 상태 |
| --- | --- | --- | --- | --- |
| `edge-refraction-rainbow` | 굴절 → 무지개 | `EXPLAINS` | 입사·출사 굴절이 편향각을 만들고 띠의 위치를 정한다 | 유지(역할 명시) |
| `edge-reflection-rainbow` | 반사 → 무지개 | `EXPLAINS` | 물방울 뒷면의 **부분 반사**가 빛을 관측자 쪽으로 되돌리고 차수(1회·2회)를 정한다 | **추가** |
| `edge-dispersion-rainbow` | 분산 → 무지개 | `EXPLAINS` | 굴절률의 파장 의존이 색 띠와 순서를 만든다 | 유지(역할 명시) |
| `edge-wave-theory-rainbow` | 전자기파 이론 → 무지개 | `EXPLAINS` | 과잉무지개의 간섭 무늬를 설명. 띠 폭을 단순 회절로 환원하지 않는다 | 유지(범위 축소) |
| `edge-wavelength-dispersion` | 파장 → 분산 | `PREREQUISITE` | 분산 이해에 파장 개념이 선수 | 유지 |
| `edge-snell-law-fermat-principle` | 스넬 법칙 ↔ 페르마 원리 | `SHARES_MATH` | 같은 변분 구조 | 유지 |
| `edge-prism-water-droplet` | 프리즘 ↔ 물방울 | `ANALOGY` | 둘 다 색을 나누지만 방식이 다르다 | 유지 |
| `edge-reflection-total-internal-reflection` | 반사 ↔ 전반사 | `ANALOGY` | 둘 다 되돌아오지만 조건이 다르다(부분 반사 vs 임계각) | 유지 |

삭제(5건): `edge-droplet-ray-path-angular-radius`, `edge-droplet-ray-path-refraction`, `edge-droplet-ray-path-reflection`, `edge-refraction-droplet-ray-path`(모두 은퇴 노드 `concept-droplet-ray-path`의 연결), `edge-wavelength-refractive-index`(단순 `CAUSES` 보류).

- `concept-angular-radius`는 삭제된 `CAUSES` Edge를 대체하는 억지 Edge를 만들지 않았다. 편향각 극값과 기하 조건이 관측 각도를 정한다는 설명은 `mod-rainbow-droplet-path`·`mod-rainbow-angle-measure`의 `learner_prompt`에 있다(미결정).
- `edge-wavelength-refractive-index`의 원문 정의는 `pilot/reports/04_open_issues_and_proposals.md`에 보존하고, 내용은 `concept-dispersion`에 흡수했다. `DEPENDS_ON`은 도입하지 않았다.

재사용성 데이터의 Edge 9건은 `pilot/reusability/edges/reusability-edges.json`에 있으며, 같은 6종·같은 방향 규칙으로 검증를 통과했다. 특히 `edge-reflection-echo`는 무지개 폴더의 `concept-reflection`을 소리 현상에서 재사용한 사례다.

---

## 5. 안건 3 — Concept `category` 6종

### 5-1. 확정 규칙

1. `OBJECT`, `CONCEPT`, `PRINCIPLE`, `LAW`, `THEORY`, `MODEL` **6종을 유지**한다. **[확정]**
2. `OBJECT`: 관찰·측정·이론적으로 특정할 수 있는 **물리적 실체 또는 대상**. **[확정]**
3. `CONCEPT`: **물리량, 성질, 상태** 등 과학적 사고의 대상이 되는 개념. **[확정]**
4. `PRINCIPLE`: 자연현상의 **작동 메커니즘이나 설명 원리**. **[확정]**
5. `LAW`: **실험적으로 검증된 규칙적 관계**. **[확정]**
6. `THEORY`: 여러 현상·원리·법칙을 **통합적으로 설명하는 이론 체계**. **[확정]**
7. `MODEL`: 실제 대상을 특정 목적에 맞게 **단순화하거나 이상화한 표현**. **[확정]**
8. 무지개 같은 자연현상은 `category`에 넣지 않고 `phenomenon`으로 별도 관리한다. **[확정]**
9. **학문 분야와 `category`를 혼동하지 않는다.** (예: "물리학", "광학", "화학"은 category가 아니다.) **[확정]**

### 5-2. 구별 기준표

| 헷갈리는 쌍 | 구별 질문 | 예 |
| --- | --- | --- |
| `OBJECT` vs `CONCEPT` | "만질 수 있는가/특정할 수 있는가" vs "측정하는 양·성질인가" | 물방울 vs 파장 |
| `CONCEPT` vs `PRINCIPLE` | "값을 가진 양인가" vs "왜 그렇게 되는가" | 굴절률 vs 굴절 |
| `PRINCIPLE` vs `LAW` | "메커니즘 설명인가" vs "검증된 규칙적 관계(식)인가" | 굴절 vs 스넬 법칙 |
| `THEORY` vs `MODEL` | "여러 현상을 통합 설명하는가" vs "목적에 맞게 단순화한 표현인가" | 전자기파 이론 vs 광선 모델 |
| `LAW` vs `MODEL` | "실험적으로 검증된 관계인가" vs "근사적 표현인가" | 스넬 법칙 vs 광선 모델 |

### 5-3. 무지개 파일럿 개념 16종의 category 판정

| 개념 | category | 판정 메모 |
| --- | --- | --- |
| `concept-water-droplet` | `OBJECT` | 공기 중 물의 실체, 측정 가능한 크기 |
| `concept-photon` | `OBJECT` | 에너지·운동량을 주고받는 입자적 실체 |
| `concept-prism` | `OBJECT` | 유리 광학 소자 |
| `concept-atmospheric-water-droplet` | `OBJECT` | 대기 중 수증기가 응결한 물방울의 존재 형태. 특정 가능한 실체이며 강수 '사건'이 아니다 |
| `concept-wavelength` | `CONCEPT` | 거리로 정의되는 물리량 |
| `concept-refractive-index` | `CONCEPT` | 물질의 성질을 나타내는 무차원 양 |
| `concept-angular-radius` | `CONCEPT` | 관측 각도라는 물리량 |
| `concept-refraction` | `PRINCIPLE` | 방향이 바뀌는 메커니즘 |
| `concept-reflection` | `PRINCIPLE` | 되돌아오는 메커니즘 |
| `concept-dispersion` | `PRINCIPLE` | 파장별로 갈라지는 메커니즘 |
| `concept-total-internal-reflection` | `PRINCIPLE` | 임계각 조건에서 일어나는 메커니즘 |
| `concept-fermat-principle` | `PRINCIPLE` | 경로 선택의 변분 원리 |
| ~~`concept-droplet-ray-path`~~ | (은퇴) | 독립 개념에서 제외(2026-12-09). 설명은 `mod-rainbow-droplet-path`·`mod-rainbow-secondary-bow`로 이관 |
| `concept-snell-law` | `LAW` | 실험적으로 검증된 규칙적 관계(식) |
| `concept-wave-theory` | `THEORY` | 간섭·회절·편광을 통합 설명하는 체계 |
| `concept-ray-model` | `MODEL` | 목적에 맞게 단순화한 근사 표현 (`APPROXIMATION`) |

### 5-4. 자동 검증 규칙 [제안]

`validate_pilot.py` 검사 ③은 다음을 확인한다.

- 파일럿 전체와 무지개 파일럿에서 6종이 모두 사용되는가.
- `category` 값이 6종 안에 있는가, 현상 데이터에 `category`가 새어 들어가지 않았는가.
- 정의 부합: `LAW`는 어떤 수준에도 식(`equation`)이 있어야 하고 `ESTABLISHED`, `MODEL`은 `STANDARD_MODEL`/`APPROXIMATION`이면서 정의에 단순화·이상화 표현, `THEORY`는 통합 설명 문구와 `ESTABLISHED`/`FRONTIER`, `PRINCIPLE`·`OBJECT`는 `ESTABLISHED`.
- 오개념은 4요소(`misconception`, `why_wrong`, `correct_explanation`, `check_question`)를 모두 채운다.

구조 검사로 잡히지 않는 의미 판정(예: "굴절률은 CONCEPT인가 PRINCIPLE인가")은 §5-3 표처럼 사람이 검토한다. 자동 검증이 과학적 정확성을 보증하지 않는다는 원칙(D-026)은 category에도 적용된다.

---

## 6. 안건 4 — 현상 탐험 `modules` 스키마

### 6-1. 확정 규칙

1. 기존 고정 3단계 구조를 폐기하고 **`modules` 배열 기반으로 통일**한다. **[확정]**
2. 필수 필드는 `id`, `type`, `principle_tag`, `order`, `next_ids` **5개**로 한다. **[확정]**
3. 모듈 `type`은 `observe`, `question`, `mechanism`, `experiment`, `deep_dive`, `extension` **6종으로 시작**한다. **[확정]**
4. `concept_ids`와 `activity_ids`는 기존 데이터의 ID만 참조하며 **개념 설명을 중복 저장하지 않는다.** **[확정]**
5. `next_ids`로 **직선형·분기형·합류형** 탐험 경로를 구성한다. **[확정]**
6. `order`는 **기본 정렬 기준**이며 실제 탐험 이동은 **`next_ids`를 우선**한다. **[확정]**
7. 분기 모듈에는 `next_options`를 추가해 **학생에게 선택지와 이동 목적지**를 제공한다. **[확정]**
8. 학생에게 보여줄 `title`과 `learner_prompt`를 지원한다. **[확정]**
9. 탐험 시작점은 상위 데이터의 **`start_module_id`**로 지정한다. **[확정]**
10. 모든 참조 ID 유효성, 분기 대상 일치, 도달 불가능한 모듈 여부를 **검증**한다. **[확정]**
11. 6종 모듈 유형은 무지개 파일럿을 통해 검증하고 **필요한 경우에만 확장**한다. **[확정]**

### 6-2. 필드 정의

| 필드 | 필수 | 형식 | 의미 |
| --- | --- | --- | --- |
| `id` | ✔ | `mod-...` | 모듈 고유 ID(현상 안에서 유일) |
| `type` | ✔ | 6종 enum | 모듈의 역할 |
| `principle_tag` | ✔ | 3종 enum [제안] | 공통 탐험 원칙 중 어디에 해당하는가 |
| `order` | ✔ | 정수 | 표시 기본 순서. 이동에는 쓰지 않는다 |
| `next_ids` | ✔ | `mod-` 배열 | 이동 가능한 다음 모듈. 빈 배열이면 종료 |
| `next_options` | | 객체 배열 | 학생 선택지. `option_id`, `label`, `target_id` |
| `title` | | 문자열 | 화면 제목 |
| `learner_prompt` | | 문자열 | 학생에게 보여줄 질문·안내 |
| `concept_ids` | | `concept-` 배열 | 이 모듈이 다루는 개념(참조만) |
| `activity_ids` | | `activity-` 배열 | 이 모듈에서 하는 활동(참조만) |

`title`의 필수 여부는 [미결정]이다. 파일럿은 화면 표시를 위해 모든 모듈에 넣었지만, 데이터 규칙으로는 선택으로 두는 편이 유연하다.

### 6-3. 모듈 유형 6종

| `type` | 역할 | 전형적 내용 |
| --- | --- | --- |
| `observe` | 현상 관찰 | 관찰 포인트, 조건, 첫 질문 |
| `question` | 질문 생성·선택 | 학생이 궁금한 갈래 고르기(분기 시작) |
| `mechanism` | 원리 이해 | 개념 참조, 메커니즘 설명 |
| `experiment` | 직접 탐구 | 활동 참조, 변수·측정 |
| `deep_dive` | 심화 | 미시·거시, 수학적 표현, 한계 |
| `extension` | 연결·확장 | 다른 현상·분야·활용 |

`principle_tag` 값 [제안]: `from-phenomenon`(현상에서 출발하기), `understand-investigate`(이해하고 탐구하기), `connect-extend`(연결하고 확장하기). 값 이름은 미결정이며, D-011의 세 원칙과 1:1로 대응한다.

### 6-4. 탐험 이동 규칙 (의사 코드)

```
현재 = start_module_id
반복:
  현재 모듈을 방문 목록에 추가
  만약 next_options가 있으면:
      학생이 고른 option의 target_id로 이동 (선택이 없으면 첫 선택지)
  아니고 next_ids가 있으면:
      next_ids[0]으로 이동
  아니면:
      종료
```

- `order`는 목록 정렬·표시에만 쓴다. `order`를 모두 뒤집어도 이동 경로는 같아야 한다(검사 ④ 변형 2에서 확인).
- 합류는 여러 모듈의 `next_ids`가 같은 모듈을 가리키는 것으로 표현한다.
- `concept_ids`·`activity_ids`는 참조만 하며, 개념 설명을 모듈에 복사하지 않는다(규칙 4).

### 6-5. 무지개 파일럿 모듈 구조 (10개)

```text
[mod-rainbow-observe] 관찰 (from-phenomenon)
        │
[mod-rainbow-question] 질문 선택 (분기)
        ├── opt-sun ──▶ [mod-rainbow-sun-position] 각반경과 관측자
        └── opt-color ─▶ [mod-rainbow-color-order] 굴절·분산
                                  │
                     ┌────────────┴────────────┐
                     ▼                         ▼
        (합류) [mod-rainbow-droplet-path] 굴절–반사–굴절
                     ├── opt-prism ─▶ [mod-rainbow-prism-compare] 프리즘 실험
                     └── opt-angle ─▶ [mod-rainbow-angle-measure] 각도 측정
                                          │        ▲ (프리즘 모듈에서 합류)
                     ┌────────────────────┘
                     ├── opt-secondary ─▶ [mod-rainbow-secondary-bow] 쌍무지개
                     └── opt-wave ──────▶ [mod-rainbow-wave-limit] 파동광학·한계
                                                    ▲ (쌍무지개에서 합류)
                                                    │
                                        [mod-rainbow-extension] 다른 현상으로
```

- 분기 3곳(`question`, `droplet-path`, `angle-measure`), 합류 3곳이 실제 데이터에 있다.
- 10개 모듈 모두 `start_module_id`에서 도달 가능하며, 종료 모듈은 `mod-rainbow-extension` 하나다.
- 상세 JSON: `pilot/rainbow/phen-rainbow.json`

---

## 7. 학습 수준과 교육과정의 분리

### 7-1. `level_content` 6수준

| 키 | 설명 깊이 | 파일럿 작성 범위 |
| --- | --- | --- |
| `preschool` | 관찰·짧은 문장 | 굴절·무지개 현상만 |
| `elementary` | 일상 경험·기초 원인 | 대부분의 개념 |
| `middle` | 용어·메커니즘·기초 식 | 대부분의 개념 |
| `high` | 정량 관계·조건 | 핵심 개념 |
| `university` | 모델·가정·적용 범위 | 핵심 개념 |
| `advanced` | 연구 동향·미해결 문제 | 일부 개념 |

- 6키 구조는 고정이나, **모든 수준을 반드시 채우지 않는다**(D-012). 빈 수준은 `explanation: ""`로 둔다.
- 같은 개념을 수준별로 다르게 설명하되, 과학적 사실 자체를 바꾸지 않는다.
- 파일럿은 `concept-refraction`(유아~대학), `concept-snell-law`(중~대학), `concept-fermat-principle`(대학·심화)처럼 **수준 확장이 실제로 가능함**을 보여 준다.

### 7-2. 교육과정 경로는 별도 데이터

`curriculum_path`는 개념 노드의 속성이 아니라 **별도의 노드**다.

| 경로 | 대상 수준 | 연결한 노드 |
| --- | --- | --- |
| `path-elementary-light-and-lens` | 초등 | 무지개, 프리즘, 굴절 |
| `path-middle-school-light` | 중등 | 광선 모델, 굴절, 분산, 파장, 무지개 |
| `path-high-school-optics` | 고등 | 스넬 법칙, 굴절률, 분산, 전자기파 이론 |
| `path-university-optics` | 대학 | 페르마 원리, 굴절률, 전자기파 이론, 물방울 속 경로 |

- 어떤 경로에도 들어 있지 않은 개념(전반사, 광자, 물방울, 각반경, 교차 원리)이 파일럿에 존재한다. **교육과정에 없다는 이유로 개념을 등록하지 못하는 구조가 아니다.**
- 페르마의 원리는 대학 경로에만 있고 초·중·고 경로에는 없다. **난이도와 교육과정 위치가 별개**임을 보여 주는 사례다.
- `curriculum_reference`의 성취기준 코드는 **확인 전**이다. 공식 자료 확인 없이 코드를 적지 않았다(출처 위조 금지). [미결정]

---

## 8. 파일·폴더 구성 (파일럿)

```text
SCIENCE-UNIVERSE/
  00_START_HERE.md ~ 09_TASK_BOARD.md   (이번 단계에서 수정하지 않음)
  10_PHASE1_DATA_DESIGN.md              (이 문서)
  pilot/
    validate_pilot.py                   (5대 검증 실행)
    schema/phase1.schema.json           (JSON Schema 초안)
    rainbow/
      phen-rainbow.json                 (모듈 10개, 분기·합류)
      cross-principles.json             (교차 원리 임시 레지스트리, 제안)
      concepts/  concept-*.json         (15개, 은퇴 2건은 archive/에 기록)
      activities/ activity-*.json       (3개)
      paths/     path-*.json            (4개)
      edges/     rainbow-edges.json     (8건)
      sources/   sources.json           (3건)
    reusability/
      phen-lightning.json  phen-aurora.json  phen-solar-eclipse.json
      phen-echo.json       phen-magnetic-attraction.json
      concepts/  concept-*.json         (12개, 무지개 개념 1개 공유)
      edges/     reusability-edges.json (9건)
    reports/  01~04_*.md
```

- 파일럿은 `data/`가 아니라 `pilot/` 아래에 두어 실제 데이터 폴더(`06` §15)와 섞지 않았다.
- 교육과정 경로 폴더는 지시대로 `paths/`를 썼다. 기존 `06` §15·`00` §8은 `curricula/`를 쓴다(충돌 C-06). 정식 반영 시 이름을 하나로 정해야 한다.

---

## 9. JSON Schema 초안

`pilot/schema/phase1.schema.json` (JSON Schema 2020-12)에 다음을 정의했다.

- `$defs`: `domain`, `level`, `reviewStatus`, `scientificStatus`, `analogy`, `levelItem`, `levelContent`, `module`, `nextOption`, `phenomenon`, `misconception`, `concept`, `activity`, `curriculumPath`, `edge`, `source`
- 노드 유형별 `additionalProperties: false` → 스키마 밖 필드가 생기면 오류(타 현상 재사용성 시험의 "무지개 전용 필드" 탐지 근거).
- `secondary_domains`는 `maxItems: 2`·`uniqueItems`, `modules`는 `minItems: 1`, `next_ids`는 `uniqueItems`.
- `category`, `relation_type`, `module.type`, `principle_tag`, `level` 키 6종을 enum으로 고정.

**검증 도구와의 관계**: 저장소에는 `jsonschema` 패키지가 없고, 초기 MVP는 의존성을 늘리지 않는 원칙(D-017·`05` §10)을 따른다. 따라서 `validate_pilot.py`는 **표준 라이브러리만으로 같은 규칙을 직접 검사**한다. 스키마 파일은 문서·향후 도구용이며, 검증기와 규칙이 어긋나지 않도록 필드·enum을 동일하게 유지했다. 언어 선택(JavaScript vs Python)은 충돌 C-12로 기록했다.

---

## 10. 미결정 항목

아래는 작성 시점(승인 전)의 미결정 목록이다. 2026-12-09 최종 결정으로 **10-1(레지스트리 구조), 10-4(본문 필드), 10-5(관측·안전 필드), 10-10(`EXPLAINS` 범위)**이 해소되었다. 해소된 항목은 원문을 지우지 않고 `→ 확정:` 줄을 덧붙였다. 남은 항목의 최신 목록은 `06_DATA_SCHEMA.md` §18이다.

### 10-1. 교차 원리 ID 체계와 소속

- 현행 `06` §3의 데이터 유형에 교차 원리가 없다. `cross_principles`가 참조할 ID를 (a) `concept-*` 원리 노드로 만들지, (b) 별도 `crosspr-*` 레지스트리로 둘지, (c) 별도 데이터 유형으로 승격할지 정해야 한다.
- 교차 원리는 여러 영역에 걸치므로 `primary_domain`을 강제하면 "영역 간 중복 금지"와 충돌한다.
- 파일럿은 (b) 임시 레지스트리(`crosspr-*`, `status: PROPOSED`)를 썼고, 무지개에는 `crosspr-scale-proportion` 하나만 붙였다.

**→ 확정(2026-12-09, D-030)**: (b)를 채택한다. 레지스트리 항목은 `{id, name, definition, status}` 구조를 쓰고 `status`는 `PROPOSED`/`APPROVED`다. **항목의 최종 목록과 개수는 확정하지 않으며**, 추가 파일럿을 검토한 뒤 도출한다. 현재 4개 항목은 모두 `PROPOSED`다.

### 10-2. `title` 필수 여부

모든 데이터 유형에서 `title`을 필수로 할지 선택으로 할지. 파일럿은 필수로 운용.

### 10-3. `principle_tag` 값 이름

`from-phenomenon` / `understand-investigate` / `connect-extend`는 제안값이다. 한국어 이름을 그대로 ID로 쓸지, 태그를 6종 모듈 유형과 별도 축으로 유지할지 정해야 한다.

### 10-4. 모듈 본문 텍스트 필드

현재 모듈은 `title`·`learner_prompt`와 개념 참조만 가진다. 화면에서 보여줄 설명 본문(2~4문장)을 어디에 둘지 정해야 한다. 후보: (a) `learner_prompt` 확장, (b) `body` 필드 추가, (c) 개념 `level_content`만 렌더링. 파일럿은 (c)에 가깝게 두었다.

**→ 확정(2026-12-09, 임시)**: 은퇴한 `concept-droplet-ray-path`의 설명을 `mod-rainbow-droplet-path`·`mod-rainbow-secondary-bow`의 `learner_prompt`로 이관했다. `body` 필드 신설 여부는 확정하지 않고 `06` §18에 남긴다.

### 10-5. 구조화된 관측 조건·안전 필드

`observation`/`core_mechanism`/`deep_dive` 고정 필드를 폐기하면서, **관측 조건(태양 고도, 위도, 시간)과 안전 주의(일식 직시 금지, 번개 대피)** 를 담을 구조화 필드가 사라졌다. 일식·번개 파일럿은 `learner_prompt`에 문장으로 넣었지만, 검색·필터·안전 알림에는 부족하다. 후보: 현상 수준 `observation_conditions`(배열), `safety_notes`(배열), 또는 `observe` 모듈 전용 필드.

**→ 확정(2026-12-09, D-027)**: 현상 최상위 **선택 필드** `observation_conditions`·`safety_notes`로 두고, 초기 형식은 문자열 배열이다. 관측 조건은 '언제·어디서 볼 수 있는가', 안전 안내는 '탐험 전에 조심할 것'으로 의미를 분리했다(`06` §6-2). 추후 구조화 객체로 확장할 수 있다. 일식·번개·오로라·메아리·자석 파일럿에도 적용해 재사용성을 확인했다.

### 10-6. 쌍무지개·부현상의 데이터 표현

쌍무지개를 별도 `phenomenon`으로 둘지, 무지개의 `deep_dive` 모듈로 둘지. 파일럿은 모듈로 두었다. 별도 현상으로 두면 "현상 간 관계"가 필요해지고(예: `phen-rainbow` `COMPOSED_OF` `phen-secondary-rainbow`?), 현상 사이 관계 유형이 없다.

### 10-7. `order`의 유일성·연속성

파일럿은 10, 20, 30…(10 간격)으로 두고 유일성을 검사했다. 연속 정수(1,2,3…)를 강제할지, 간격을 허용할지 정해야 한다.

### 10-8. 교육과정 경로 폴더 이름

`curricula/`(기존 `06`·`00`·`02`) vs `paths/`(이번 지시). 하나로 확정 필요.

### 10-9. 성취기준 코드

`curriculum_reference`에 실제 성취기준 코드를 넣는 기준과 확인 절차. 현재는 단원명 수준이며 코드는 비웠다.

### 10-10. `EXPLAINS`의 concept → concept 허용

§4-4 참조.

**→ 확정(2026-12-09, D-027)**: 허용하지 않는다. `EXPLAINS`는 `concept → phenomenon` 전용이며, 검증기가 `concept → concept`을 오류로 잡는다.

### 10-11. 현상의 `scientific_status`

파일럿 현상 데이터에는 `scientific_status`가 없다(기존 `06` §6 예시도 없음). 현상은 관측 사실이므로 `ESTABLISHED`로 두는 것이 자연스럽지만, "현상 자체의 지위"를 관리할지 정해야 한다.

### 10-12. 근거 등록 범위

파일럿은 3개 출처만 등록했고, 재사용성 현상은 `source_ids`를 비웠다. 모든 현상에 출처를 요구할지, 초안 단계에서는 비워 둘지 정해야 한다.

---

## 11. 기존 `00`~`09`와의 충돌 (요약)

상세 내용과 수정 제안은 `pilot/reports/04_open_issues_and_proposals.md`에 있다. 요지만 적는다.

| 번호 | 충돌 | 위치 | 처리 (2026-12-09 갱신) |
| --- | --- | --- | --- |
| C-01 | `EXPLAINS` 예시의 방향·ID가 뒤집혀 있음 | `06` §10 예시 | **해소** — 예시를 `edge-refraction-rainbow`(`concept → phenomenon`)로 고치고, 검증기가 `concept → concept`을 오류로 잡는다 |
| C-02 | `secondary_domains` 예시가 "실제 모듈에서 다루는 영역" 기준과 불일치 | `06` §6 예시 | **해소** — 예시의 보조 영역을 `["earth-space"]` 하나로 바꾸고, 검증기가 모듈 참조로 근거를 확인한다 |
| C-03 | 현상 고정 필드(`observation`·`core_mechanism`·`deep_dive`) 예시·매핑표가 남아 있음 | `06` §6 | **해소** — `06` §6을 `modules` 구조로 교체하고 고정 3필드를 폐기했다(D-027) |
| C-04 | `category` 목록이 "후보"로 남아 있음 | `06` §7, `02` §3-3 | **`06` 해소** — 6종 확정(D-028). `02` §3-3은 아직 후보 표기다(후속) |
| C-05 | 관계 유형·방향이 "Phase 1에서 확정"으로 남아 있음 | `06` §10, `02` §4-2 | **`06` 해소** — 6종·방향 자동 규칙 확정(D-027). `02` §4-2는 후속 |
| C-06 | 교육과정 경로 폴더 이름 불일치(`curricula/` vs `paths/`) | `06` §15, `00` §8, `02` §9-3 | **미해결** — 파일럿은 `paths/` 유지, `06` §18에 남김 |
| C-07 | Phase 1 작업 상태가 실제와 다름 | `09` §6·§14 | **해소** — `09` 갱신 |
| C-08 | 변경 이력 미기록 | `08` | **해소** — `LOG-007` 추가 |
| C-09 | `02` §5-2의 "기본 모듈 묶음 8가지"와 모듈 유형 6종의 대응표 없음 | `02` §5-2 | **부분 해소** — `07` §3-4에 `principle_tag`·모듈 유형 대응표를 넣었다. `02` 본문은 미수정(후속) |
| C-10 | `10_PHASE1_DATA_DESIGN.md`의 지위가 정해지지 않음 | `00` §11, `05` §2 | **해소** — `06`을 스키마 정본으로 유지하고 이 문서는 설계 기록으로 보존(D-029). `00`·`05`에는 기록 성격만 짧게 안내하고 10종 목록은 그대로 둔다 |

---

## 12. 검증 결과

```bash
python3 pilot/validate_pilot.py
```

| 검사 | 내용 | 결과 |
| --- | --- | --- |
| ① | 6대 영역 enum, secondary 최대 2개·primary 중복 금지, `cross_principles` 독립 필드와 레지스트리(`id`·`name`·`definition`·`status`), 모듈 기반 보조 영역 근거 | PASS |
| ② | Edge 방향 자동 규칙, `EXPLAINS` `concept → phenomenon` 전용, undirected 역방향 중복, 참조 ID, `observation_conditions`·`safety_notes` 형식, 모듈 그래프(도달 불가·종료), 고아 노드 | PASS |
| ③ | category 6종 사용·정의 부합, 현상에 category 누출 없음 | PASS |
| ④ | `modules`만 수정한 4가지 변형 + 선택지 분기 시뮬레이션 | PASS |
| ⑤ | 타 현상 5종 재사용성, 무지개 전용 예외 필드 없음 | PASS |

- 2026-12-09 최종 반영 후: **노드 40개**(현상 6·개념 27·활동 3·경로 4), **Edge 17건**(무지개 8 + 재사용성 9), **모듈 33개**, category 6종 전부 사용.
- 검증기 자체의 탐지력은 음성 테스트 **17종**으로 확인했다(`python3 pilot/negative_tests.py`). 영역 enum 위반, secondary 3개, undirected 역방향 중복, 분기 대상 불일치, 도달 불가 모듈, `EXPLAINS` 역방향, `EXPLAINS` concept → concept, LAW 식 누락, `observation_conditions` 형식, `safety_notes` 빈 항목, 교차 원리 definition 누락·status 오류·`primary_domain` 혼입·ID 중복·레지스트리 status 오류, 고아 개념, `level_content` 키 누락이 모두 검출되었다.
- 실행 결과·수정 이력은 `pilot/reports/01_validation_report.md`, 과학 검토는 `02`, 재사용성은 `03`에 있다.

---

## 13. 다음 단계

1. ~~소유자가 리포트 4종을 검토하고 안건 1~4를 최종 확정한다.~~ (2026-12-09 완료)
2. ~~`03_DECISION_LOG.md`에 D-027~D-030을 기록한다.~~ (2026-12-09 완료)
3. ~~`06_DATA_SCHEMA.md`를 v1.2로 개정한다.~~ (2026-12-09 완료)
4. ~~`09`·`08`(LOG-007) 갱신.~~ (2026-12-09 완료)
5. **다음 검증 단계**: 무지개 구조를 확정하는 데 더 머물지 않고, **역학(자유낙하·힘과 운동)·열·에너지(끓음·열평형·열팽창)·생명과학(광합성·세포 호흡)** 3분야 파일럿을 추가해 `category`(OBJECT·CONCEPT·PRINCIPLE·LAW·THEORY·MODEL)와 Edge 규칙이 그대로 성립하는지 확인한다. 소유자 지시(2026-12-09)에 따른다.
6. 남은 미결정: 대상(OBJECT) 영역 판정 기준, `body` 필드, `title` 필수 여부, 폴더 이름, 교차 원리 최종 목록.
7. 파일럿을 `data/`로 승격할지 `pilot/`에 유지할지 정한다.
8. Phase 2(무지개 콘텐츠)에서 수준별 설명·활동을 채운다.

---

## 부록 A. JSON Schema 핵심 발췌

전체 스키마는 `pilot/schema/phase1.schema.json`(2020-12)에 있다. 아래는 노드별 필수·선택 필드와 enum의 요약이다.

```json
{
  "$defs": {
    "module": {
      "required": ["id", "type", "principle_tag", "order", "next_ids"],
      "properties": {
        "id": { "pattern": "^mod-[a-z0-9-]+$" },
        "type": { "enum": ["observe", "question", "mechanism", "experiment", "deep_dive", "extension"] },
        "principle_tag": { "enum": ["from-phenomenon", "understand-investigate", "connect-extend"] },
        "order": { "type": "integer", "minimum": 0 },
        "next_ids": { "items": { "pattern": "^mod-[a-z0-9-]+$" }, "uniqueItems": true },
        "next_options": {
          "items": {
            "required": ["option_id", "label", "target_id"],
            "properties": {
              "option_id": { "pattern": "^opt-[a-z0-9-]+$" },
              "label": { "minLength": 1 },
              "target_id": { "pattern": "^mod-[a-z0-9-]+$" }
            }
          }
        },
        "title": { "type": "string" },
        "learner_prompt": { "type": "string" },
        "concept_ids": { "items": { "pattern": "^concept-[a-z0-9-]+$" } },
        "activity_ids": { "items": { "pattern": "^activity-[a-z0-9-]+$" } }
      },
      "additionalProperties": false
    },
    "phenomenon": {
      "required": [
        "id", "type", "title", "summary", "primary_domain", "secondary_domains",
        "cross_principles", "start_module_id", "modules", "level_content",
        "activity_ids", "source_ids", "review_status"
      ],
      "properties": {
        "primary_domain": { "$ref": "#/$defs/domain" },
        "secondary_domains": { "maxItems": 2, "uniqueItems": true, "items": { "$ref": "#/$defs/domain" } },
        "cross_principles": { "items": { "pattern": "^crosspr-[a-z0-9-]+$" }, "uniqueItems": true },
        "modules": { "minItems": 1, "items": { "$ref": "#/$defs/module" } },
        "level_content": { "$ref": "#/$defs/levelContent" }
      },
      "additionalProperties": false
    },
    "concept": {
      "required": [
        "id", "type", "title", "definition", "category", "primary_domain",
        "secondary_domains", "scientific_status", "level_content", "review_status"
      ],
      "properties": {
        "category": { "enum": ["OBJECT", "CONCEPT", "PRINCIPLE", "LAW", "THEORY", "MODEL"] },
        "scientific_status": { "enum": ["ESTABLISHED", "STANDARD_MODEL", "APPROXIMATION", "FRONTIER"] },
        "common_misconceptions": { "$ref": "#/$defs/misconception" }
      },
      "additionalProperties": false
    }
  }
}
```

- `additionalProperties: false`는 장식이 아니라 **타 현상 재사용성 시험의 근거**다. 무지개에만 필요한 필드가 생기면 그 현상을 검증할 수 없게 만든다.
- `levelContent`는 6키를 모두 요구하고, 각 키는 `explanation`(문자열)·`equation`(문자열/`null`)·`analogy`(객체/`null`)만 허용한다.
- `direction`은 스키마에서 선택 필드다. 넣더라도 `relation_type`에서 계산한 값과 같아야 한다(§4-3).

---

이 문서의 목적은 **무지개 하나를 위한 구조가 아니라, 어떤 자연현상이 와도 같은 규칙으로 설명·탐험·검증할 수 있는 구조**를 확정하는 것이다. 파일럿의 PASS는 그 가능성의 증거이지, 과학적 정확성의 보증은 아니다.
