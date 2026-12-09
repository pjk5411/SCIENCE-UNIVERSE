# 무지개 파일럿 — 은퇴(아카이브) 노드 기록

파일 삭제만 하고 기록을 남기지 않으면 왜 사라졌는지 추적할 수 없으므로, 삭제한 노드의 ID·사유·설명 이관 위치를 여기에 남긴다. 이 폴더의 파일은 검증기(`validate_pilot.py`)가 읽지 않는다.

## 2026-12-09 — Phase 1 최종 결정 반영

| 은퇴 ID | 이전 유형·분류 | 사유 | 설명 이관 위치 |
| --- | --- | --- | --- |
| `concept-droplet-ray-path` | `concept` · `PRINCIPLE` · `field-wave-em` | 소유자 최종 결정(2026-12-09)에 따라 독립 개념에서 제외. "물방울 속 경로"는 다른 원리(굴절·반사·분산)의 조합과 기하 조건을 서술한 것이어서 독립 개념 노드로 두면 중복·순환 서술이 생긴다. 대안(`MODEL`로 변경해 유지)은 채택하지 않았다. | `mod-rainbow-droplet-path`의 `learner_prompt`(굴절–부분 반사–굴절, 편향각 극값, 내부 반사 횟수와 차수), `mod-rainbow-secondary-bow`의 `learner_prompt`(반사 2회, 각도, 색 순서 반전) |
| `concept-rain-shower` | `concept` · `OBJECT` · `earth-space` | `OBJECT`("관찰·측정·이론적으로 특정할 수 있는 물리적 실체 또는 대상")의 정의에 맞지 않는다. 소나기는 강수 사건이지 실체가 아니므로 분류를 유지할 수 없다. | 대체 노드 `concept-atmospheric-water-droplet`(대기 중 물방울, `OBJECT`, `earth-space`). 소나기·폭포 물보라·분무기는 `phen-rainbow`의 `observation_conditions`로 이관. |

### 함께 정리한 참조

- 삭제 Edge 5건: `edge-droplet-ray-path-angular-radius`, `edge-droplet-ray-path-refraction`, `edge-droplet-ray-path-reflection`, `edge-refraction-droplet-ray-path`, `edge-wavelength-refractive-index`
- 모듈 참조 교체: `mod-rainbow-observe`(`concept-rain-shower` → `concept-atmospheric-water-droplet`), `mod-rainbow-droplet-path`·`mod-rainbow-secondary-bow`(`concept-droplet-ray-path` 제거)
- 활동 참조 교체: `activity-droplet-path-model`, `activity-rainbow-angle-measure`에서 `concept-droplet-ray-path` 제거
- 경로 참조 교체: `path-university-optics`에서 `concept-droplet-ray-path`를 `concept-snell-law`·`concept-reflection`으로 대체

`edge-wavelength-refractive-index`는 노드 삭제가 아니라 **관계 보류**다. 원문 정의("빛의 파장이 달라지면 매질의 전자기 응답이 달라져 굴절률이 달라진다")는 `pilot/reports/04_open_issues_and_proposals.md`에 보존했고, 같은 내용을 `concept-dispersion`의 정의·수준별 설명에 흡수했다. `DEPENDS_ON` 같은 새 관계 유형은 도입하지 않았다.
