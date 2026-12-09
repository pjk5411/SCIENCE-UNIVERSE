# Phase 1 범용성 파일럿 — 역학·열·에너지·생명과학 7주제

- **목적**: `06_DATA_SCHEMA.md` v1.2(2026-12-09)의 데이터 구조가 무지개(광학) 밖의 분야에서도 그대로 작동하는지 검증한다.
- **범위**: 역학 2주제(자유낙하·힘과 운동), 열·에너지 3주제(끓음·열평형·열팽창), 생명과학 2주제(광합성·세포 호흡)
- **원칙**: 기존 `00`~`10` 문서, `pilot/rainbow/`, `pilot/reusability/`, `pilot/schema/`, `pilot/validate_pilot.py`, `pilot/negative_tests.py`는 **읽기만** 했다. 새 필드·관계 유형·`category`는 확정하지 않았고, 필요한 것은 `reports/REPORT.md`에 제안으로만 적었다.
- **작성일**: 2026-12-09

## 폴더 구성

```text
phase1-universality-pilot/
  README.md
  check_domains.py              # 이 파일럿 전용 검증기(표준 라이브러리만 사용)
  mechanics/                    # 역학 2주제
    phen-free-fall.json
    phen-force-and-motion.json
    concepts/                   # 12개 (질량·속도·가속도·힘·중력·중력가속도·공기저항·관성·뉴턴 2·3법칙·자유낙하 모델·등가원리)
    activities/                 # 2개
    edges/mechanics-edges.json
  thermal-energy/               # 열·에너지 3주제
    phen-boiling.json
    phen-thermal-equilibrium.json
    phen-thermal-expansion.json
    concepts/                   # 14개
    activities/                 # 1개
    edges/thermal-energy-edges.json
  life-science/                 # 생명과학 2주제
    phen-photosynthesis.json
    phen-cellular-respiration.json
    concepts/                   # 16개
    activities/                 # 1개
    edges/life-science-edges.json
  shared/                       # 분야를 넘어 공유하는 노드
    concepts/                   # 6개 (입자 모델·확산·물·이산화탄소·산소·포도당)
    edges/cross-domain-edges.json
    sources/sources.json        # 출처 8건 + 무지개 파일럿 출처 3건 재사용
  reports/REPORT.md             # 10개 항목 종합 보고서
```

- 개념은 **중복 생성하지 않는다.** 같은 개념이 여러 주제에서 필요하면 한 파일만 두고 여러 현상의 모듈이 같은 ID를 참조한다(예: `concept-energy-conservation`은 열평형·힘과 운동·광합성·세포 호흡 4개 현상이 참조).
- 물질·미시 세계(`matter-microscopic`) 개념 6개는 특정 분야에 속하지 않아 `shared/`에 두었다.
- 무지개 파일럿의 `concept-photon`과 `source-openstax-college-physics-2e`는 **복사하지 않고 읽기 전용으로 참조**한다(광합성의 빛 흡수, 운동·열 교과서 출처).

## 검증 방법

```bash
python3 phase1-universality-pilot/check_domains.py
```

검사 7종:

1. **주제·모듈**: 7개 필수 주제 존재, 현상마다 6개 모듈 유형 사용, `from-phenomenon` 태그, 분기·합류·종료 구조.
2. **06 v1.2 §17**: ID·파일명·필수 필드·enum·`level_content` 6키·`category` 구조 규칙·Edge 방향/ID/중복·참조 무결성·고아 노드·`secondary_domains` 근거.
3. **기존 검증기 재사용**: `pilot/validate_pilot.py`의 데이터 일반 함수(`check_domains`·`check_edges_and_refs`·`check_modules`)를 **수정 없이** 같은 데이터에 실행해 교차 확인.
4. **시뮬레이션**: 7개 현상의 탐험 경로, 선택지 변경 시 경로 변화, `order` 반전 시 경로 불변, 도달 불가·순환 없음.
5. **재사용·중복**: 2개 이상 현상이 참조하는 개념 실측, ID 중복 없음.
6. **회귀**: 기존 `pilot/validate_pilot.py`·`pilot/negative_tests.py`가 여전히 PASS인지 실행.
7. **보호 대상 무변경**: `git diff`·`git status`로 `00`~`10`과 기존 파일럿 자산의 변경 0건 확인.

## 현재 결과

- 검사 7종 전부 **PASS** (오류 0건). 상세 수치는 `reports/REPORT.md` §2.
- 노드: 현상 7 · 개념 48 · 활동 4, Edge 54건, 출처 8건(+기존 3건 재사용, 총 11건 색인).
- 기존 `validate_pilot.py`·`negative_tests.py` 회귀 **PASS**, 보호 대상 변경 **0건**.

## 읽는 순서

1. `reports/REPORT.md` §0(결론 요약) → §1(주제별 설계) → §2(검증 결과)
2. 구조적 쟁점은 §4(`category`)·§5(Edge)·§6(`modules`)·§7(스키마 공백)
3. 결정이 필요한 항목은 §9(06 수정 필요 여부)·§10(권고·미결정)
