# 01. 5대 자동 검증 실행 리포트

- **실행일**: 2026-12-09
- **실행자**: 피클(Pickle)
- **대상**: `pilot/rainbow/`(무지개), `pilot/reusability/`(번개·오로라·일식·소리·자석)
- **도구**: `pilot/validate_pilot.py` (Python 3.12.16, 표준 라이브러리만 사용)
- **명령**: `python3 pilot/validate_pilot.py` → **종료 코드 0**
- **최종 판정**: **5대 검증 전부 PASS** (오류 0건)

> 이 검사는 데이터 구조만 검사하며 과학적 정확성을 보증하지 않는다(D-026). 과학 검토는 `02_scientific_accuracy_review.md`에 따로 있다.

---

## 1. 최종 실행 결과 (전문 요약)

```text
SCIENCE UNIVERSE — Phase 1 파일럿 검증
대상: /workspace/repos/SCIENCE-UNIVERSE/pilot

[1/5] 6대 영역 분류 · secondary 최대 2개 · cross_principles 독립 필드
  결과: PASS (오류 0건)
  · 개념 주 영역 분포: matter-microscopic=2, force-motion=0, field-wave-em=20,
    energy-thermal=0, life-complex-system=0, earth-space=6
  · 교차 원리 레지스트리(제안): 4종

[2/5] Edge 규칙 · 참조 ID · modules 그래프(도달 불가·고립)
  결과: PASS (오류 0건)
  · 노드 6현상 / 28개념 / 3활동 / 4경로, Edge 21건
  · Edge 유형 분포: ANALOGY=2, CAUSES=3, COMPOSED_OF=2, EXPLAINS=10,
    PREREQUISITE=3, SHARES_MATH=1

[3/5] concept category 6종 사용·정의 부합
  결과: PASS (오류 0건)
  · category 사용: OBJECT=5, CONCEPT=10, PRINCIPLE=10, LAW=1, THEORY=1, MODEL=1

[4/5] modules 배열 수정만으로 탐험 순서·분기 변경(시뮬레이션)
  결과: PASS (오류 0건)

[5/5] 타 현상 재사용성 스모크 테스트(번개·오로라·일식·소리·자석)
  결과: PASS (오류 0건)
  · 재사용성 대상 현상 5종: phen-aurora, phen-echo, phen-lightning,
    phen-magnetic-attraction, phen-solar-eclipse
  · 무지개 전용 예외 필드 없음: 모든 현상이 같은 필드 집합을 쓴다
  · 분기 모듈(next_options) 3개 — 무지개와 같은 분기 구조가 그대로 동작

종합 결과
  총 오류 0건 / 노드 41개, Edge 21건, category 6종
  판정: PASS — 5대 검증을 모두 통과했다.
```

전체 출력은 51줄이며 위 요약은 그 전문의 압축이다. 수치는 실행 시점의 실제 값이다.

---

## 2. 검사별 상세

### ① 6대 영역 분류 · secondary 최대 2개 · cross_principles 독립 필드 — PASS

검사 항목(모두 실제 데이터에 적용):

1. `primary_domain`이 6개 enum 안에 있는가 → 28개념 + 6현상 전부 통과.
2. `secondary_domains`가 배열이고 2개 이하이며 중복이 없는가 → 위반 0건.
3. `secondary_domains`에 `primary_domain`과 같은 값이 없는가(중복 소속 금지) → 위반 0건.
4. `cross_principles`가 별도 배열 필드로 존재하고, 그 안에 영역 ID가 섞이지 않았는가 → 위반 0건.
5. `cross_principles` 값이 교차 원리 레지스트리에 존재하는가 → `crosspr-scale-proportion` 1건 연결, 존재 확인.
6. **현상의 보조 영역이 실제 탐험 모듈에서 다뤄지는가**: 보조 영역마다 그 영역을 `primary_domain`으로 하는 개념을 모듈이 최소 1개 참조해야 한다.
   - 무지개: `earth-space` ← `concept-rain-shower`를 `mod-rainbow-observe`가 참조 → 통과.
   - 오로라: `field-wave-em` ← `concept-photon`, `matter-microscopic` ← `concept-atomic-excitation` → 통과.

한계: 이 6번은 "모듈이 그 영역 개념을 참조하는가"라는 구조적 근사다. 모듈 문장 속에서만 다루는 영역(예: 무지개의 태양 고도 조건)은 데이터 필드가 없어 자동으로 잡히지 않는다(미결정 §10-5).

**발견**: 개념의 주 영역 분포가 `field-wave-em` 20, `earth-space` 6, `matter-microscopic` 2이고 `force-motion`·`energy-thermal`·`life-complex-system`은 0이다. 이는 이번 검증 대상 현상이 빛·대기 계열에 몰려 있기 때문이며, 6대 영역 enum 자체의 문제는 아니다. 나머지 세 영역은 아직 파일럿으로 검증되지 않았다(리포트 03 §4).

### ② Edge 규칙 · 참조 ID · modules 그래프 — PASS

검사 항목:

- 필수 필드(`id`, `type`, `source_id`, `target_id`, `relation_type`, `description`, `review_status`)와 스키마 밖 필드.
- `relation_type` 6종 enum, `direction` 자동 규칙(`CAUSES`·`COMPOSED_OF`·`EXPLAINS`·`PREREQUISITE` = directed, `SHARES_MATH`·`ANALOGY` = undirected). 파일에 `direction`이 있으면 계산값과 일치해야 한다.
- `undirected` 역방향 중복(같은 두 노드·같은 관계의 반대 방향) → 0건.
- Edge ID가 `edge-<출발>-<도착>` 규칙과 일치하는가 → 21건 전부 통과.
- `EXPLAINS`가 `concept → phenomenon`인가 → 10건 전부 통과.
- Edge 끝점이 `activity`/`curriculum_path`가 아닌가(자체 참조 필드 사용 원칙) → 위반 0건.
- `concept_ids`, `activity_ids`, `source_ids`, `phenomenon_ids`, `node_ids`, `source_id`, `target_id`의 존재 여부와 유형 → 위반 0건.
- 모듈 필수 5필드, `type` 6종, `principle_tag` 3종(제안값), `order` 정수·중복 없음.
- `start_module_id`가 모듈 목록에 존재, `next_ids` 참조 존재, 자기 참조 없음, `next_options.target_id`가 `next_ids`에 포함.
- **도달 불가능한 모듈** 없음(6현상 전부), 종료 모듈 최소 1개.
- 전역 중복 ID 없음(28개념 · 6현상 · 3활동 · 4경로 · 21 Edge · 3출처).

**발견**: Edge 21건 중 `EXPLAINS`가 10건으로 가장 많다. 현상 6개에 설명 관계가 집중된 것은 파일럿 설계상 자연스럽지만, 앞으로 개념 간 설명 관계가 늘면 §4-4(EXPLAINS 범위) 결정이 먼저 필요하다.

### ③ concept category 6종 사용·정의 부합 — PASS

- 파일럿 전체와 **무지개 폴더 안에서** 6종이 모두 사용됨(OBJECT 5 · CONCEPT 10 · PRINCIPLE 10 · LAW 1 · THEORY 1 · MODEL 1).
- 현상 데이터에 `category`가 새어 들어간 사례 0건.
- 정의 부합 구조 검사: `LAW`는 식 보유·`ESTABLISHED`, `MODEL`은 `APPROXIMATION`/`STANDARD_MODEL`+정의에 단순화·이상화, `THEORY`는 통합 설명 문구+`ESTABLISHED`/`FRONTIER`, `PRINCIPLE`·`OBJECT`는 `ESTABLISHED`.
- 오개념 4요소 구조 검사 통과.

**한계**: "굴절률은 CONCEPT인가 PRINCIPLE인가" 같은 의미 판정은 구조 검사로 잡히지 않는다. 개념별 판정 근거는 `10_PHASE1_DATA_DESIGN.md` §5-3 표로 사람이 검토했다.

### ④ modules 배열 수정만으로 탐험 순서·분기 변경 — PASS

원본 `phen-rainbow.json`은 **읽기만** 했고, 모든 변형은 `copy.deepcopy`로 메모리에서만 수행했다(원본 바이트 비교로 무변경 확인).

| 변형 | 수정 내용 | 결과 경로 | 판정 |
| --- | --- | --- | --- |
| 기준 | 없음 | `observe → question → sun-position → droplet-path → prism-compare → angle-measure → secondary-bow → wave-limit → extension` | 기준 |
| 1 | 모든 `next_options` 순서 반전 | `observe → question → color-order → droplet-path → angle-measure → wave-limit → extension` | 경로 변경 ✔ |
| 2 | `order` 값만 역순 | 기준과 **동일** | `order`는 이동에 쓰이지 않음 ✔ |
| 3 | `droplet-path`의 `next_ids`·`next_options` 순서 교체 | `… → droplet-path → angle-measure → secondary-bow → …` | 경로 변경 ✔ |
| 4 | `mod-rainbow-added` 추가 후 마지막 모듈에서 연결 | 기준 + `mod-rainbow-added` | 경로 연장 ✔ |
| 선택지 | `question`에서 `opt-color` 선택 | `… → color-order → droplet-path → prism-compare → …` | 분기 작동 ✔ |

- 모든 변형이 검사 ②의 그래프 규칙(도달 가능·종료·참조 일치)을 그대로 통과했다. 즉 **코드 수정 없이 JSON만으로** 순서·분기·모듈 추가가 가능하다.
- 변형 2는 "order는 표시용, 이동은 next_ids 우선"이라는 확정 규칙 6을 실제로 확인한 것이다.

### ⑤ 타 현상 재사용성 스모크 테스트 — PASS

- 5종 전부 작성: `phen-lightning`, `phen-aurora`, `phen-solar-eclipse`, `phen-echo`, `phen-magnetic-attraction`.
- 5종 모두 무지개와 **같은 필드 집합**을 사용 → **무지개 전용 예외 필드 0개**.
- 재사용성 현상 중 3개가 `next_options` 분기를 사용 → 같은 분기 구조가 그대로 동작.
- 폴더를 넘나드는 개념 재사용 2건: `edge-reflection-echo`(무지개 폴더의 `concept-reflection` → `phen-echo`), `edge-sound-wave-reflection`(`concept-sound-wave` → `concept-reflection`). 하나의 개념 노드를 여러 현상이 공유할 수 있음을 확인.
- 상세는 `03_reusability_test_report.md`.

---

## 3. 수정 이력 (실제로 실패했던 것)

### 3-1. 검증기 코드 오류 2건 (첫 실행 전 수정)

| 회차 | 오류 | 원인 | 수정 |
| --- | --- | --- | --- |
| 실행 1 | `KeyError: 'source'` | `Data.add()`가 출처를 섹션 목록에 넣으려 함 | 출처는 전역 색인에만 넣도록 분기 |
| 실행 2 | `TypeError: 'str' object is not callable` | Edge 루프 변수 `rel`이 경로 표시 함수 `rel()`을 가림 | 변수명을 `relation`으로 변경 |

두 건 모두 데이터 오류가 아니라 검증기 구현 오류다. 데이터를 고치지 않았다.

### 3-2. 데이터 오류 1건 (실제 검출 → 수정)

| 회차 | 검출 내용 | 원인 | 영향 범위 | 수정 |
| --- | --- | --- | --- | --- |
| 실행 3 | `Edge 'edge-refraction-droplet-path': ID가 '출발-도착' 규칙과 다르다 (기대: edge-refraction-droplet-ray-path)` | 대상 개념 ID가 `concept-droplet-ray-path`인데 ID에 `droplet-path`로 축약해 씀 | Edge 1건의 ID만. 관계 의미·참조는 정상 | 데이터 ID를 규칙대로 수정 → 재실행 PASS |

이 사례는 규칙(§2 Edge ID = 출발 이름 + 도착 이름)이 실제로 위반을 잡아낸 기록이다.

### 3-3. 과학적 표현 수정 1건 (과학 검토 중 발견)

| 검출 내용 | 원인 | 수정 |
| --- | --- | --- |
| "최대 편향각"이라는 표현 | 주무지개의 편향각은 충돌 매개변수에 대해 **최소**값(약 137.6°, 붉은빛)을 가지며, 관측 각도 42°는 180°−편향각이다 | 데이터 3곳과 설계 문서 1곳을 "편향각 극값(최소 편향각)"으로 수정 |

이 수정은 자동 검증이 아니라 `02` 과학 검토에서 잡았다. 수치 재계산 결과: 붉은빛(n=1.331) 편향 137.63°→각 42.37°, 보랏빛(n=1.343) 편향 139.35°→각 40.65°.

---

## 4. 검증기 자체의 탐지력 확인 (음성 테스트)

PASS가 "아무것도 검사하지 않아서" 나온 것이 아님을 보이기 위해, 일부러 오류를 넣은 사본 7개를 검사했다(원본 파일은 건드리지 않음).

| # | 넣은 오류 | 검출 결과 |
| --- | --- | --- |
| 1 | `primary_domain: "optics"` | 검출 — "primary_domain 허용값 아님 'optics'" |
| 2 | `secondary_domains` 3개 | 검출 — "3개 (최대 2개)" + 모듈 미참조 보조 영역 |
| 3 | `undirected` Edge 역방향 중복 | 검출 — "undirected 역방향 중복 — 'edge-prism-water-droplet'와 같은 쌍·관계" |
| 4 | `next_options.target_id`를 `next_ids` 밖으로 | 검출 — "next_ids에 없다" |
| 5 | 분기 하나를 끊어 모듈 고립 | 검출 — "도달할 수 없는 모듈 ['mod-rainbow-color-order']" |
| 6 | `EXPLAINS` 방향 뒤집기 | 검출 — "concept → phenomenon 방향이어야 한다 (phenomenon → concept)" |
| 7 | `LAW`에서 식 제거 | 검출 — "LAW인데 어떤 수준에도 equation이 없다" |

**7/7 검출**. 음성 테스트 스크립트는 저장소 밖(`handoffs/.../build/negative_test.py`)에서 실행했으며, 저장소에는 결과만 이 리포트로 남긴다.

---

## 5. 검사하지 않은 것 (한계)

1. **과학적 정확성**: 구조 검사는 문장의 참·거짓을 판정하지 않는다. `02`에서 별도 검토.
2. **의미 판정**: category·영역 배정의 적절성, `PREREQUISITE`가 "실질적 선수 지식"인지는 사람이 판단.
3. **모듈 문장 품질**: `learner_prompt`의 교육적 적절성·난이도.
4. **UI 동작**: 데이터 구조만 검증하며, 실제 화면 렌더링은 Phase 3.
5. **출처 메타데이터의 완전성**: DOI·판·연도 일부는 확인 전(출처 3건 중 1건 연도 미확인).

---

## 6. 결론

- 5대 검증 전부 PASS, 데이터 오류 0건(수정 1건 반영 후).
- `modules` 배열만으로 순서·분기·모듈 추가가 가능함을 4가지 변형으로 실증했다.
- 무지개 전용 예외 필드 없이 5개 타 현상이 같은 스키마로 검증됐다.
- 남은 위험은 구조가 아니라 **의미·과학·미결정 항목**이며, `02`·`03`·`04`에 기록했다.
