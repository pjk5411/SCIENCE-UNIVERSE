# Phase 1 범용성 파일럿 보고서 — 역학·열·에너지·생명과학 7주제

- **작성일**: 2026-12-09
- **작성자**: 피클(Pickle)
- **대상 스키마**: `06_DATA_SCHEMA.md` v1.2 (2026-12-09)
- **검증 데이터**: `phase1-universality-pilot/` (현상 7 · 개념 48 · 활동 4 · Edge 54 · 출처 8+3)
- **검증기**: `phase1-universality-pilot/check_domains.py` (기존 검증기 수정 없음)
- **원칙**: 기존 `00`~`10`, `pilot/rainbow/`, `pilot/reusability/`, `pilot/schema/`, `pilot/validate_pilot.py`, `pilot/negative_tests.py` 무수정. 새 필드·관계 유형·`category`는 **확정하지 않았고**, 필요한 것은 이 보고서에 제안으로만 적었다.

---

## 0. 결론 요약

1. **06 v1.2 구조는 7주제를 오류 0건으로 수용했다.** `check_domains.py` 7검사 전부 PASS, 기존 `validate_pilot.py`·`negative_tests.py` 회귀 PASS, 보호 대상 `git diff` 0건.
2. **6종 `category`, 6종 Edge, `modules`, `secondary_domains`, `cross_principles`, `level_content` 6키가 세 분야에서 모두 작동했다.** 한 현상도 예외 필드 없이 같은 필드 집합으로 표현됐다.
3. **가장 큰 마찰은 생명과학의 '과정'과 '조절·장소·공급' 관계다.** 6종 `category`에 `PROCESS`가 없어 명반응·캘빈 회로·해당과정·시트르산 회로·전자전달계를 모두 `PRINCIPLE`로 넣었고, 6종 Edge로는 "명반응이 캘빈 회로에 ATP·NADPH를 공급한다", "효소가 활성화 에너지를 낮춘다", "전자전달계가 미토콘드리아 내막에서 일어난다", "광합성과 세포 호흡이 물질을 주고받는다"를 자연스럽게 표현하지 못했다(§5·§7).
4. **규칙 자체의 충돌 2건을 발견했다.** ① Edge `conditions`는 §10-1에서 "관계 적용 조건"인데 검증기는 `source-` ID 배열만 허용한다. ② `secondary_domains` 최대 2개 상한 때문에 광합성(생명+빛+에너지+지구)과 세포 호흡의 확장 모듈이 다루는 영역을 다 적을 수 없다(§7·§9).
5. **결론: Phase 2는 06 v1.2로 진행 가능하다.** 다만 생명과학을 본격 확장하기 전에 §9의 4개 결정(과정/관계/보조 영역/`conditions`)을 먼저 정리하는 편이 낫다.

### 8가지 중점 검증 질문 → 답 위치

| 질문 | 짧은 답 | 상세 |
| --- | --- | --- |
| 1. 6종 `category`가 세 분야에서 타당한가 | 대체로 타당. `PROCESS` 부재로 과정은 `PRINCIPLE`에 흡수되며 한계 3가지 확인 | §4 |
| 2. `OBJECT`와 `CONCEPT` 구분이 명확한가 | 물질·분자·세포는 `OBJECT`, 양·성질은 `CONCEPT`로 안정적. 효소·ATP·세포는 경계 사례 | §4 |
| 3. 6종 Edge가 생명과학에서 작동하는가 | 작동하나 전환·공급·조절·장소 관계에 공백. `EXPLAINS` 28건이 설명을 담당 | §5 |
| 4. `EXPLAINS` concept→phenomenon 방향이 타당한가 | 타당. 다만 생명과학에서는 담당 역할이 단계별로 길어져 `description` 의존도가 높다 | §5 |
| 5. `modules`만으로 관찰·질문·원리·실험·심화·확장을 구성할 수 있는가 | 가능. 7현상 모두 6유형을 사용했고 분기·합류·도달이 JSON만으로 동작 | §6 |
| 6. `secondary_domains`·`cross_principles`가 실제로 필요한가 | 필요. 공유 개념·광자·탄소 순환·항상성 연결에서 실사용. 단 보조 영역 2개 상한이 부족 | §7·§8 |
| 7. 스키마에 없는 예외 필드가 필요한가 | 예외 필드는 필요 없었다. 대신 **관계 유형·`conditions` 타입·보조 영역 상한**에서 요구가 나왔다 | §7 |
| 8. `level_content`가 초등~대학·전문까지 확장되는가 | 6수준 모두 채웠고 15~49세 범위 밖 전문 서술도 수용. 다만 현상 자체의 `scientific_status`가 없다 | §4·§7 |

---

## 1. 7개 주제별 데이터 설계 요약

### 1-1. 한눈에 보기

| 주제 ID | 주·보조 영역 | 모듈 | 참조 개념 | EXPLAINS | 활동 | 분기·합류 | 기본 경로 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `phen-free-fall` | force-motion / — | 10 | 9 | 5 | 1 (낙하 시간) | 2·2 | 7단계 |
| `phen-force-and-motion` | force-motion / energy-thermal | 10 | 8 | 3 | 1 (수레 힘·가속도) | 2·2 | 7단계 |
| `phen-boiling` | energy-thermal / matter-microscopic | 10 | 10 | 4 | 1 (끓는점) | 2·2 | 7단계 |
| `phen-thermal-equilibrium` | energy-thermal / matter-microscopic, life-complex-system | 10 | 9 | 4 | 0 | 2·2 | 7단계 |
| `phen-thermal-expansion` | energy-thermal / matter-microscopic | 10 | 7 | 3 | 0 | 2·2 | 7단계 |
| `phen-photosynthesis` | life-complex-system / field-wave-em, energy-thermal | 10 | 17 | 4 | 1 (녹말 검출) | 1·1 | 8단계 |
| `phen-cellular-respiration` | life-complex-system / energy-thermal, matter-microscopic | 10 | 18 | 5 | 0 | 1·2 | 10단계 |

- 합계: 모듈 70, Edge 54(`EXPLAINS` 28 · `PREREQUISITE` 16 · `CAUSES` 4 · `COMPOSED_OF` 2 · `SHARES_MATH` 2 · `ANALOGY` 2).
- 개념 48개의 주 영역: `life-complex-system` 15 · `energy-thermal` 14 · `force-motion` 12 · `matter-microscopic` 6 · `earth-space` 1. 여기에 기존 무지개 파일럿의 `concept-photon`(field-wave-em)을 읽기 전용으로 참조했다.
- 개념 48개의 `category`: `PRINCIPLE` 20 · `CONCEPT` 11 · `OBJECT` 9 · `LAW` 5 · `MODEL` 2 · `THEORY` 1.

### 1-2. 역학 (2주제)

- **자유낙하**: 관찰 → 3갈래 질문(무거운 것이 먼저? 속도가 커지는 이유? 진공이면?) → 실험(낙하 시간) → 2갈래 심화(종단속도 / 무중력·등가원리) → 확장(달·화성, 낙하산).
- **힘과 운동**: 관찰 → 3갈래(관성 / 제2법칙 / 작용·반작용) → 실험(수레) → 2갈래 심화(관성계·우주 / 안전벨트) → 확장(일과 에너지).
- 개념은 질량·속도·가속도·힘·중력·중력가속도·공기저항·관성·뉴턴 2·3법칙·자유낙하 모델·등가원리 12개. `중력`은 PRINCIPLE, `힘`은 CONCEPT, `관성`은 PRINCIPLE, 제2·3법칙은 LAW로 나눠 **"원리/법칙/물리량"의 경계를 실데이터로 드러냈다.**
- 확장 모듈이 `concept-energy-conservation`(주 영역 energy-thermal)을 참조하므로 `phen-force-and-motion`의 보조 영역을 `energy-thermal`로 두었다. 보조 영역이 **모듈 참조로만 근거를 얻는다**는 §5 규칙이 실제로 작동하는 사례다.

### 1-3. 열·에너지 (3주제)

- **끓음**: 관찰 → 3갈래(온도 정체 / 물속 기포 / 빨래가 마르는 이유) → 실험(끓는점) → 2갈래 심화(입자로 보는 기화 / 압력과 끓는점) → 확장(증발 냉각).
- **열평형**: 관찰 → 3갈래(열의 이동 / 최종 온도 / 입자는 멈추나) → 실험(혼합 온도 예측) → 2갈래 심화(비가역성 / 몸의 항상성) → 확장(보온병·온도계).
- **열팽창**: 관찰 → 3갈래(고체도? / 왜? / 철로 틈) → 실험(금속 구·고리) → 2갈래 심화(0~4°C 물의 이상팽창 / 바이메탈) → 확장(생활 속 열팽창).
- `끓음`과 `증발`을 **별도 개념·별도 모듈**로 두어 "같은 기화"라는 뭉개기를 막았다. `열`과 `온도`, `열평형`(상태)과 `열전도`(이동 경로)도 분리했다.

### 1-4. 생명과학 (2주제)

- **광합성**: 관찰(빛 받은 잎·검은말 기포) → 3갈래(빛의 쓰임 / 산소의 기원 / CO₂ 유입) → 캘빈 회로에서 합류 → 실험(녹말 검출) → 심화 2단(물질 보존·에너지 전환 → 세포 호흡과의 관계) → 확장(탄소 순환·식량).
- **세포 호흡**: 관찰(숨참·체온·이스트 기포) → 3갈래(음식→에너지 / 세포 안 장소 / ATP 생성) → 해당과정에서 합류 → 실험(석회수) → 심화 3단(무산소 호흡 → 항상성·되먹임 → 광합성과의 관계) → 확장(생태계·산업).
- 생명과학의 '과정'을 `PRINCIPLE`로 넣고, 장소·구조는 `OBJECT`(엽록체·미토콘드리아·세포), 물질은 `OBJECT`(물·CO₂·O₂·포도당), 에너지 운반체는 `OBJECT`(ATP)로 나눴다. **물질(탄소·물·산소)의 순환과 에너지의 한 방향 흐름을 서로 다른 개념·모듈로 분리**했다.
- 개념 16개 중 6개(입자 모델·확산·물·CO₂·O₂·포도당)는 `shared/`에 두고 열·역학과 공유했다.

---

## 2. 자동 검증 결과

### 2-1. 실행 명령과 결과

```text
$ python3 phase1-universality-pilot/check_domains.py
[1/7] 7개 주제 존재 · 모듈 유형 · 분기/합류/도달            PASS
[2/7] 06_DATA_SCHEMA.md v1.2 §17 구조 규칙                  PASS
[3/7] 기존 validate_pilot.py 데이터 일반 함수 재사용         PASS
[4/7] 7개 현상 modules 시뮬레이션                            PASS
[5/7] 개념 재사용 실측 · 중복 ID                             PASS
[6/7] 기존 validate_pilot.py · negative_tests.py 회귀        PASS
[7/7] 보호 대상 무변경                                        PASS
판정: PASS — 7주제가 06 v1.2 구조와 기존 검증기 로직을 통과했다. (총 오류 0건)
```

| 검사 | 확인 내용 | 결과 | 수치·근거 |
| --- | --- | --- | --- |
| 1 | 7개 필수 현상, 현상마다 6개 모듈 유형·`from-phenomenon`·분기·합류·종료 | PASS | 70모듈, 유형 6/6, 분기 12개, 합류 13개, 종료 7개 |
| 2 | §17 전체 규칙(직접 구현) | PASS | 7현상·48개념(기존 photon 포함 49)·4활동·54Edge·출처 11(자체 8+재사용 3), 오류 0 |
| 3 | 기존 `validate_pilot.py`의 `check_domains`·`check_edges_and_refs`·`check_modules`를 수정 없이 실행 | PASS | 공식 함수 9회, 오류 0 |
| 4 | 7현상 경로·선택지 변경·`order` 반전·도달성 | PASS | 7/7 기본 경로 7~10단계, 선택지 변경 시 12/12 분기가 경로를 바꿈 |
| 5 | 2개 이상 현상이 참조하는 개념, ID 중복 | PASS | 공유 개념 20개, 중복 0 |
| 6 | 기존 `validate_pilot.py`·`negative_tests.py` | PASS | 두 스크립트 종료 코드 0 |
| 7 | 보호 대상 수정·추가 | PASS | `git diff`·`git status` 0건 |

### 2-2. 기존 검증기를 "수정하지 않고" 호환을 확인한 방법

- 기존 `validate_pilot.py`는 `pilot/rainbow/`·`pilot/reusability/` 경로를 상수로 고정하고 있어, 새 폴더를 스캔하게 하려면 **파일을 고쳐야** 한다. 수정 금지 조건 때문에 경로를 바꾸지 않았다.
- 대신 데이터 일반 함수(`Data`, `check_domains`, `check_edges_and_refs`, `check_modules`)를 그대로 import해, 7주제 데이터를 `Data`에 적재한 뒤 실행했다. 함수 본문·상수·규칙은 한 줄도 바꾸지 않았다.
- 제외한 검사: `check_categories`(무지개 개념에서 6종이 모두 쓰였는지 요구), `check_simulation`(무지개 ID 고정), `check_reusability`(번개·오로라 등 5종 고정) — 모두 **무지개 파일럿 전용**이라 7주제에 적용 대상이 아니다. `category` 구조 규칙은 `check_domains.py` 검사 2가 같은 규칙으로 직접 확인한다.
- 결과적으로 "기존 로직이 새 데이터를 받아들인다"와 "새 데이터가 06 §17을 지킨다"를 **독립적으로 두 번** 확인했다.

### 2-3. §17 자동 검증 항목별 확인

| §17 항목 | 확인 | 비고 |
| --- | --- | --- |
| JSON 문법·필수 필드·중복 ID·ID 형식 | ✔ | 7현상·48개념·4활동·54Edge |
| 존재하지 않는 참조 ID | ✔ | 모듈·활동·Edge·현상의 모든 참조 |
| `type`·`relation_type`·`direction` 허용값, 자동 규칙 일치 | ✔ | direction 미기재(자동 결정) |
| `SHARES_MATH`·`ANALOGY` 역방향 중복 | ✔ | 4건, 중복 0 |
| `EXPLAINS` concept → phenomenon | ✔ | 28건 전부 |
| 영역 enum·보조 2개·primary 중복 | ✔ | 위반 0 |
| 보조 영역의 모듈 근거 | ✔ | 7현상 전부 |
| 교차 원리 레지스트리 구조·영역 혼입·개념 중복 등록 | ✔ | 기존 4개 ID만 참조 |
| `observation_conditions`·`safety_notes` 형식 | ✔ | 문자열 배열, 빈·중복 항목 0 |
| `modules` 필수 5필드·시작·`next_ids`·`next_options`·도달·종료 | ✔ | 70모듈 |
| 고아 노드 | ✔ | 0 |
| 수준 ID·`level_content` 6키 | ✔ | 6키 정규화 후 0 |
| `category` 6종·현상 `category` 금지·구조 규칙(LAW 식, MODEL 지위·정의, THEORY) | ✔ | LAW 5·MODEL 2·THEORY 1 |
| 검수 상태·과학적 지위 값 | ✔ | |
| 파일 경로·파일명=ID | ✔ | 64개 JSON |

### 2-4. 검증의 한계

- 자동 검증은 **구조**만 본다. §3의 과학적 검토는 사람이 읽고 판단한 결과이며, 교과서 쪽수·판 표기는 아직 확정하지 않았다.
- `experiment` 모듈 7개 중 4개만 활동 데이터가 있고, 나머지 3개(열평형·열팽창·세포 호흡)는 `learner_prompt`만 있다. 스키마상 오류이나, 활동 없이도 실험 모듈이 성립한다는 **공백**이다(§7 G-10).

---

## 3. 과학적 정확성 검토 결과

### 3-1. 역학

| # | 데이터에 쓴 서술 | 판정 | 근거·처리 |
| --- | --- | --- | --- |
| 1 | 공기저항이 없으면 질량과 무관하게 같은 가속도로 떨어진다 | 타당 | F=mg, a=F/m=g로 질량이 약분됨. `concept-mass`·`concept-newton-second-law` 오개념 항목과 `mod-free-fall-mass`가 같은 근거를 공유 |
| 2 | 실제 낙하에서 무거운 것이 먼저 떨어져 보이는 것은 공기저항 때문 | 타당 | `concept-air-resistance`가 겉넓이·속력 의존을 서술, 종단속도 모듈에서 알짜힘 0 조건 제시 |
| 3 | g = 9.8 m/s²(교육), 표준값 9.80665 m/s² | 타당 | `concept-gravitational-acceleration`에서 수준별로 구분, 출처 `source-nist-cuu` |
| 4 | 뉴턴 제2법칙은 관성계에서 성립 | 타당 | 고등·대학 `level_content`와 `notes`에 명시. 중등 서술은 교육과정 수준에 맞춰 조건을 생략한 대신 `notes`에 밝힘 |
| 5 | 무게·질량·중력가속도를 혼동하지 않는다 | 타당 | `W = mg`를 `concept-gravitational-acceleration`에 넣고, 질량·중력가속도 두 노드에 각각 오개념 항목 |
| 6 | "힘이 있어야 운동이 유지된다"는 오개념을 차단 | 타당 | `concept-inertia`의 두 오개념 항목과 `concept-force` 오개념, `mod-force-motion-inertia`가 "멈추는 것은 마찰 때문"을 명시 |
| 7 | 우주정거장의 무중력은 중력이 없어서가 아니라 함께 자유낙하하기 때문 | 타당 | `concept-equivalence-principle` 오개념 + `mod-free-fall-equivalence` |
| 8 | 자유낙하 모델은 근사이며 h ≪ 지구 반지름에서 성립 | 타당 | `MODEL`+`APPROXIMATION` 조합, 대학 수준에 조건 명시 |
| 9 | 자유낙하에서 속도는 시간에, 거리는 시간의 제곱에 비례 | 타당 | `h = ½gt²`, `v = gt`. 등가속도 운동의 적분 결과 |

### 3-2. 열·에너지

| # | 데이터에 쓴 서술 | 판정 | 근거·처리 |
| --- | --- | --- | --- |
| 1 | **끓음과 증발을 구분**한다: 증발은 표면·끓는점 이하, 끓음은 내부 기포·증기압=외부압 | 타당 | `concept-evaporation`·`concept-boiling`을 별도 노드로, `mod-boiling-evaporation`에서 대조. "찬물도 증발할까, 끓을까?" 확인 질문 |
| 2 | 끓는 동안 온도가 일정한 것은 기화열 때문 | 타당 | `Q = mL`, 물의 기화열 약 2.26×10⁶ J/kg. `mod-boiling-plateau` |
| 3 | 100°C는 1기압에서의 끓는점이며 압력이 낮으면 내려간다 | 타당 | `concept-boiling-point` 정의 + `mod-boiling-pressure`(산·압력솥) |
| 4 | **열과 온도를 구분**한다 | 타당 | 별도 노드, 같은 온도의 컵·양동이 내부 에너지 비교 오개념 |
| 5 | 열평형은 온도가 같아지고 순 열이동이 0인 **동적 평형**이며, 내부 에너지 총량은 다를 수 있다 | 타당 | `mod-equilibrium-dynamic`이 양방향 에너지 교환을 서술, 수조 비유의 한계에 "내부 에너지 총량은 다르다"를 명시 |
| 6 | 열팽창은 입자 자체가 커지는 것이 아니라 입자 사이 평균 거리가 늘어나는 것 | 타당 | `concept-thermal-expansion` 오개념, 대학 수준에 비조화 퍼텐셜 |
| 7 | **0~4°C 물의 이상팽창**과 얼음이 뜨는 이유 | 타당 | `mod-expansion-water`(4°C 최대 밀도, 육각 구조), `concept-water` 오개념 2건 |
| 8 | 선팽창 법칙은 좁은 온도 범위의 근사 | 타당 | `concept-linear-expansion-law` 오개념, 대학 수준 `α(T)` 적분 |
| 9 | **에너지 보존(총량)과 에너지 전달(열·일)을 구분**하고, 과정의 방향은 제2법칙이 정한다 | 타당 | `concept-energy-conservation` 고등·대학 서술이 둘을 명시, `mod-equilibrium-second-law`가 비가역성 |

### 3-3. 생명과학

| # | 데이터에 쓴 서술 | 판정 | 근거·처리 |
| --- | --- | --- | --- |
| 1 | **광합성과 세포 호흡을 "서로 반대되는 과정"으로 쓰지 않는다** | 타당 | `mod-photosynthesis-cycle`·`mod-respiration-cycle`이 "반응식이 거꾸로 보이지만 같은 반응의 역방향이 아니다"를 명시. 물질은 순환, 에너지는 한 방향 |
| 2 | 광합성에서 발생하는 산소의 기원은 물 | 타당 | `2H₂O → O₂ + 4H⁺ + 4e⁻`, `concept-oxygen` 오개념(¹⁸O 표지 실험), `concept-light-reaction` |
| 3 | 명반응은 틸라코이드 막, 캘빈 회로는 기질 | 타당 | `concept-chloroplast`·`concept-light-reaction`·`concept-calvin-cycle` |
| 4 | **세포 호흡을 미토콘드리아 단일 과정으로 단순화하지 않는다** | 타당 | 해당과정=세포질, 피루브산 산화·시트르산 회로=기질, 전자전달계=내막을 `mod-respiration-pathway`에 명시. 원핵생물은 세포막, 발효는 세포질(`concept-anaerobic-respiration`) |
| 5 | 포도당 1분자당 ATP 수율은 약 30~32개(조건·교과서에 따라 범위) | 타당(범위 표기) | `concept-electron-transport-chain` 대학 수준에 범위임을 명시 |
| 6 | 호흡에서 에너지 일부는 반드시 열로 방출되어 전체 엔트로피가 늘어난다 | 타당 | `concept-second-law` + `mod-respiration-atp`, "생명체가 제2법칙을 어긴다" 오개념 교정 |
| 7 | 식물도 밤낮으로 호흡한다 | 타당 | `concept-carbon-dioxide` 오개념, `mod-respiration-cycle` |
| 8 | 효소는 활성화 에너지를 낮출 뿐 평형을 바꾸지 않는다 | 타당 | `concept-activation-energy` 오개념, `concept-enzyme` |
| 9 | 캘빈 회로는 빛이 없으면 곧 멈춘다('암반응'이라는 이름의 오해 교정) | 타당 | `concept-calvin-cycle` 오개념 1건 |
| 10 | 물질 이동(확산)과 에너지 전환(ATP·열)을 구분 | 타당 | `mod-photosynthesis-gas`(확산) vs `mod-photosynthesis-energy`(에너지), `concept-trophic-energy-flow` |

### 3-4. 남은 과학 검토 과제

- **교과서 서지 확정**: Campbell Biology 11e, Halliday 11e, OpenStax 3종의 **판·연도는 확인했으나 인용 쪽수는 확인하지 않았다.** `REVIEW_PENDING` 전에 쪽수를 채워야 한다(U-12).
- **명반응 ATP/NADPH 비율**: 교과서마다 2.57~3 ATP/2 NADPH로 다르므로 수치식을 넣지 않고 물 분해식만 남겼다.
- **열팽창 계수의 온도 의존**: `β ≈ 3α`는 등방성 고체의 근사임을 고등 수준에 명시했으나, 이방성 결정은 다루지 않았다.
- **면역·호르몬 등 다른 조절계**는 이번 7주제 밖이라 `homeostasis`를 일반 원리로만 두었다.

---

## 4. 분야별 `category` 분류 적절성

### 4-1. 사용 현황

| `category` | 건수 | 대표 사례 | 판정 |
| --- | --- | --- | --- |
| `OBJECT` | 9 | 물·이산화탄소·산소·포도당·세포·엽록체·미토콘드리아·효소·ATP | 대체로 안정. 분자·세포 소기관을 실체로 보는 판단이 세 분야에서 일관됨 |
| `CONCEPT` | 11 | 질량·속도·가속도·힘·중력가속도·온도·열·증기압·끓는점·잠열·활성화 에너지 | 안정. "값을 가진 양"이라는 기준이 분야를 넘어 작동 |
| `PRINCIPLE` | 20 | 중력·관성·등가원리·열전도·열평형·끓음·증발·열팽창·확산·명반응·캘빈 회로·해당과정·시트르산 회로·전자전달계·항상성·탄소 순환·생태계 에너지 흐름 | 작동하나 **과정을 흡수하는 그릇**이 됨(4-3) |
| `LAW` | 5 | 뉴턴 제2·3법칙, 선팽창 법칙, 에너지 보존, 열역학 제2법칙 | 안정. 식(부등식 포함)이 있는 관계를 LAW로 두는 규칙이 명확 |
| `THEORY` | 1 | 기체 분자 운동론 | 안정. 여러 현상(끓음·열평형·열팽창·확산)을 통합 설명 |
| `MODEL` | 2 | 입자 모델, 자유낙하 모델 | 안정. 둘 다 "단순화·이상화" 문구를 정의에 넣어 구조 검사를 통과 |

### 4-2. `OBJECT` vs `CONCEPT` — 경계가 명확했던 사례와 아닌 사례

- **명확했던 사례**: 물방울·물·CO₂·O₂·포도당(실체) vs 파장·온도·끓는점·활성화 에너지(양). "특정할 수 있는 실체인가 / 값을 가진 양인가"라는 판정 질문이 실제로 답을 갈랐다.
- **경계 사례 1 — 효소**: 단백질이라는 **실체**(OBJECT)이면서 촉매라는 **기능**(PRINCIPLE)을 가진다. OBJECT로 두고 촉매 작용을 정의·수준별 설명에 담았다. `PROCESS`/`FUNCTION` 범주가 없으면 "촉매 작용"을 독립 노드로 세울 자리가 없다.
- **경계 사례 2 — ATP**: 분자 실체(OBJECT)이면서 "에너지 통화"라는 개념적 역할을 한다. OBJECT로 두었으나, `CONCEPT`로 두어도 방어 가능하다. **같은 대상이 두 범주에 걸치는 전형**이다.
- **경계 사례 3 — 세포**: 물리적 실체(OBJECT)이면서 "생명의 기본 단위"라는 시스템 성격을 가진다. `crosspr-system-emergence`를 붙여 시스템 성격을 표시했지만, 범주 자체는 OBJECT다.
- **경계 사례 4 — 중력 vs 힘**: `힘`은 벡터량(CONCEPT), `중력`은 상호작용의 작동 방식(PRINCIPLE). 둘을 나누는 기준이 "값인가 메커니즘인가"로 일관됐다.

### 4-3. `PROCESS` 부재 — 가장 큰 마찰

명반응·캘빈 회로·해당과정·시트르산 회로·전자전달계는 모두 **시간 순서를 가진 과정**인데, 6종 중 `PROCESS`가 없어 전부 `PRINCIPLE`로 들어갔다. 결과는 다음과 같다.

1. **의미상으로는 맞는다.** `PRINCIPLE`의 정의가 "자연현상의 작동 메커니즘이나 설명 원리"이므로, 대사 경로를 메커니즘으로 보는 것은 타당하다. 실제로 `EXPLAINS`의 설명 주체로 잘 작동했다(28건 중 9건이 생명과학 과정).
2. **한계 1 — 구분 불가**: 화면·검색에서 "원리(왜 그런가)"와 "과정(무엇이 순서대로 일어나는가)"을 나눌 수 없다. 학습자는 "광합성의 원리"와 "광합성의 단계"를 같은 범주로 보게 된다.
3. **한계 2 — 지위 제한**: 검증기가 `PRINCIPLE`은 `ESTABLISHED`만 허용한다. 연구 중인 과정(예: 인공 광합성, CAM 변이)을 `FRONTIER`로 표시할 자리가 없다.
4. **한계 3 — 순서 표현 불가**: 과정의 단계 순서·구성은 `COMPOSED_OF`(전체→부분)로도, `PREREQUISITE`(학습 순서)로도 정확히 표현되지 않는다(§5).

> **대안(확정 아님)**: ① `PRINCIPLE`의 `scientific_status`에 `FRONTIER` 허용, ② `category`에 `PROCESS` 추가(소유자 승인 필요), ③ `PRINCIPLE`에 선택 필드 `process_steps` 추가. 이 파일럿은 **어느 것도 적용하지 않았다.**

### 4-4. 그 밖에 어색했던 판정

| 사례 | 고민 | 이번 처리 | 남는 문제 |
| --- | --- | --- | --- |
| 광합성·세포 호흡 자체를 `phenomenon`으로 둠 | 관찰 가능한 '현상'이라기보다 '과정' | `phen-*`로 두고 observe 모듈을 간접 증거(기포·녹말·석회수)로 구성 | 현상과 과정의 경계 규칙이 06에 없다 |
| 관성 | 뉴턴 제1법칙(LAW)인가 원리인가 | `PRINCIPLE` + 식 `ΣF=0 ⇒ a=0` | 같은 내용을 LAW로 두는 팀과 갈릴 수 있음 |
| 물 | 물질(OBJECT)인가 성질(이상팽창)인가 | `OBJECT` + 성질은 설명에 | 물의 이상팽창을 별도 개념으로 승격할지 미정 |
| 열역학 제2법칙 | 식이 부등식 | `LAW` + `ΔS_total ≥ 0` | "식"의 범위에 부등식이 포함되는지 06에 명시 없음 |
| 세포설 | THEORY 후보 | 이번 7주제에서는 노드로 만들지 않음 | 생명과학 확장 시 THEORY 사용처가 필요 |

---

## 5. Edge 관계 유형의 적용 가능성

### 5-1. 유형별 작동 결과

| 유형 | 건수 | 잘 작동한 사례 | 한계 |
| --- | --- | --- | --- |
| `EXPLAINS` | 28 | `concept-newton-second-law → phen-free-fall`(질량 약분), `concept-vapor-pressure → phen-boiling`(기포 조건), `concept-light-reaction → phen-photosynthesis`(O₂ 기원) | 생명과학에서는 한 개념이 현상의 **한 단계만** 설명하므로 `description`의 담당 역할이 길어짐(최대 95자). `EXPLAINS`만으로는 단계 간 연결을 표현 못 함 |
| `PREREQUISITE` | 16 | `velocity → acceleration`, `particle-model → kinetic-molecular-theory`, `activation-energy → enzyme` | **과정의 선후**와 **학습 순서**가 충돌. 명반응→캘빈 회로에 쓰면 "학습 선수"인지 "물질 공급 순서"인지 모호 |
| `CAUSES` | 4 | `force → acceleration`, `temperature → thermal-expansion` | "생성한다", "낮춘다", "조절한다"에 쓸 수 없음. 생명과학에서는 0건 — 인과가 아니라 **공급·촉매·조절**이기 때문 |
| `COMPOSED_OF` | 2 | `cell → chloroplast`, `cell → mitochondrion` | "세포는 엽록체로 구성된다"는 **부분 구성**인데 관계 문장은 전체=구성 요소로 읽힌다. 부분 구성 표기 규칙이 없다 |
| `SHARES_MATH` | 2 | `diffusion ↔ thermal-conduction`(흐름 ∝ 기울기), `linear-expansion-law ↔ newton-second-law`(1차 비례) | 수학 구조가 같은데도 물리적 기구가 다른 경우(확산 vs 전도)를 교육적으로 구분하는 필드가 없음 |
| `ANALOGY` | 2 | `thermal-equilibrium ↔ homeostasis`(동적 평형), `light-reaction ↔ electron-transport-chain`(화학삼조) | `ANALOGY`는 "교육적 유사"인데, 후자는 **실제로 같은 기구(화학삼투)** 를 공유한다. 유사와 동일 기구를 구분할 유형이 없다 |

### 5-2. 6종으로 표현하지 못한 구체 사례 (Edge를 만들지 않고 기록)

| 사례 | 왜 6종으로 안 되는가 | 필요한 표현(제안, 미승인) |
| --- | --- | --- |
| 명반응 → 캘빈 회로 (ATP·NADPH 공급) | `PREREQUISITE`는 학습 순서, `COMPOSED_OF`는 전체-부분. **물질·에너지 공급**이 아님 | `SUPPLIES` 또는 `PRECEDES` |
| 해당과정 → 시트르산 회로 → 전자전달계 (순서) | 같은 이유. 순서를 담을 필드가 모듈 밖에 없음 | `PRECEDES` |
| 효소 → 활성화 에너지 (낮춤) | `CAUSES`는 "일으킨다"인데 "값을 낮춘다"는 조절. 대상도 양(값) | `REGULATES` / `LOWERS` |
| 항상성의 음성 되먹임 (증가·감소 조절) | `CAUSES`를 양방향으로 두면 순환·모순처럼 보임 | `REGULATES` + `direction`/부호 |
| 엽록체·미토콘드리아 = 과정의 장소 | `COMPOSED_OF`는 구성, `PREREQUISITE`는 학습. **장소**가 없음 | `OCCURS_IN` / `LOCATED_IN` |
| 전자전달계 → ATP 생성, 광합성 → 포도당 생성 | `CAUSES`의 대상이 분자(OBJECT). "생성"은 사건 | `PRODUCES` 또는 사건 노드 |
| 광합성 ↔ 세포 호흡 (물질 순환) | **현상↔현상** 관계 유형이 없음. 공유 개념·확장 모듈로만 연결 | `COUPLED_WITH` / `RELATED_TO` |
| 끓음 ↔ 증발 (대조) | 같은 `PRINCIPLE` 범주 안의 대조 관계 | `CONTRASTS_WITH` |

- 이 파일럿은 위 관계를 **억지로 만들지 않았다.** 대신 개념의 정의·수준별 설명·모듈 `learner_prompt`에 서술로 담고, `notes`에 "관계 유형 공백"을 남겼다.
- `EXPLAINS`의 concept → phenomenon 방향(질문 4)은 28건 전부에서 자연스러웠다. 다만 생명과학에서는 "현상"이 곧 과정이라, 설명이 **단계별로 분할**되고 `description`이 사실상 단계 설명문이 된다. 이는 구조 위반은 아니지만 `EXPLAINS` 한 유형에 과부하가 걸리는 지점이다.

---

## 6. `modules` 재사용성 검토

### 6-1. 구성 가능성

- 7개 현상 모두 **6개 모듈 유형을 전부** 사용했다(관찰·질문·원리·실험·심화·확장). 즉 `modules`만으로 요구된 탐험 구조를 만들 수 있다.
- 분기 12개, 합류 13개. `next_options`로 갈래를 만들고 여러 모듈의 `next_ids`가 같은 모듈을 가리켜 합류한다. 7개 현상 중 5개가 2개 이상의 분기를 가진다(광합성·세포 호흡은 1개).
- `order`를 뒤집어도 경로가 그대로였다(검사 4). 이동은 `next_ids`·`next_options`가 정하고 `order`는 표시용이라는 §6-6 규칙이 실데이터에서 지켜진다.
- 모듈을 JSON만 추가·재배선해 경로를 바꿀 수 있음은 기존 무지개 검사 4가 이미 확인했고, 이번 7현상도 같은 구조를 쓴다.

### 6-2. `learner_prompt`가 본문을 떠맡는 문제

- 모듈 본문 필드가 없어(§18 `body` 미확정) 설명을 `learner_prompt`에 넣었다. 길이는 15~185자, 평균 110자였고, 가장 긴 것은 자유낙하 확장(185자)·열팽창 확장(185자)이다.
- 생명과학의 명반응·캘빈 회로 설명은 150~172자로, **한 문단 분량의 본문**이 `learner_prompt`에 들어갔다. 학생에게 보여줄 "안내문"과 "설명문"이 같은 필드에 섞인다. `body` 신설 여부(U-04)를 결정할 근거가 된다.
- 모듈에는 `source_ids`가 없다. 모듈에서 제시한 수치(예: 기화열 2.26×10⁶ J/kg, ATP 30~32개)의 출처는 개념·Edge에만 붙는다. **모듈 단위 근거 표기**가 필요해질 수 있다.

### 6-3. 모듈 유형의 빈틈

| 상황 | 쓴 유형 | 아쉬운 점 |
| --- | --- | --- |
| 끓음 vs 증발 비교 | `mechanism` | '비교' 전용 유형이 없어 원리 모듈에 대조를 넣음 |
| 가설 세우기·검증 설계 | `experiment` | `variables`는 활동에만 있고 모듈에는 없음 |
| 안전 안내를 탐험 중간에 표시 | — | `safety_notes`는 현상 최상위에만 있어 모듈별 위험(예: 에탄올)을 그 지점에서 띄울 수 없음 |
| 과정의 단계 순서 시각화 | `mechanism` | 단계 목록을 담을 필드가 없어 문장으로 풀어 씀 |
| 직접 관찰이 불가능한 과정 | `observe` | 광합성·호흡은 간접 증거(기포·녹말·석회수)를 관찰로 구성. `observation_conditions`가 실험 조건과 섞임 |

---

## 7. 스키마 공백 및 새로운 요구사항

> 아래는 **요구사항 기록**이며, 어떤 필드·관계 유형도 확정하지 않았다. 우선순위는 이 파일럿 기준.

| ID | 공백 | 근거(이 데이터의 실제 사례) | 영향 | 대안(미승인) | 우선순위 |
| --- | --- | --- | --- | --- | --- |
| G-01 | `PROCESS` 범주 없음 | 명반응·캘빈·해당·TCA·전자전달계를 모두 `PRINCIPLE`로 | 과정/원리 구분 불가, `FRONTIER` 과정 표기 불가 | `PRINCIPLE`에 `FRONTIER` 허용 또는 `PROCESS` 추가 | 높음 |
| G-02 | 과정 순서·공급 관계 없음 | 명반응→캘빈(ATP·NADPH), 해당→TCA→ETC | 단계 구조를 Edge로 못 만듦 | `SUPPLIES`/`PRECEDES` | 높음 |
| G-03 | 조절·촉매 관계 없음 | 효소→활성화 에너지(낮춤), 항상성 되먹임 | `CAUSES`로 쓰면 의미 왜곡 | `REGULATES`(부호 포함) | 중간 |
| G-04 | 장소·구조 관계 없음 | 엽록체(명반응 장소), 미토콘드리아 내막(ETC) | `COMPOSED_OF`로 대신할 수 없음 | `OCCURS_IN`/`LOCATED_IN` | 중간 |
| G-05 | 현상↔현상 관계 없음 | 광합성↔세포 호흡, 끓음↔증발 | 공유 개념·확장 모듈에만 의존 | `RELATED_TO`/`COUPLED_WITH` | 중간 |
| G-06 | 생성 관계 없음 | ETC→ATP, 광합성→포도당 | `CAUSES` 대상이 OBJECT가 되어 어색 | `PRODUCES` 또는 사건 노드 | 낮음 |
| G-07 | **Edge `conditions` 타입 불일치** | §10-1은 "관계 적용 조건"인데 검증기는 `source-` ID만 허용 | 조건을 적으면 검증 실패, 비우면 조건 정보 손실 | 조건 객체/문자열 허용 또는 필드 의미 확정 | 높음 |
| G-08 | `secondary_domains` 최대 2개 | 광합성: life+field-wave-em+energy-thermal+earth-space, 세포 호흡: life+energy-thermal+matter+earth-space | 확장 모듈이 다루는 영역을 다 적지 못함(규칙 위반 소지) | 상한 3으로 확대 또는 `expansion_domains` 분리 | 높음 |
| G-09 | `experiment` 모듈의 활동 필수 여부 없음 | 열평형·열팽창·세포 호흡의 실험 모듈 `activity_ids: []` | 실험 모듈이 문장만 남음 | `REVIEW_PENDING` 전 활동 필수 또는 허용 근거 필드 | 중간 |
| G-10 | `observation_conditions`와 실험 조건의 경계 | 광합성·호흡은 관찰이 실험 조건에 의존 | §6-2의 의미 구분이 실제로 흐려짐 | 관측 조건/실험 조건 예시 규칙 보강 | 낮음 |
| G-11 | 모듈 `source_ids` 없음 | 모듈에 쓴 수치의 출처를 모듈에 붙일 수 없음 | 근거 추적이 개념 단위로만 가능 | 모듈 선택 필드 `source_ids` | 낮음 |
| G-12 | 현상 `scientific_status` 없음(U-11) | 광합성·호흡은 확립된 과정이지만 현상 데이터에 지위 필드가 없음 | 현상 단위 지위 표기 불가 | U-11 결정 | 낮음 |
| G-13 | `LAW`의 "식" 범위 | 열역학 제2법칙은 부등식 `ΔS ≥ 0` | 부등식을 식으로 볼지 문서에 없음 | §7 판정 기준에 부등식 포함 명시 | 낮음 |

---

## 8. `cross_principles` 후보

### 8-1. 기존 4개 원리의 실제 사용

| 교차 원리 | 사용 현상 | 실제 근거 |
| --- | --- | --- |
| `crosspr-conservation-symmetry` (보존과 대칭) | 자유낙하 제외 4개(힘과 운동·열평형·광합성·세포 호흡) + 개념 3개 | 작용·반작용의 대칭, 열량 보존, 원자 수 보존, ATP·열 전환 |
| `crosspr-scale-proportion` (규모와 비례) | 끓음, 자유낙하 + 개념 2개 | 분자 규모 vs 기포, 파장·물방울 규모, 낙하 거리 ≪ 지구 반지름 |
| `crosspr-system-emergence` (시스템과 창발) | 세포 호흡 + 개념 2개(세포·항상성) | 여러 단계·구획의 협동으로 세포 에너지 통화 생산, 세포 수준 조절 |
| `crosspr-information-signal` (정보와 신호) | **0개** | 이 7주제에서는 신호·정보 관점이 필수적이지 않았다 |

- `information-signal`이 한 번도 필요하지 않았다는 사실은 **4개 원리가 모든 분야에 균등하게 적용되지 않는다**는 증거다. D-009의 "강제 배정하지 않는다" 원칙과 일관된다.
- 반대로 `conservation-symmetry`는 물리·화학·생명을 관통해 가장 강한 연결 도구였다.

### 8-2. 이번 7주제에서 반복 등장한 후보 (레지스트리 미등록, `PROPOSED` 제안)

| 후보 ID(제안) | 이름 | 근거가 된 사례 | 왜 기존 4개로 부족한가 |
| --- | --- | --- | --- |
| `crosspr-dynamic-equilibrium` | 동적 평형과 되먹임 | 열평형(양방향 에너지 교환), 포화 증기압(증발·응결 평형), 항상성(음성 되먹임) | '시스템과 창발'은 집단 성질에 초점이 있고, '평형·조절'은 별개 구조 |
| `crosspr-irreversibility-direction` | 비가역성과 방향 | 열역학 제2법칙, 섞인 물의 비가역성, 호흡의 열 방출, 확산 | '보존과 대칭'은 총량·대칭을 말하지만 **과정의 방향**은 다룸이 다름 |
| `crosspr-structure-function` | 구조와 기능의 대응 | 엽록체-명반응, 미토콘드리아 내막-전자전달계, 입자 배열-열팽창·물의 이상팽창 | 생명과학의 핵심 원리인데 기존 4개에 대응 항목이 없음 |
| `crosspr-multi-scale` | 다중 규모 전환 | 분자→세포→개체→생태계(광합성·탄소 순환), 입자→물체(열팽창) | '규모와 비례'는 근사 판단에 가깝고, **수준 간 연결**은 다른 원리 |

> 이 4개는 `pilot/rainbow/cross-principles.json`에 **등록하지 않았다.** 레지스트리 수정은 소유자 승인 사항이며, 데이터의 `cross_principles` 필드도 기존 4개 ID만 참조한다. 등록 여부와 ID 이름은 소유자가 정할 사항이다.

---

## 9. 기존 `06` 스키마의 수정 필요 여부

**수정은 하지 않았다.** 아래는 수정이 필요하다고 판단한 항목과 근거·대안이다.

| ID | 대상 절 | 문제 | 근거 | 대안 | 승인 필요 |
| --- | --- | --- | --- | --- | --- |
| M-01 | §10 Edge `conditions` | 문서는 "관계 적용 조건", 검증기는 `source-` ID 배열만 허용 | 이 파일럿은 `conditions: []`로 비워 두어야 했다. 조건이 필요한 관계(끓는점의 외부 압력, 선팽창의 온도 범위)를 적을 곳이 없음 | (a) 조건 객체/문자열로 확장, (b) "출처 ID 배열"로 의미를 정정 | 예 |
| M-02 | §5 `secondary_domains` | 최대 2개 상한이 생명·지구 연결 현상에서 부족 | 광합성은 4개 영역, 세포 호흡은 4개 영역을 모듈이 다룸. 2개만 적어 **규칙과 데이터가 어긋날 소지** | 상한 3, 또는 `expansion_domains` 분리, 또는 확장 모듈은 집계 제외 | 예 |
| M-03 | §7 `category` | `PROCESS` 부재, `PRINCIPLE`은 `ESTABLISHED`만 | 대사 경로 5개를 모두 PRINCIPLE로, 연구 중 과정 표기 불가 | `PROCESS` 추가 또는 PRINCIPLE 지위 확대 | 예 |
| M-04 | §10-1 관계 유형 | 공급·순서·조절·장소·현상 간 관계 없음 | §5-2의 8개 사례 | 새 유형 4~5종 추가(각각 근거 필요) | 예 |
| M-05 | §15·§16 | 다른 파일럿 폴더의 개념·출처를 참조하는 규칙 없음 | `concept-photon`, `source-openstax-college-physics-2e`를 읽기 전용 재사용 | "전역 ID 색인은 파일럿 폴더를 넘나들 수 있다"를 §15에 명시 | 아니오(문서화) |
| M-06 | §6-3 `body` | 모듈 본문 부재로 `learner_prompt`가 설명문을 겸함 | 생명과학 모듈 150~172자, 안내문과 설명문 혼합 | U-04 결정(현행 유지 또는 `body` 신설) | 예 |

- M-01은 **문서와 검증기의 불일치**라 데이터 작성자가 매번 걸린다. 다른 항목보다 먼저 정리할 가치가 있다.
- M-05는 이미 검증기 구조상 가능하지만(전역 `index`), 06에 명시가 없어 "발견"에 가깝다. 문서화만 하면 된다.

---

## 10. 최종 권고 및 미결정 사항

### 10-1. 권고

1. **06 v1.2로 Phase 2 진행 가능.** 7주제·70모듈·54Edge가 예외 필드 없이 통과했고, 기존 파일럿과의 회귀도 깨지지 않았다.
2. **생명과학 확장 전에 M-01(`conditions`)과 M-02(보조 영역 상한)를 먼저 정리**한다. 둘은 데이터를 쓰는 사람이 즉시 부딪히는 규칙 충돌이다.
3. **`PROCESS`·관계 유형 확장은 서두르지 않되, 결정 없이 생명과학 데이터를 대량 생산하지 않는다.** 지금 구조로도 표현은 가능하지만, 과정이 늘어날수록 `PRINCIPLE`·`description`에 과부하가 커진다.
4. **교차 원리는 기존 4개를 유지**하고, 이번 후보 4개는 `PROPOSED`로만 남긴다. `information-signal`의 사용 0건은 원리 목록을 균등 배분하지 말아야 한다는 근거다.
5. **모듈 본문(`body`)과 모듈 `source_ids`는 Phase 2 초반에 결정**하는 편이 좋다. 생명과학 설명은 `learner_prompt`만으로는 안내문과 설명문이 섞인다.
6. **활동 데이터를 7개 실험 모듈에 모두 붙인다.** 이번에는 4개만 예시로 만들었고, 나머지는 구조 검증상 문제가 없지만 교육 콘텐츠로는 빈 곳이다.

### 10-2. 미결정 사항 (소유자 결정 필요)

| # | 질문 | 선택지 | 이 파일럿의 임시 처리 | 권고 |
| --- | --- | --- | --- | --- |
| Q-A | 과정(명반응·해당과정 등)을 `PRINCIPLE`로 둘 것인가, `PROCESS`를 신설할 것인가 | (a) PRINCIPLE 유지 (b) PROCESS 추가 (c) PRINCIPLE+`FRONTIER` 허용 | (a) | (b) 또는 (c). 화면·검색에서 과정을 구분할 필요가 있으면 (b) |
| Q-B | 과정 순서·공급 관계를 새 유형으로 만들 것인가 | (a) 만들지 않음 (b) `SUPPLIES` (c) `PRECEDES` (d) 둘 다 | 만들지 않음(문장으로 서술) | (d). 생명과학 확장의 핵심 |
| Q-C | 조절·장소·현상 간 관계를 어디까지 허용할 것인가 | (a) 현행 6종 유지 (b) `REGULATES`만 (c) `REGULATES`+`OCCURS_IN` (d) +현상 관계 | 현행 6종 | (c)부터 단계적 |
| Q-D | `secondary_domains` 상한 | (a) 2 유지 (b) 3 (c) `expansion_domains` 분리 | 2(광합성·호흡의 지구 영역은 미기재) | (b) 또는 (c) |
| Q-E | Edge `conditions`의 의미 | (a) 출처 ID 배열 (b) 조건 문자열/객체 | 빈 배열 | (b) |
| Q-F | 모듈 본문 `body` 신설 | (a) 현행 `learner_prompt` (b) `body` 추가 | (a) | (b) |
| Q-G | 광합성·세포 호흡을 `phenomenon`으로 둘 것인가 | (a) 현행 (b) `process` 데이터 유형 신설 | (a) | (a) 유지 + Q-A로 보완 |
| Q-H | 교차 원리 후보 4개 등록 | (a) 등록 (b) 보류 (c) 일부만 | 미등록 | (b) 보류, Phase 2 데이터로 재검증 |

### 10-3. 완료·미완료 정리

- **완료**: 7주제 데이터 구축, 7종 자동 검증, 기존 검증기 회귀, 보호 대상 무변경 확인, 과학적 정확성 1차 검토, 10개 항목 보고서.
- **미완료·이월**: 활동 데이터 3건 추가, 교과서 쪽수 확정, Q-A~Q-H 결정, `REVIEW_PENDING` 전이(과학 검토 2차).

---

## 부록 A. 파일 목록

```text
phase1-universality-pilot/
  README.md
  check_domains.py
  mechanics/phen-free-fall.json, phen-force-and-motion.json
  mechanics/concepts/ (12), activities/ (2), edges/mechanics-edges.json (15)
  thermal-energy/phen-boiling.json, phen-thermal-equilibrium.json, phen-thermal-expansion.json
  thermal-energy/concepts/ (14), activities/ (1), edges/thermal-energy-edges.json (20)
  life-science/phen-photosynthesis.json, phen-cellular-respiration.json
  life-science/concepts/ (16), activities/ (1), edges/life-science-edges.json (15)
  shared/concepts/ (6), shared/edges/cross-domain-edges.json (4), shared/sources/sources.json (8)
  reports/REPORT.md
```

## 부록 B. 재현

```bash
python3 phase1-universality-pilot/check_domains.py       # 7검사 PASS
python3 pilot/validate_pilot.py                           # 기존 5검사 PASS
python3 pilot/negative_tests.py                           # 음성 17건 검출 PASS
git diff --stat HEAD -- 00_START_HERE.md 01_PROJECT_CHARTER.md 02_MASTER_DESIGN.md \
  03_DECISION_LOG.md 04_ROADMAP.md 05_AI_WORK_RULES.md 06_DATA_SCHEMA.md \
  07_CONTENT_STANDARDS.md 08_CHANGELOG.md 09_TASK_BOARD.md 10_PHASE1_DATA_DESIGN.md \
  pilot/rainbow pilot/reusability pilot/schema pilot/validate_pilot.py pilot/negative_tests.py
# → 출력 없음(변경 0건)
```
