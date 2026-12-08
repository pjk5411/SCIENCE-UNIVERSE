# SCIENCE UNIVERSE — DATA SCHEMA

- **문서명**: `06_DATA_SCHEMA.md`
- **버전**: 1.0
- **상태**: DRAFT / NEEDS_REVIEW
- **작성일**: 2026-12-08

---

## 1. 목적

이 문서는 SCIENCE UNIVERSE에서 사용하는 과학 지식 데이터의 구조와 작성 규칙을 정의한다.

데이터 구조를 통일하여 서로 다른 현상과 개념을 일관된 방식으로 연결하고, HTML 뷰어와 데이터가 독립적으로 작동하도록 하는 것이 목적이다.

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

## 3. 기본 데이터 유형

초기 데이터는 다음 유형으로 구성한다.

| 유형 | 설명 |
| --- | --- |
| `Phenomenon` | 자연현상 |
| `Concept` | 과학 개념·원리 |
| `Activity` | 실험 및 탐구 활동 |
| `Curriculum Path` | 교육과정 및 학습 경로 |
| `Edge` | 항목 사이의 관계 |
| `Source` | 과학적 근거와 출처 |

## 4. 고유 ID 규칙

ID는 영문 소문자와 하이픈을 기본으로 한다.

예시:

- `phen-rainbow`
- `concept-refraction`
- `concept-dispersion`
- `activity-water-droplet`
- `path-middle-school-light`
- `edge-rainbow-refraction`

ID는 한 번 생성하면 가급적 변경하지 않는다.

개념의 명칭이 변경되더라도 ID는 유지한다.

## 5. Phenomenon 구조

현상 데이터 예시:

```json
{
  "id": "phen-rainbow",
  "type": "phenomenon",
  "title": "무지개",
  "summary": "비가 온 뒤 하늘에 여러 색의 띠가 나타나는 자연현상",
  "primary_domain": "light-electromagnetism",
  "secondary_domains": [
    "matter-microscopic",
    "energy-thermal"
  ],
  "questions": [
    "무지개는 왜 여러 색으로 보일까?",
    "태양과 관찰자의 위치는 어떤 관계일까?"
  ],
  "mechanisms": [
    "빛의 굴절",
    "빛의 분산",
    "물방울 내부의 반사"
  ],
  "concept_ids": [
    "concept-refraction",
    "concept-dispersion",
    "concept-reflection"
  ],
  "activity_ids": [],
  "level_content": {},
  "source_ids": [],
  "review_status": "DRAFT"
}
```

위 데이터는 구조를 설명하기 위한 예시다. 과학적 내용과 영역 배정은 별도로 검토한다.

## 6. Concept 구조

개념 데이터 예시:

```json
{
  "id": "concept-refraction",
  "type": "concept",
  "title": "빛의 굴절",
  "category": "principle",
  "definition": "빛이 서로 다른 매질의 경계면을 지날 때 진행 방향이 변하는 현상",
  "primary_domain": "light-electromagnetism",
  "secondary_domains": [],
  "scientific_status": "ESTABLISHED",
  "level_content": {
    "elementary": {
      "explanation": "",
      "analogy": ""
    },
    "middle": {
      "explanation": "",
      "equation": ""
    },
    "high": {
      "explanation": "",
      "equation": ""
    },
    "university": {
      "explanation": "",
      "equation": ""
    }
  },
  "common_misconceptions": [],
  "source_ids": [],
  "review_status": "DRAFT"
}
```

### 개념 분류 후보

- `OBJECT`: 과학적 대상
- `CONCEPT`: 개념
- `PRINCIPLE`: 원리
- `LAW`: 법칙
- `THEORY`: 이론
- `MODEL`: 모델

최종 분류 체계는 추가 검토한다.

## 7. Activity 구조

탐구 활동 예시:

```json
{
  "id": "activity-rainbow-light",
  "type": "activity",
  "title": "빛의 분산 관찰",
  "purpose": "빛이 여러 색으로 나뉘는 현상을 관찰한다.",
  "question": "빛은 왜 여러 색으로 나뉠까?",
  "materials": [],
  "procedure": [],
  "observation_points": [],
  "interpretation": "",
  "safety_notes": [],
  "related_concept_ids": [
    "concept-dispersion"
  ],
  "level": [
    "elementary",
    "middle"
  ],
  "review_status": "DRAFT"
}
```

활동 데이터에는 안전 관련 내용을 포함한다.

## 8. Curriculum Path 구조

교육과정 및 학습 경로 예시:

```json
{
  "id": "path-middle-school-light",
  "type": "curriculum_path",
  "title": "중학교 빛의 성질 학습 경로",
  "level": "middle",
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

교육과정의 실제 성취기준과 연결할 때는 공식 자료를 확인하고 출처를 기록한다.

## 9. Edge 구조

관계 데이터 예시:

```json
{
  "id": "edge-rainbow-refraction",
  "source_id": "phen-rainbow",
  "target_id": "concept-refraction",
  "relation_type": "EXPLAINS",
  "direction": "directed",
  "description": "빛의 굴절은 무지개가 형성되는 과정의 핵심 메커니즘 중 하나다.",
  "conditions": [],
  "evidence": [],
  "review_status": "DRAFT"
}
```

### 관계 유형 후보

| 관계 | 의미 |
| --- | --- |
| `CAUSES` | 원인과 결과 |
| `COMPOSED_OF` | 구성 요소 |
| `EXPLAINS` | 현상이나 개념을 설명 |
| `PREREQUISITE` | 학습 선행 관계 |
| `SHARES_MATH` | 수학적 구조 공유 |
| `ANALOGY` | 교육적 비유 또는 유사성 |

관계 유형은 서로 다른 의미를 혼동하지 않도록 관리한다.

특히 `ANALOGY`는 실제 물리적 인과관계를 의미하지 않는다.

## 10. Source 구조

출처 데이터 예시:

```json
{
  "id": "source-optics-textbook",
  "type": "source",
  "title": "",
  "author": "",
  "publisher": "",
  "publication_year": null,
  "url": "",
  "source_type": "book",
  "access_date": "",
  "notes": ""
}
```

출처는 교과서, 학술 자료, 대학 및 연구기관 자료, 공신력 있는 교육 자료 등을 활용한다.

## 11. 공통 메타데이터

모든 데이터에는 다음 공통 정보를 적용하는 방안을 검토한다.

- `id`
- `type`
- `title`
- `review_status`
- `created_at`
- `updated_at`
- `version`

초기 구현에서 불필요한 항목은 생략할 수 있다.

## 12. 과학적 지위

과학적 지위 후보:

- `ESTABLISHED`: 확립된 지식
- `STANDARD_MODEL`: 표준적으로 사용하는 모델
- `APPROXIMATION`: 근사 또는 제한된 조건에서 사용하는 설명
- `FRONTIER`: 현재 연구가 진행 중인 영역

과학적 지위와 검수 상태는 별도로 관리한다.

## 13. 검수 상태

- `DRAFT`: 작성 중
- `REVIEW_PENDING`: 검수 대기
- `REVIEWED`: 검수 완료

`REVIEWED`는 지정된 검수 절차를 거쳤다는 뜻이며 모든 과학적 논쟁이 종결되었다는 의미는 아니다.

## 14. 수준별 콘텐츠

초기 수준 구분:

- `preschool`
- `elementary`
- `middle`
- `high`
- `university`
- `advanced`

설명은 수준별로 독립적으로 작성할 수 있지만 과학적 핵심 의미는 일관되게 유지한다.

## 15. 데이터 파일 구성 제안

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
    activity-rainbow-light.json

  curricula/
    path-middle-school-light.json

  edges/
    rainbow-edges.json

  sources/
    sources.json
```

실제 파일 구조는 구현 단계에서 조정할 수 있다.

## 16. Manifest 구조

Manifest는 전체 데이터 파일을 찾기 위한 경량 인덱스다.

예시:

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
  ]
}
```

Manifest에 모든 설명 데이터를 넣지 않는다.

## 17. 자동 검증 규칙

자동 검증 시스템은 다음을 검사한다.

- JSON 문법 오류
- 필수 필드 누락
- 중복 ID
- 잘못된 ID 형식
- 존재하지 않는 참조
- 허용되지 않은 관계 유형
- 잘못된 검수 상태
- 파일 경로 오류

자동 검증은 과학적 설명의 타당성을 보증하지 않는다.

## 18. 변경 관리

데이터 구조를 변경하려면 다음을 수행한다.

1. 변경 이유 기록
2. 기존 데이터 영향 분석
3. 이전 버전과 비교
4. 변경 제안 작성
5. 승인 후 반영
6. 관련 문서 갱신

대규모 구조 변경은 데이터 마이그레이션 계획을 포함한다.

---

데이터 구조의 목표는 과학 지식을 단순히 저장하는 것이 아니라, 현상과 개념 사이의 연결을 정확하고 지속적으로 확장할 수 있게 하는 것이다.
