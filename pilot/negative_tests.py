#!/usr/bin/env python3
"""SCIENCE UNIVERSE — 검증기 탐지력 확인(음성 테스트).

정상 파일럿 데이터를 메모리에서만 변형해, 검증기가 각 규칙 위반을 실제로 잡아내는지 확인한다.
원본 파일은 읽기만 하며 수정하지 않는다.

실행:
    python3 pilot/negative_tests.py

종료 코드: 모든 기대 위반이 검출되면 0, 아니면 1.
"""

from __future__ import annotations

import copy
import sys

import validate_pilot as vp


def node(collection, node_id: str) -> dict:
    for _, obj in collection:
        if obj.get("id") == node_id:
            return obj
    raise KeyError(node_id)


# ---------------------------------------------------------------- 변형 함수
def m_domain_enum(data):
    node(data.concepts, "concept-refraction")["primary_domain"] = "optics"


def m_secondary_three(data):
    node(data.phenomena, "phen-rainbow")["secondary_domains"] = [
        "earth-space", "energy-thermal", "matter-microscopic",
    ]


def m_undirected_duplicate(data):
    data.edges.append({
        "id": "edge-water-droplet-prism",
        "type": "edge",
        "source_id": "concept-water-droplet",
        "target_id": "concept-prism",
        "relation_type": "ANALOGY",
        "description": "역방향 중복 테스트",
        "conditions": [],
        "source_ids": [],
        "review_status": "DRAFT",
    })


def m_branch_target_missing(data):
    module = next(m for m in node(data.phenomena, "phen-rainbow")["modules"] if m["id"] == "mod-rainbow-question")
    module["next_options"][0]["target_id"] = "mod-rainbow-extension"


def m_unreachable_module(data):
    module = next(m for m in node(data.phenomena, "phen-rainbow")["modules"] if m["id"] == "mod-rainbow-question")
    module["next_ids"] = ["mod-rainbow-sun-position"]
    module["next_options"] = [
        {"option_id": "opt-sun", "label": "해", "target_id": "mod-rainbow-sun-position"},
        {"option_id": "opt-color", "label": "색", "target_id": "mod-rainbow-sun-position"},
    ]


def m_explains_reversed(data):
    edge = next(e for e in data.edges if e["id"] == "edge-refraction-rainbow")
    edge["id"] = "edge-rainbow-refraction"
    edge["source_id"], edge["target_id"] = "phen-rainbow", "concept-refraction"


def m_explains_concept_to_concept(data):
    edge = next(e for e in data.edges if e["id"] == "edge-wavelength-dispersion")
    edge["relation_type"] = "EXPLAINS"


def m_law_without_equation(data):
    concept = node(data.concepts, "concept-snell-law")
    for level in concept["level_content"].values():
        level["equation"] = None


def m_observation_conditions_not_list(data):
    node(data.phenomena, "phen-rainbow")["observation_conditions"] = "태양이 등 뒤에 있을 때"


def m_safety_notes_empty_item(data):
    node(data.phenomena, "phen-rainbow")["safety_notes"].append("   ")


def m_cross_missing_definition(data):
    data.cross_principles[0].pop("definition")


def m_cross_bad_status(data):
    data.cross_principles[0]["status"] = "DRAFT"


def m_cross_with_primary_domain(data):
    data.cross_principles[0]["primary_domain"] = "field-wave-em"


def m_cross_duplicate_id(data):
    data.cross_principles[1]["id"] = data.cross_principles[0]["id"]


def m_cross_registry_status(data):
    data.cross_registry["status"] = "DONE"


def m_orphan_concept(data):
    removed = "concept-fermat-principle"
    for _, phenomenon in data.phenomena:
        for module in phenomenon["modules"]:
            module["concept_ids"] = [c for c in module.get("concept_ids", []) if c != removed]
    for _, path_obj in data.paths:
        path_obj["node_ids"] = [n for n in path_obj.get("node_ids", []) if n != removed]
    data.edges = [e for e in data.edges if removed not in (e.get("source_id"), e.get("target_id"))]


def m_level_content_missing_key(data):
    node(data.concepts, "concept-refraction")["level_content"].pop("advanced")


# ---------------------------------------------------------------- 사례 목록
CASES = [
    ("영역 enum 위반", "primary_domain 허용값 아님", vp.check_domains, m_domain_enum),
    ("secondary_domains 3개", "최대 2개", vp.check_domains, m_secondary_three),
    ("undirected 역방향 중복", "undirected 역방향 중복", vp.check_edges_and_refs, m_undirected_duplicate),
    ("분기 대상이 next_ids 밖", "next_ids에 없다", vp.check_edges_and_refs, m_branch_target_missing),
    ("도달 불가능한 모듈", "도달할 수 없는 모듈", vp.check_edges_and_refs, m_unreachable_module),
    ("EXPLAINS 역방향", "EXPLAINS는 concept → phenomenon 전용", vp.check_edges_and_refs, m_explains_reversed),
    ("EXPLAINS concept → concept", "concept → concept 설명 관계는 허용하지 않는다",
     vp.check_edges_and_refs, m_explains_concept_to_concept),
    ("LAW에 식 없음", "equation이 없다", vp.check_categories, m_law_without_equation),
    ("observation_conditions가 배열이 아님", "observation_conditions가 배열이 아니다",
     vp.check_edges_and_refs, m_observation_conditions_not_list),
    ("safety_notes 빈 항목", "safety_notes에 빈 항목", vp.check_edges_and_refs, m_safety_notes_empty_item),
    ("교차 원리 definition 누락", "definition이 비었다", vp.check_domains, m_cross_missing_definition),
    ("교차 원리 status 오류", "status 허용값 아님", vp.check_domains, m_cross_bad_status),
    ("교차 원리에 primary_domain", "primary_domain을 가진다", vp.check_domains, m_cross_with_primary_domain),
    ("교차 원리 ID 중복", "교차 원리 ID 중복", vp.check_domains, m_cross_duplicate_id),
    ("레지스트리 status 오류", "레지스트리 status 허용값 아님", vp.check_domains, m_cross_registry_status),
    ("고아 개념 노드", "고아 노드", vp.check_edges_and_refs, m_orphan_concept),
    ("level_content 키 누락", "level_content 키 집합 불일치", vp.check_edges_and_refs, m_level_content_missing_key),
]


def main() -> int:
    base = vp.load_data()
    if base.load_errors or base.duplicates:
        print("기준 데이터를 읽는 데 문제가 있다:", base.load_errors + base.duplicates)
        return 1

    print("SCIENCE UNIVERSE — 검증기 음성 테스트")
    print(f"기준 데이터: 현상 {len(base.phenomena)} · 개념 {len(base.concepts)} · "
          f"활동 {len(base.activities)} · 경로 {len(base.paths)} · Edge {len(base.edges)}")
    print("=" * 78)

    failures = 0
    for index, (name, expected, check_fn, mutate) in enumerate(CASES, start=1):
        data = copy.deepcopy(base)
        mutate(data)
        check = check_fn(data)
        hit = [e for e in check.errors if expected in e]
        if hit:
            print(f"  {index:02d}. PASS  {name}")
            print(f"      검출: {hit[0]}")
        else:
            failures += 1
            print(f"  {index:02d}. FAIL  {name} — 기대 문구 '{expected}'를 검출하지 못했다")
            for error in check.errors[:3]:
                print(f"      (검출된 다른 오류) {error}")

    print("=" * 78)
    print(f"음성 테스트 {len(CASES)}건 중 검출 {len(CASES) - failures}건, 미검출 {failures}건")
    if failures:
        return 1
    print("판정: PASS — 모든 규칙 위반이 검출되었다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
