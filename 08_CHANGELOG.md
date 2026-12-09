# SCIENCE UNIVERSE — CHANGELOG

- **문서명**: `08_CHANGELOG.md`
- **버전**: 1.4
- **문서 상태**: `REVIEWED`
- **작성일**: 2026-12-08
- **최종 수정일**: 2026-12-09
- **프로젝트 소유자**: pjk5411

---

## 1. 목적

이 문서는 SCIENCE UNIVERSE 프로젝트의 주요 변경 이력을 기록한다.

설계, 데이터, 콘텐츠, 코드, UI 및 기술 구조의 변경 사항을 시간순으로 관리한다.

변경 이력을 유지하여 언제 무엇이 바뀌었는지, 왜 바뀌었는지 추적할 수 있도록 한다.

## 2. 기록 원칙

- 중요한 변경은 반드시 기록한다.
- 기존 기록을 임의로 삭제하지 않는다.
- 변경 날짜를 기록한다.
- 변경 이유를 기록한다.
- 영향을 받는 파일을 기록한다.
- 승인 여부를 표시한다.
- 제안과 실제 적용을 구분한다.

## 3. 변경 유형

| 유형 | 의미 |
| --- | --- |
| `DESIGN` | 전체 설계 변경 |
| `DATA` | 데이터 구조 변경 |
| `CONTENT` | 과학 콘텐츠 변경 |
| `UI` | 화면 및 사용자 경험 변경 |
| `CODE` | 기능 및 코드 변경 |
| `FIX` | 오류 수정 |
| `DOCS` | 문서 변경 |
| `SECURITY` | 보안 및 개인정보 관련 변경 |
| `PERFORMANCE` | 성능 개선 |

## 4. 변경 상태

변경 상태는 결정 상태와 다른 체계다. 값 앞에 `CHG-`를 붙여 결정 상태와 구분한다.

- `CHG-PROPOSED`: 변경 제안
- `CHG-APPROVED`: 변경 승인 (적용 전)
- `CHG-IMPLEMENTED`: 실제 반영
- `CHG-VERIFIED`: 반영 후 검증 완료
- `CHG-REJECTED`: 변경 기각

승인과 구현은 서로 다른 단계다. 접두어 없는 `APPROVED`·`REJECTED`는 이 문서에서 쓰지 않는다.

## 5. 기록 형식

각 변경은 다음 구조로 기록한다.

```markdown
### YYYY-MM-DD — 변경 제목

- 변경 ID:
- 유형:
- 상태:
- 작성자:
- 승인자:
- 관련 결정 ID:

#### 변경 내용
무엇이 변경되었는가?

#### 변경 이유
왜 변경이 필요한가?

#### 영향 파일
어떤 파일에 영향을 주었는가?

#### 검증 결과
어떤 방식으로 확인했는가?

#### 후속 작업
추가로 필요한 작업은 무엇인가?
```

## 6. 변경 기록

### 2026-12-08 — 프로젝트 기준 문서 구축

- **변경 ID**: `LOG-001`
- **유형**: `DOCS`
- **상태**: `CHG-IMPLEMENTED`
- **작성자**: ChatGPT (초안), 피클 (저장소 반영)
- **승인자**: 미정 (문서 최종 승인 대기)
- **관련 결정 ID**: D-024

#### 변경 내용

SCIENCE UNIVERSE의 공식 기준 문서 체계를 구축했다.

대상 문서:

- `00_START_HERE.md`
- `01_PROJECT_CHARTER.md`
- `02_MASTER_DESIGN.md`
- `03_DECISION_LOG.md`
- `04_ROADMAP.md`
- `05_AI_WORK_RULES.md`
- `06_DATA_SCHEMA.md`
- `07_CONTENT_STANDARDS.md`
- `08_CHANGELOG.md`
- `09_TASK_BOARD.md`

#### 변경 이유

장기 프로젝트에서 AI 간 설계 일관성과 작업 연속성을 유지하기 위해서다.

#### 영향 파일

위 10종 전체.

#### 검증 결과

10종 모두 `main` 브랜치에 업로드된 것을 커밋 이력으로 확인했다(`4b20691`~`0cc2e5f`). 문서 내용의 최종 승인은 아직 받지 않았다.

#### 후속 작업

문서 간 교차 검토와 1차 정비(`LOG-002`), 소유자의 핵심 기준 최종 승인.

### 2026-12-09 — 기준 문서 10종 1차 정비 (교차 검토 반영)

- **변경 ID**: `LOG-002`
- **유형**: `DOCS`, `DESIGN`
- **상태**: `CHG-IMPLEMENTED`
- **작성자**: 피클
- **승인자**: pjk5411 (정비 원칙 4가지 승인, 2026-12-09)
- **관련 결정 ID**: D-001~D-026, D-023(역할 갱신)
- **참고**: 교차 검토 결과는 저장소 밖 산출물(교차 검토 보고)로 두고, 저장소에는 결과만 반영했다.

#### 변경 내용

교차 검토에서 확인된 ① 충돌 15건을 다음 네 가지 원칙으로 정비했다.

1. **AI 역할 통일**: `00` §10, `03` D-023, `05` §5, `08` §9를 같은 구성으로 맞췄다. 피클=총괄기획·저장소·배포·실기기/화면 검증, 클로드=기술 설계·구현·테스트 지원, 챗지피티=과학·교육 초안·자문, 제미나이=독립 비평·오류 탐색, 소유자=방향 결정·최종 승인. `00`에서 누락되었던 피클을 추가하고, 클로드에게 있던 저장소 작업을 피클로 옮겼다.
2. **결정 상태·승인 기록 정리**: `03`에 결정 현황 요약표(§3)와 승인 기록 규칙(§2-1)을 넣고, 큰 원칙·구조와 첫 현상 무지개를 `APPROVED`(승인자 `pjk5411`, 승인일 2026-12-09)로 기록했다. D-008·D-009·D-011·D-012·D-013·D-021은 `NEEDS_REVIEW`로 낮췄다. D-008 검토 사항에 지구과학(대기·해양·지권·천체) 배치를 명시했다.
3. **정본 기준 통일**: 10종 헤더를 `문서명`·`버전`·`문서 상태`·`작성일`·`최종 수정일`·`프로젝트 소유자`로 통일하고(버전 1.1), 문서 상태는 검수 상태 어휘만 쓰도록 분리했다. `00` §12에 결정 상태 `SUPERSEDED`를 보완하고 두 어휘를 나눴다. `02`의 밑줄 ID를 하이픈 ID로 바꾸고(`matter-microscopic`, `force-motion`, `field-wave-em`, `energy-thermal`, `life-complex-system`), `levels`→`level_content`, `name`→`title`, PHASE 1~6→Phase 0~7로 정리했다. `06`에 영역 enum(§5), ID·대소문자 규칙(§4), 6수준 `level_content`(§14), `07` 요구 필드(관찰·심층확장·오개념 4요소·비유 범위/한계·출처 기관/DOI), 폴더 구조(§15)를 넣었다.
4. **현황 동기화**: `01` §11, `04` §3, `09` §5를 실제 상태(10종 업로드·교차 검토·1차 정비 완료, 핵심 기준 최종 승인은 소유자 확인 대기)로 맞췄다.

#### 변경 이유

문서마다 다른 역할·상태·ID·필드·단계 번호가 후속 작업을 잘못 이끌고 있었다. Phase 1 데이터 구조 착수 전에 기준을 하나로 모으기 위해서다.

#### 영향 파일

`00_START_HERE.md`, `01_PROJECT_CHARTER.md`, `02_MASTER_DESIGN.md`, `03_DECISION_LOG.md`, `04_ROADMAP.md`, `05_AI_WORK_RULES.md`, `06_DATA_SCHEMA.md`, `07_CONTENT_STANDARDS.md`, `08_CHANGELOG.md`, `09_TASK_BOARD.md`.

#### 검증 결과

① 충돌 15건을 항목별로 다시 대조해 모두 해소 또는 명시적 미확정 처리했음을 확인했다. 결정 상태 집계(APPROVED 20, NEEDS_REVIEW 6)와 `02` §16 표가 일치하는지, 세 문서(`00` §8, `02` §9-3, `06` §15)의 폴더 목록이 같은지, ID 표기(밑줄 없음)가 남아 있지 않은지 기계적으로 확인했다. 남은 항목은 `09_TASK_BOARD.md` §13에 적었다.

#### 후속 작업

소유자의 핵심 기준 최종 승인, D-008·D-009 결정(지구과학 배치 포함), 데이터 스키마 세부 필드 확정(Phase 1).

### 2026-12-09 — 결정 상태 정정 (`APPROVED` 6건만 유지)

- **변경 ID**: `LOG-003`
- **유형**: `DOCS`
- **상태**: `CHG-IMPLEMENTED`
- **작성자**: 피클
- **승인자**: pjk5411 (상태 정정 지시, 2026-12-09)
- **관련 결정 ID**: D-001~D-026

#### 변경 내용

`03_DECISION_LOG.md`의 결정 상태를 소유자 지시대로 정정했다.

- `APPROVED` 유지 6건: D-001, D-002, D-003, D-023, D-024, D-025 (승인자 `pjk5411`, 2026-12-09).
- `APPROVED` → `NEEDS_REVIEW` 14건: D-004, D-005, D-006, D-007, D-010, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-022, D-026. 승인 기록을 `**검토 요청**: pjk5411 (결정 대기)`로 바꾸고, 결정 내용·제안 내용·검토 사항은 삭제하지 않고 그대로 보존했다.
- 기존 `NEEDS_REVIEW` 6건(D-008, D-009, D-011, D-012, D-013, D-021)은 그대로 두었다. 집계는 `APPROVED` 6건, `NEEDS_REVIEW` 20건, `PROPOSED` 0건이다.
- `§2`·`§2-1`에 `NEEDS_REVIEW`는 기존 설계를 부정한다는 의미가 아니라 최종 사용자 승인이 아직 확인되지 않았다는 의미임을 명시했다.
- D-020은 첫 대표 현상을 '무지개'와 '비 오는 날' 두 후보로 비교 검토한 뒤 결정하도록 기록했다.
- `02_MASTER_DESIGN.md` §16 미확정 표와 `09_TASK_BOARD.md` §13의 상태 인용을 6/20 집계에 맞췄다. 설계 내용은 바꾸지 않았다.
- `03` §3 결정 현황 요약표의 26건 상태와 승인자·승인일 열, 집계 문구를 같은 값으로 맞췄다.

#### 변경 이유

이전 정비(`LOG-002`)에서 큰 원칙·구조 항목을 일괄 `APPROVED`로 올렸으나, 소유자가 실제로 승인한 범위는 D-001·D-002·D-003·D-023·D-024·D-025의 6건뿐이었다. 승인되지 않은 항목이 승인된 것처럼 인용되는 것을 막기 위해서다.

#### 영향 파일

`03_DECISION_LOG.md`, `02_MASTER_DESIGN.md`, `09_TASK_BOARD.md`, `08_CHANGELOG.md`.

#### 검증 결과

`03` §3 요약표와 각 결정 본문의 `상태`·`승인`/`검토 요청` 표기를 기계적으로 대조해 26건 모두 일치(`APPROVED` 6, `NEEDS_REVIEW` 20)하는 것을 확인했다. `02` §16과 `09` §13의 상태 인용도 같은 값으로 맞췄다. Phase 0은 여전히 최종 승인 전 상태(`REVIEW_PENDING`)로 두었다.

#### 후속 작업

소유자의 최종 승인, D-020 후보(무지개·비 오는 날) 비교 검토, D-008·D-009 결정.

### 2026-12-09 — 1·2라운드 13건 및 D-011 수정안·D-012 보강안 승인 반영

- **변경 ID**: `LOG-004`
- **유형**: `DOCS`, `DESIGN`
- **상태**: `CHG-IMPLEMENTED`
- **작성자**: 피클
- **승인자**: pjk5411 (1라운드 7건·2라운드 6건·D-011 수정안·D-012 보강안 승인, 2026-12-09)
- **관련 결정 ID**: D-004, D-005, D-006, D-007, D-010, D-011, D-012, D-014, D-015, D-016, D-017, D-018, D-019, D-022, D-026

#### 변경 내용

소유자가 직접 승인한 15건을 `03_DECISION_LOG.md`에 반영했다.

- `APPROVED` 15건 추가(승인자 `pjk5411`, 2026-12-09): 1라운드 D-004·D-005·D-006·D-014·D-015·D-022·D-026, 2라운드 D-007·D-010·D-016·D-017·D-018·D-019. 기존 6건과 합쳐 21건이 `APPROVED`가 되었다.
- **D-011 수정안 확정**: 일률 3단계 제약을 제거하고 '공통 탐험 원칙(현상에서 출발하기·이해하고 탐구하기·연결하고 확장하기) + 현상별 맞춤 탐험 경로'로 개편했다. 고정 순서가 아닌 설계 원칙이며, 현상 특성에 따라 모듈 선택·분기·시뮬레이션·타 분야 연결을 자유롭게 구성하고 데이터 구조는 모듈 추가·삭제·순서 변경을 지원한다. 기존 제안과 검토 사항은 이력으로 보존했다.
- **D-012 보강안 확정**: 6수준(유아·초등·중등·고등·대학·심화) 데이터 구조 지원을 유지하고, 추가 원칙(모든 현상에 6수준 필수 제작 아님·순차 제작, 같은 개념을 수준별로 다르게 설명, 학습 수준과 실제 나이를 고정 일치시키지 않음)을 포함해 기록했다.
- **D-013은 `NEEDS_REVIEW` 유지·보강**: 기존 3모드를 보류하고 대안 3가지 중 ③ '단순 기본 화면 + 원하는 깊이로 확장'을 유력 후보로 두고 프로토타입 검증 시까지 보류한다고 명시했다.
- `02` §5-3·§6-1·§6-3과 `07` §3의 3단계 고정 서술을 D-011·D-012·D-013 상태에 맞게 고쳤고, `00`·`01`·`06`에 남아 있던 옛 인용 태그(D-013 `PROPOSED`, D-014·D-017·D-018·D-019·D-022의 `APPROVED` 인용, D-020 `APPROVED` 인용)를 현재 상태와 맞췄다.

#### 변경 이유

`LOG-003`으로 6건만 승인 상태로 두었으나, 소유자가 1·2라운드 13건과 D-011·D-012 수정안을 직접 승인했다. 승인된 항목이 `NEEDS_REVIEW`로 남아 후속 작업의 근거가 흐려지는 것을 막기 위해서다.

#### 영향 파일

`03_DECISION_LOG.md`, `02_MASTER_DESIGN.md`, `00_START_HERE.md`, `01_PROJECT_CHARTER.md`, `06_DATA_SCHEMA.md`, `07_CONTENT_STANDARDS.md`, `09_TASK_BOARD.md`, `08_CHANGELOG.md`.

#### 검증 결과

`03` §3 요약표 26행과 각 결정 본문의 `상태`·`승인`/`검토 요청` 줄을 기계적으로 대조해 `APPROVED` 21건·`NEEDS_REVIEW` 5건으로 완전 일치함을 확인했다. `02` §16과 `09` §13의 상태 인용도 같은 값으로 맞췄다. 결정 내용과 검토 사항은 삭제하지 않았다.

#### 후속 작업

4라운드(D-008 5대 영역·지구과학 배치, D-009 교차 원리, D-020 첫 현상, D-021 남은 후보) 결정. Phase 0은 `REVIEW_PENDING` 유지.

### 2026-12-09 — 4라운드 3건 승인 및 D-021 보류 반영 (6대 과학 영역·4대 교차 원리·첫 현상 무지개)

- **변경 ID**: `LOG-005`
- **유형**: `DOCS`, `DESIGN`
- **상태**: `CHG-IMPLEMENTED`
- **작성자**: 피클
- **승인자**: pjk5411 (D-008·D-009·D-020 승인, D-021 보류 결정, 2026-12-09)
- **관련 결정 ID**: D-008, D-009, D-020, D-021

#### 변경 내용

- **D-008 `APPROVED` → 6대 과학 영역**: 기존 5대 영역에 여섯 번째 영역 **`earth-space`(지구와 우주)** 를 더해 확정했다. 명칭은 '지구와 우주'로 한다('지구·우주와 계'가 아니다). 지구와 우주는 독립 영역이되 다른 영역과 자유롭게 연결하고, 6대 영역은 지식을 가두는 분류가 아니라 탐색 출발점으로 쓴다. 기존 5대 영역과의 중복·경계 문제는 계속 검토한다.
- **D-009 `APPROVED`**: 규모와 비례, 보존과 대칭, 시스템과 창발, 정보와 신호 4가지를 교차 원리의 초기 체계로 승인했다. 강제 배정하지 않고 연결 도구로 쓰며 추후 새 원리를 추가할 수 있다.
- **D-020 `APPROVED`**: 첫 번째 MVP 현상으로 **무지개**를 확정했다. '비 오는 날'은 두 번째 MVP 후보로 유지한다. 무지개로 현상 탐색·개념 연결·수준별 설명·탐구 활동·다른 현상 확장까지 Vertical Slice를 검증한다.
- **D-021 `DEFERRED`**: 무지개를 제외한 나머지 현상 후보의 포함 여부·순서는 무지개 MVP의 제작·검증 완료 시점에 재검토한다.
- `00`·`02`·`06`의 `5대 과학 영역` 표기와 `primary_domain` enum을 `earth-space`를 포함한 6개 값으로 일관되게 바꿨다(`00` §4, `02` §3-1, `06` §5). `04`·`09`의 `5대` 표기와 D-008·D-009 미확정 전제도 6대·확정 전제로 고쳤다.
- `03` §2-1·§3·§12, `02` §16, `09` §13을 최종 집계(**`APPROVED` 24건, `NEEDS_REVIEW` 1건, `DEFERRED` 1건**)로 맞췄다. Phase 0 `문서 상태`는 `REVIEW_PENDING` 유지.

#### 변경 이유

지구과학이 어느 영역에도 들어가지 않던 문제를 여섯 번째 영역으로 해결하고, 첫 MVP 현상과 교차 원리 기준을 확정해 Phase 1 데이터 구조 착수의 전제를 마련하기 위해서다.

#### 영향 파일

`03_DECISION_LOG.md`, `02_MASTER_DESIGN.md`, `00_START_HERE.md`, `01_PROJECT_CHARTER.md`, `04_ROADMAP.md`, `06_DATA_SCHEMA.md`, `07_CONTENT_STANDARDS.md`, `09_TASK_BOARD.md`, `08_CHANGELOG.md`.

#### 검증 결과

`03` §3 요약표 26행과 각 결정 본문을 대조해 `APPROVED` 24건(D-001~012, D-014~020, D-022~026), `NEEDS_REVIEW` 1건(D-013), `DEFERRED` 1건(D-021)로 일치함을 확인했다. 10종 문서에서 `5대 과학 영역` 표기가 남아 있지 않은지, `primary_domain` enum이 6개 값으로 같은지, `00`·`01`·`06`에 옛 `APPROVED`/`PROPOSED` 인용 태그가 남아 있지 않은지 검색으로 확인했다.

#### 후속 작업

Phase 1에서 6대 영역 간 중복·경계 규칙, 관계 유형·방향 값 집합, category 목록, 탐험 모듈 구조를 확정한다. D-013 화면 모드는 프로토타입 검증 후 결정하고, D-021은 무지개 MVP 완료 후 재검토한다.

### 2026-12-09 — Phase 0 최종 승인(REVIEWED) 및 Phase 1 전환

- **변경 ID**: `LOG-006`
- **유형**: `DOCS`
- **상태**: `CHG-VERIFIED`
- **작성자**: 피클
- **승인자**: pjk5411 (Phase 0 핵심 기준 최종 승인, 2026-12-09)
- **관련 결정 ID**: D-001~D-026 상태 유지(변경 없음)

#### 변경 내용

- 소유자가 10종 기준 문서를 최종 승인함에 따라 `00`~`09` 10종 문서 헤더의 `문서 상태`를 `REVIEW_PENDING` → `REVIEWED`로 전환하고 `최종 수정일`을 2026-12-09로 맞췄다.
- `01` §11 상태 표를 10종 모두 `REVIEWED`로, 본문과 불릿을 '최종 승인 완료·Phase 0 완료·Phase 1 착수'로 갱신했다.
- `04` §3 작업 항목의 `핵심 기준 최종 승인`을 체크(`[x]`)하고, 완료 조건의 `문서 상태` 표기를 `REVIEWED`로, `남은 조건`을 '없음'으로 고쳤다. §12 `현재 진행 단계`를 `Phase 1 — 지식 구조 설계`로 바꾸고 우선순위에서 '핵심 기준 최종 승인'을 뺐다. §4 Phase 1에 선행 확정 4건을 명시했다.
- `09` §4 현재 프로젝트 상태를 `Phase 0 완료 · Phase 1(지식 구조 설계) 착수`로, §5 `핵심 기준 최종 승인`을 `BLOCKED` → `DONE`으로 바꿨다. §6 Phase 1 표는 6대 영역 간 경계·중복 규칙·관계 유형·방향·`category` 목록·`modules` 배열 스키마를 `READY`, `modules` 스키마를 첫 작업으로 `IN_PROGRESS`, JSON Schema·ID 규칙·활동 규격을 `READY`로 현실화하고 선행 확정 순서를 적었다. §14 현재 최우선 작업에서 승인 항목을 빼고 Phase 1 확정 항목을 1순위로 올렸다.
- `00` §12의 '10종 모두 `REVIEW_PENDING`' 서술을 승인 사실과 `REVIEWED`로 고쳤다.
- `03_DECISION_LOG.md`의 결정 26건 상태(`APPROVED` 24건 / `NEEDS_REVIEW` 1건 `D-013` / `DEFERRED` 1건 `D-021`)는 이번 변경에서 건드리지 않았다.

#### 변경 이유

소유자가 Phase 0 기준 문서 10종을 최종 승인했으므로, 문서 검수 상태와 단계 현황을 실제 승인 상태에 맞춰 Phase 0을 닫고 Phase 1을 시작하기 위해서다.

#### 영향 파일

`00_START_HERE.md`, `01_PROJECT_CHARTER.md`, `02_MASTER_DESIGN.md`, `03_DECISION_LOG.md`, `04_ROADMAP.md`, `05_AI_WORK_RULES.md`, `06_DATA_SCHEMA.md`, `07_CONTENT_STANDARDS.md`, `08_CHANGELOG.md`, `09_TASK_BOARD.md`.

#### 검증 결과

10종 문서 헤더의 `문서 상태`가 모두 `REVIEWED`인지 파일별로 확인했고, 문서 상태를 서술하는 위치(`00` §12, `01` §11, `04` §3·§12, `09` §4·§5)에 `REVIEW_PENDING`·'확인 대기'·`BLOCKED` 잔존이 0건임을 검색으로 확인했다(남은 `REVIEW_PENDING`은 검수 상태 어휘 정의와 과거 이력 기록뿐이다). `03` §3 요약표 26행을 다시 집계해 `APPROVED` 24건·`NEEDS_REVIEW` 1건·`DEFERRED` 1건이 그대로 유지됨을 확인했다.

#### 후속 작업

Phase 1 선행 확정 4건(6대 영역 간 경계·중복 규칙, 관계 유형·방향 값 집합, 개념 `category` 목록, `modules` 배열 스키마·JSON Schema)을 순서대로 논의해 확정하고 `06_DATA_SCHEMA.md`·`03_DECISION_LOG.md`에 반영한다.

### 2026-12-09 — Phase 1 최종 결정 반영 및 회귀 검증 (`06` v1.2)

- **변경 ID**: `LOG-007`
- **유형**: `DESIGN`, `DATA`, `CONTENT`, `DOCS`
- **상태**: `CHG-VERIFIED`
- **작성자**: 피클
- **승인자**: pjk5411 (Phase 1 미결정 4건 및 과학적 수정 최종 결정, 2026-12-09)
- **관련 결정 ID**: D-027, D-028, D-029, D-030, D-031 (`APPROVED`)

#### 변경 내용

**문서**

- `06_DATA_SCHEMA.md` **v1.2**: 현상 구조를 `modules` 배열로 교체하고 고정 3필드(`observation`·`core_mechanism`·`deep_dive`)를 폐기했다(§6). 현상 선택 필드 `observation_conditions`·`safety_notes`를 신설하고 의미 차이를 표로 분리했다(§6-2). 교차 원리 레지스트리 구조(`id`·`name`·`definition`·`status`)를 §5-1에 추가했다. `category` 6종을 정의·판정 기준표와 함께 확정했다(§7). Edge 6종·방향 자동 규칙·`EXPLAINS` `concept → phenomenon` 전용·`activity`/`curriculum_path` 끝점 금지를 확정하고, §10 예시를 `edge-refraction-rainbow`로 고쳤다(C-01). §17 자동 검증 목록과 §18 미확정 항목도 갱신했다.
- `07_CONTENT_STANDARDS.md` **v1.2**: §3-4에 `07` §3 세 원칙 ↔ `principle_tag`·모듈 유형 대응표를 추가하고, 고정 3필드 대응 서술을 폐기했다.
- `10_PHASE1_DATA_DESIGN.md` **v0.2**: 머리말에 "스키마 정본은 `06`, 이 문서는 설계 기록"을 명시했다(D-029). Edge 목록(12→8건), `category` 판정표(은퇴·대체 노드 표시), 미결정 10-1·10-4·10-5·10-10의 확정 결과, 충돌 처리표(C-01~C-10), 검증 결과, 다음 단계를 실제 반영 결과로 갱신했다.
- `03_DECISION_LOG.md`: D-027~D-031을 추가하고 요약표·승인 집계를 `APPROVED` 29건/31건으로 갱신했다.
- `09_TASK_BOARD.md`: Phase 1 항목 상태와 최우선 작업을 반영 결과에 맞췄다.
- `00_START_HERE.md` §11, `05_AI_WORK_RULES.md` §2: 10종 기준 문서 목록은 유지하고, `10`번 문서가 설계 기록이며 스키마 정본이 아님을 짧게 안내했다.

**데이터·검증**

- `pilot/rainbow/phen-rainbow.json`: `observation_conditions`(태양 고도·물방울 존재·소나기/폭포/분무기)와 `safety_notes` 추가. `mod-rainbow-observe`가 `concept-atmospheric-water-droplet`을 참조하도록 교체. `mod-rainbow-droplet-path`·`mod-rainbow-secondary-bow`의 `learner_prompt`에 은퇴 개념의 설명을 이관하고, `mod-rainbow-droplet-path`의 `concept_ids`에서 `concept-droplet-ray-path`·`concept-total-internal-reflection`을 제거. `mod-rainbow-secondary-bow`에서 `concept-droplet-ray-path` 제거.
- 노드: `concept-droplet-ray-path`·`concept-rain-shower` 파일 삭제, `concept-atmospheric-water-droplet` 추가. 삭제 사유와 이관 위치는 `pilot/rainbow/archive/ARCHIVE.md`에 기록.
- Edge: 5건 삭제(`edge-droplet-ray-path-angular-radius`, `edge-droplet-ray-path-refraction`, `edge-droplet-ray-path-reflection`, `edge-refraction-droplet-ray-path`, `edge-wavelength-refractive-index`), 1건 추가(`edge-reflection-rainbow`), `edge-refraction-rainbow`·`edge-dispersion-rainbow`·`edge-wave-theory-rainbow`에 담당 역할 명시.
- 개념: `concept-dispersion`에 매질의 전자기적 응답과 파장 의존성을 명시하고 오개념 1건 추가. `concept-wave-theory`를 과잉무지개 간섭 중심으로 고치고 "띠 폭 = 회절" 단정을 제거. `concept-total-internal-reflection`·`concept-reflection`에 역할·분리 메모 추가.
- 활동·경로: `activity-droplet-path-model`·`activity-rainbow-angle-measure`에서 은퇴 개념 참조 제거(각도 활동에는 `concept-dispersion` 추가), `path-university-optics`의 노드를 `concept-snell-law`·`concept-reflection`으로 교체.
- `pilot/rainbow/cross-principles.json`: `{id, name, definition, status}` 구조로 공식화, 4개 항목 `PROPOSED` 유지.
- `pilot/reusability/`: 5개 현상 모두에 `observation_conditions`·`safety_notes` 추가(일식·번개는 안전 안내 3건).
- `pilot/schema/phase1.schema.json` v0.2: 새 필드, `crossPrinciple`/`crossPrincipleRegistry`, `EXPLAINS`·방향 조건부(`if/then`) 규칙 추가.
- `pilot/validate_pilot.py`: 교차 원리 레지스트리, `observation_conditions`·`safety_notes`, `EXPLAINS` `concept → concept` 차단, 고아 노드 검사를 추가.
- `pilot/negative_tests.py` 신규: 검증기 탐지력 음성 테스트 17종.
- `pilot/reports/01~04`: 이번 수정·재검증 결과로 최신화.

#### 변경 이유

소유자가 2026-12-09 미결정 4건(파장→굴절률, 각반경 연결, 소나기 대체, 교차 원리)과 과학적 수정(전반사 분리, 과잉무지개 간섭, 파동 이론 범위)을 최종 결정했다. 파일럿에만 있던 규칙을 `06` 정본으로 흡수하고, JSON Schema·검증기를 같은 규칙으로 맞춰 회귀를 확인하기 위해서다.

#### 영향 파일

`06_DATA_SCHEMA.md`, `07_CONTENT_STANDARDS.md`, `10_PHASE1_DATA_DESIGN.md`, `03_DECISION_LOG.md`, `08_CHANGELOG.md`, `09_TASK_BOARD.md`, `00_START_HERE.md`, `05_AI_WORK_RULES.md`, `pilot/**`.

#### 검증 결과

- `python3 pilot/validate_pilot.py`: 5대 검사 전부 **PASS**, 오류 0건(노드 40 · Edge 17 · 모듈 33 · category 6종).
- `python3 pilot/negative_tests.py`: 음성 테스트 **17/17 검출**, 미검출 0건.
- 기존 5종 재사용성 파일럿(번개·오로라·일식·메아리·자석) 회귀 **PASS**, 무지개 전용 예외 필드 0건.

#### 후속 작업

역학(자유낙하·힘과 운동)·열·에너지(끓음·열평형·열팽창)·생명과학(광합성·세포 호흡) 파일럿을 추가해 `category`·Edge 규칙이 다른 분야에서도 성립하는지 검증한다. 교차 원리 최종 목록, 대상(OBJECT) 영역 판정 기준, `body` 필드, 폴더 이름은 미결정으로 남긴다.

### 2026-12-09 — Phase 1 후속 설계 Q-A~Q-E 일괄 반영 (`06` v1.3)

- **변경 ID**: `LOG-008`
- **유형**: `DATA`, `CODE`, `DOCS`, `CONTENT`
- **상태**: `CHG-VERIFIED`
- **작성자**: 피클
- **승인자**: pjk5411 (Phase 1 후속 설계 결정 Q-A~Q-E 최종 승인, 2026-12-09)
- **관련 결정 ID**: D-032 (`APPROVED`), D-027·D-028 보완

#### 변경 내용

**문서**

- `06_DATA_SCHEMA.md` **v1.3**: `category` 7종에 `PROCESS`를 추가하고 3대 필수 조건·판정표를 넣었다(§7). `PRINCIPLE`·`LAW` 정의를 보완하고 `LAW`의 식 필수 규칙을 보존·방향 제약까지 허용하도록 완화했다. Edge 유형을 8종으로 늘리고 `PRECEDES`·`REGULATES`의 정의·사용 규칙을 §10-1에 추가했다. `secondary_domains` 상한을 3개로 바꿈(§5·§6-1). §17 검증 목록과 §18 미확정 항목( `PROCESS`·`PRINCIPLE` 경계, `REGULATES` 예시 범위)을 갱신했다.
- `03_DECISION_LOG.md` **v1.3**: D-032를 추가하고 승인 집계를 `APPROVED` 30건/32건으로 갱신했다.
- `02_MASTER_DESIGN.md`·`09_TASK_BOARD.md`: 관계 유형 6종·`category` 6종·보조 영역 2개 표기를 8종·7종·3개로 맞췄다.

**스키마·검증기**

- `pilot/schema/phase1.schema.json` **v0.3**: `category` enum에 `PROCESS`, `relation_type`에 `PRECEDES`·`REGULATES`, `secondary_domains` `maxItems` 3(현상·개념 두 곳), `conditions`를 비어 있지 않은 문자열 배열로 정정.
- `pilot/validate_pilot.py`: `PRECEDES` 양 끝점 `PROCESS` 검사·순환 사이클 검지·Edge `conditions` 문자열 배열 검사(607행 버그 수정)·보조 영역 상한 3개·`category` 7종 검사·`LAW` 완화 반영.
- `pilot/negative_tests.py`: 보조 영역 상한 사례를 3개→4개로 고치고, `conditions` 타입·`PRECEDES` 끝점·`PRECEDES` 순환·`REGULATES` 방향·`category` enum 음성 테스트 6건과 양성 테스트 2건을 추가.
- `phase1-universality-pilot/check_domains.py`: 같은 규칙(7종 `category`, 8종 Edge, 상한 3개, `conditions`·`PRECEDES` 검사)을 직접 검사에도 반영.

**데이터**

- `PROCESS`로 재분류한 개념 18개(이 중 7개는 정의의 "현상·작용·상태 변화"를 "과정"으로 정정):
  - 생명과학: `concept-light-reaction`, `concept-calvin-cycle`, `concept-glycolysis`, `concept-citric-acid-cycle`, `concept-electron-transport-chain`, `concept-homeostasis`, `concept-anaerobic-respiration`, `concept-carbon-cycle`, `concept-trophic-energy-flow`, `concept-light-absorption`
  - 열·에너지: `concept-boiling`, `concept-evaporation`, `concept-thermal-conduction`, `concept-thermal-expansion`
  - 공유·재사용성: `concept-diffusion`, `concept-charge-separation`, `concept-dielectric-breakdown`, `concept-atomic-excitation`
- `CONCEPT`로 재분류: `concept-thermal-equilibrium`(열적 상태). `MODEL` 유지: `concept-free-fall-model`.
- Edge 5건 추가: `edge-light-reaction-calvin-cycle`·`edge-glycolysis-citric-acid-cycle`·`edge-citric-acid-cycle-electron-transport-chain`(`PRECEDES`), `edge-enzyme-glycolysis`·`edge-temperature-evaporation`(`REGULATES`).
- 보조 영역 보강: `phen-photosynthesis`에 `matter-microscopic`, `phen-cellular-respiration`에 `earth-space`를 세 번째로 추가(두 현상 모두 탐험 모듈이 해당 영역 개념을 참조해 근거를 충족).

#### 변경 이유

범용성 파일럿(`phase1-universality-pilot/reports/REPORT.md`)이 지적한 G-01(`PROCESS` 부재)·G-02(과정 순서 관계 부재)·G-07(Edge `conditions` 타입 불일치)·G-08(보조 영역 2개 상한)을 소유자가 Q-A~Q-E로 확정해, 문서·스키마·검증기·데이터를 한 번에 같은 규칙으로 맞추기 위해서다.

#### 영향 파일

`06_DATA_SCHEMA.md`, `03_DECISION_LOG.md`, `08_CHANGELOG.md`, `02_MASTER_DESIGN.md`, `09_TASK_BOARD.md`, `pilot/schema/phase1.schema.json`, `pilot/validate_pilot.py`, `pilot/negative_tests.py`, `pilot/reusability/concepts/*`(3개), `phase1-universality-pilot/{life-science,thermal-energy,shared}/concepts/*`, `phase1-universality-pilot/{life-science,thermal-energy}/edges/*`, `phase1-universality-pilot/life-science/phen-*.json`(2개), `phase1-universality-pilot/check_domains.py`.

#### 검증 결과

- `python3 pilot/validate_pilot.py`: 5대 검사 전부 **PASS**, 오류 0건(노드 40 · Edge 17 · category 7종).
- `python3 pilot/negative_tests.py`: 음성 23/23 검출, 양성 2/2 통과, 실패 0건.
- `python3 phase1-universality-pilot/check_domains.py`: 7검사 전부 **PASS**(현상 7 · 개념 49 · 활동 4 · Edge 59 · 출처 11, `PROCESS` 15개).

#### 후속 작업

`PROCESS`·`PRINCIPLE` 경계 판정의 세부 기준과 `REGULATES` 인정 범위는 `06` §18 미확정으로 남긴다. `10_PHASE1_DATA_DESIGN.md`·`phase1-universality-pilot/reports/REPORT.md`·`README.md`는 이번 변경 전 상태를 기록한 설계 기록이므로 수정하지 않았다.

### 2026-12-09 — A~E 과학 검수 보완 및 `formula_required` 도입 (`06` v1.4)

- **변경 ID**: `LOG-009`
- **유형**: `DATA`, `CONTENT`, `CODE`, `DOCS`
- **상태**: `CHG-VERIFIED`
- **작성자**: 피클
- **승인자**: pjk5411 (A~E 최종 수정 계획 및 세부 조건 최종 승인, 2026-12-09)
- **관련 결정 ID**: D-033 (`APPROVED`), D-032 보완

#### 변경 내용

**문서**

- `06_DATA_SCHEMA.md` **v1.4**: §7에 `formula_required`(`LAW` 전용 `boolean`, 생략 시 `true`) 규칙표를 추가하고, `LAW` 수식 예외를 정의 키워드가 아니라 속성으로 명시하도록 바꿨다. `formula_required: false` + `equation` 존재는 검토 알림으로 구분한다. §17 검증 목록에 비-`LAW` 사용·비-boolean·수식 누락 규칙을 넣었다. §18 해소 항목에 D-033을 추가했다.
- `03_DECISION_LOG.md` **v1.4**: D-033을 추가하고 승인 집계를 `APPROVED` 31건/33건으로 갱신했다.

**스키마·검증기**

- `pilot/schema/phase1.schema.json` **v0.4**: `concept`에 선택 속성 `formula_required`(`boolean`, `default: true`)를 추가하고, `if category == "LAW" / else not required:["formula_required"]` 조건부 규칙으로 비-`LAW` 사용을 스키마 수준에서 막았다. 검증 중 발견한 루트 `oneOf` 모호성(교차 원리 레지스트리 정의가 `cross_principles`만 요구해 개념·현상도 유효해짐)을 `required: ["version", "cross_principles"]`로 바로잡았다.
- `pilot/validate_pilot.py`: `LAW_DIRECTION_HINTS` 키워드 예외 삭제. `formula_required`를 `CONCEPT_KEYS`에 넣고 `check_categories`에서 비-boolean·비-`LAW`·수식 누락을 실패로, `false`+수식 존재를 검토 알림(notes)으로 처리.
- `phase1-universality-pilot/check_domains.py`: 같은 규칙을 직접 검사에 반영(`CONCEPT_KEYS`·`LAW` 판정), 검사 2 제목을 `06 v1.4`로 갱신.
- `pilot/negative_tests.py`: 양성 테스트를 `concept-second-law`(`formula_required: false`+수식 제거)로 교체하고, `concept-second-law`(`false`+수식 존재=검토 알림) 통과 사례와 음성 테스트 2건(비-`LAW`에 `formula_required`, 비-boolean 값)을 추가.

**데이터**

- `concept-anaerobic-respiration`: `title` `"무산소 호흡"`, 정의·수준별 설명·오개념을 산소 이외 최종 전자수용체와 전자전달계를 쓰는 호흡으로 좁혔다(발효 혼용 제거). `"산소가 없으면 모든 생물이 발효만 한다"` 오개념 추가.
- `concept-fermentation` 신규(`PROCESS`): 전자전달계 없이 `NADH`를 산화해 `NAD⁺`를 재생하는 과정. 산소가 있어도 일어날 수 있음을 정의·고등/대학 수준·오개념에 명시.
- `concept-pyruvate-oxidation` 신규(`PROCESS`): 피루브산→아세틸-`CoA`, 진핵 미토콘드리아 기질/원핵 세포질, 반응 자체의 산소 미소비, 유산소 경로 연결·발효 구분.
- `pilot/reusability/concepts/concept-atomic-excitation.json`: `title`을 `"원자의 들뜸과 이완"`으로 변경(ID·참조 유지, 다른 파일·모듈에 제목 복사 사용 없음 확인).
- `concept-second-law`: `formula_required: false` 추가(기존 `ΔS_total ≥ 0` 유지).
- Edge: `edge-glycolysis-citric-acid-cycle` 삭제, `edge-glycolysis-pyruvate-oxidation`·`edge-pyruvate-oxidation-citric-acid-cycle`·`edge-glycolysis-fermentation`(`PRECEDES`) 추가. `edge-pyruvate-oxidation-cellular-respiration`(`EXPLAINS`)는 추가하지 않았다. `edge-temperature-evaporation`·`edge-enzyme-glycolysis`(`REGULATES`) 설명·조건을 보완.
- `phen-cellular-respiration`: `mod-respiration-pathway`에 `concept-pyruvate-oxidation`, `mod-respiration-anaerobic`·`mod-respiration-extension`에 `concept-fermentation` 추가. 무산소 모듈 문장에 "산소가 있어도 발효가 일어날 수 있음"을 명시.

#### 변경 이유

ChatGPT 과학 검수에서 지적된 ① 무산소 호흡과 발효의 혼용, ② `LAW` 수식 예외를 키워드로 추측하는 검증 방식의 오탐 위험과 부적절한 양성 테스트, ③ `REGULATES` 2건의 조건 서술 부족, ④ 세포 호흡 경로에서 피루브산 산화 누락을 해결하기 위해서다. 소유자가 A~E 계획과 세부 조건을 최종 승인해 반영했다.

#### 영향 파일

`06_DATA_SCHEMA.md`, `03_DECISION_LOG.md`, `08_CHANGELOG.md`, `pilot/schema/phase1.schema.json`, `pilot/validate_pilot.py`, `pilot/negative_tests.py`, `pilot/reusability/concepts/concept-atomic-excitation.json`, `phase1-universality-pilot/check_domains.py`, `phase1-universality-pilot/life-science/concepts/*`(무산소 호흡 수정·발효·피루브산 산화 신규), `phase1-universality-pilot/life-science/edges/life-science-edges.json`, `phase1-universality-pilot/life-science/phen-cellular-respiration.json`, `phase1-universality-pilot/thermal-energy/concepts/concept-second-law.json`, `phase1-universality-pilot/thermal-energy/edges/thermal-energy-edges.json`.

#### 검증 결과

- JSON Schema 검증(`jsonschema` 4.26, Draft 2020-12, `pilot/schema/phase1.schema.json` v0.4): 노드·Edge·Source·교차 원리 레지스트리 **61건 위반 0건**. 조건부 규칙은 비-`LAW`에 `formula_required`를 넣은 사본과 비-boolean 사본이 각각 실패하는지로 별도 확인했다.
- `python3 pilot/validate_pilot.py`: 5대 검사 전부 **PASS**, 오류 0건(노드 40 · Edge 17 · category 7종).
- `python3 pilot/negative_tests.py`: 음성 **25/25 검출**, 양성 **3/3 통과**, 실패 0건.
- `python3 phase1-universality-pilot/check_domains.py`: 7검사 전부 **PASS**(현상 7 · 개념 51 · 활동 4 · Edge 61 · 출처 11, `PROCESS` 17개). `concept-second-law`의 `formula_required: false` + 수식 존재는 오류가 아닌 검토 알림으로만 나온다.
- 기존 데이터 하위 호환: 무지개·재사용성 5종 회귀 PASS, 신규 필드는 선택 속성이라 기존 개념 파일 수정 없이 통과.

#### 후속 작업

중·고등 수준에서 `무산소 호흡`과 `발효`를 어디까지 나란히 다룰지(중등은 일상 발효 중심, 고등·대학은 전자수용체 유무로 구분)는 콘텐츠 작성 단계에서 정한다. `PROCESS`·`PRINCIPLE` 경계와 `REGULATES` 인정 범위는 `06` §18 미확정으로 남긴다.

## 7. 실제 변경 기록 관리

문서를 추가하거나 수정할 때 다음 사항을 구분한다.

- 문서 초안 작성
- 사용자 승인
- 저장소 반영
- 실제 기능 구현
- 테스트
- 최종 검증

문서가 작성되었다는 사실만으로 기능이 구현된 것으로 기록하지 않는다.

## 8. 버전 관리

초기에는 문서 버전을 단순하게 관리한다.

- `1.0`: 최초 작성
- `1.1`: 내용 보완
- `1.2`: 추가 개선
- `2.0`: 구조적 변경

`LOG-002` 정비로 10종 문서는 모두 `1.1`이 되었다.

실제 코드의 버전 관리와 Git 커밋 이력은 별도로 유지한다.

## 9. 변경 기록 갱신 책임

- **피클(Pickle)**: 저장소 파일 변경·커밋·배포 결과 기록, 문서 간 일관성 유지, 실기기·화면 검증 결과 기록
- **클로드(Claude)**: 기술 구현 및 코드 변경 사항 보고(커밋은 피클이 수행)
- **챗지피티(ChatGPT)**: 과학·교육 콘텐츠 초안과 자문 내용 보고
- **제미나이(Gemini)**: 검토 결과와 오류 발견 사항 제보
- **프로젝트 소유자(`pjk5411`)**: 최종 승인

실제 저장소 변경 여부는 커밋 이력으로 확인한다.

---

변경 이력의 목적은 과거를 기록하는 것뿐 아니라 앞으로의 작업이 올바른 방향으로 진행되는지 확인하는 것이다.
