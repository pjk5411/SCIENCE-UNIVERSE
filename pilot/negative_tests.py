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
import json
import sys
from pathlib import Path

import validate_pilot as vp

SECOND_LAW = (
    Path(__file__).resolve().parent.parent
    / "phase1-universality-pilot" / "thermal-energy" / "concepts" / "concept-second-law.json"
)


def node(collection, node_id: str) -> dict:
    for _, obj in collection:
        if obj.get("id") == node_id:
            return obj
    raise KeyError(node_id)


# ---------------------------------------------------------------- 변형 함수
def m_domain_enum(data):
    node(data.concepts, "concept-refraction")["primary_domain"] = "optics"


def m_secondary_four(data):
    node(data.phenomena, "phen-rainbow")["secondary_domains"] = [
        "earth-space", "energy-thermal", "matter-microscopic", "force-motion",
    ]


def m_edge_conditions_not_list(data):
    next(e for e in data.edges if e["id"] == "edge-refraction-rainbow")["conditions"] = "빛이 공기 중 물방울을 지날 때"


def m_edge_conditions_empty_item(data):
    next(e for e in data.edges if e["id"] == "edge-refraction-rainbow")["conditions"].append("   ")


def m_precedes_not_process(data):
    data.edges.append({
        "id": "edge-snell-law-dispersion",
        "type": "edge",
        "source_id": "concept-snell-law",
        "target_id": "concept-dispersion",
        "relation_type": "PRECEDES",
        "description": "LAW·PRINCIPLE는 PROCESS가 아니므로 PRECEDES 끝점이 될 수 없다.",
        "conditions": [],
        "source_ids": [],
        "review_status": "DRAFT",
    })


def m_precedes_cycle(data):
    for edge_id, src, tgt in (
        ("edge-charge-separation-dielectric-breakdown", "concept-charge-separation", "concept-dielectric-breakdown"),
        ("edge-dielectric-breakdown-charge-separation", "concept-dielectric-breakdown", "concept-charge-separation"),
    ):
        data.edges.append({
            "id": edge_id,
            "type": "edge",
            "source_id": src,
            "target_id": tgt,
            "relation_type": "PRECEDES",
            "description": "서로 반대 방향 PRECEDES로 순환 사이클을 만든다.",
            "conditions": [],
            "source_ids": [],
            "review_status": "DRAFT",
        })


def m_regulates_undirected(data):
    data.edges.append({
        "id": "edge-refraction-dispersion",
        "type": "edge",
        "source_id": "concept-refraction",
        "target_id": "concept-dispersion",
        "relation_type": "REGULATES",
        "direction": "undirected",
        "description": "REGULATES는 directed인데 undirected로 저장했다.",
        "conditions": [],
        "source_ids": [],
        "review_status": "DRAFT",
    })


def m_process_not_in_enum(data):
    node(data.concepts, "concept-dispersion")["category"] = "PROCEDURE"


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


def m_formula_required_non_law(data):
    node(data.concepts, "concept-dispersion")["formula_required"] = False


def m_formula_required_not_bool(data):
    node(data.concepts, "concept-snell-law")["formula_required"] = "false"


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
    ("secondary_domains 4개", "최대 3개", vp.check_domains, m_secondary_four),
    ("Edge conditions 배열 아님", "conditions가 배열이 아니다", vp.check_edges_and_refs, m_edge_conditions_not_list),
    ("Edge conditions 빈 항목", "conditions에 빈 항목", vp.check_edges_and_refs, m_edge_conditions_empty_item),
    ("PRECEDES 끝점 PROCESS 아님", "PRECEDES는 양 끝점이 모두 PROCESS여야 한다",
     vp.check_edges_and_refs, m_precedes_not_process),
    ("PRECEDES 순환 사이클", "순환 사이클", vp.check_edges_and_refs, m_precedes_cycle),
    ("REGULATES undirected 저장", "direction 'undirected'가 자동 규칙", vp.check_edges_and_refs, m_regulates_undirected),
    ("허용값 아닌 category", "category 허용값 아님", vp.check_categories, m_process_not_in_enum),
    ("undirected 역방향 중복", "undirected 역방향 중복", vp.check_edges_and_refs, m_undirected_duplicate),
    ("분기 대상이 next_ids 밖", "next_ids에 없다", vp.check_edges_and_refs, m_branch_target_missing),
    ("도달 불가능한 모듈", "도달할 수 없는 모듈", vp.check_edges_and_refs, m_unreachable_module),
    ("EXPLAINS 역방향", "EXPLAINS는 concept → phenomenon 전용", vp.check_edges_and_refs, m_explains_reversed),
    ("EXPLAINS concept → concept", "concept → concept 설명 관계는 허용하지 않는다",
     vp.check_edges_and_refs, m_explains_concept_to_concept),
    ("LAW에 식 없음(formula_required 생략)", "equation이 없다", vp.check_categories, m_law_without_equation),
    ("비-LAW에 formula_required", "formula_required는 category LAW에만 허용된다",
     vp.check_categories, m_formula_required_non_law),
    ("formula_required 비-boolean", "formula_required가 boolean이 아니다",
     vp.check_categories, m_formula_required_not_bool),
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


def _add_second_law(data) -> dict:
    """범용성 파일럿의 concept-second-law를 메모리에만 추가한다(원본 파일은 읽기만 한다)."""
    obj = json.loads(SECOND_LAW.read_text(encoding="utf-8"))
    data.concepts.append((SECOND_LAW, obj))
    data.index[obj["id"]] = {"kind": "concept", "path": SECOND_LAW, "obj": obj}
    return obj


def p_formula_required_false_without_equation(data):
    obj = _add_second_law(data)
    obj["formula_required"] = False
    for level in obj["level_content"].values():
        level["equation"] = None


def p_formula_required_false_with_equation(data):
    _add_second_law(data)


def p_precedes_process_to_process(data):
    data.edges.append({
        "id": "edge-charge-separation-dielectric-breakdown",
        "type": "edge",
        "source_id": "concept-charge-separation",
        "target_id": "concept-dielectric-breakdown",
        "relation_type": "PRECEDES",
        "description": "구름 안 전하 분리가 먼저 쌓인 뒤 절연 파괴로 방전 통로가 열리는 순서 관계다.",
        "conditions": ["전하가 만든 전기장이 공기의 절연 파괴값을 넘을 때 성립한다."],
        "source_ids": [],
        "review_status": "DRAFT",
    })


POSITIVE_CASES = [
    ("concept-second-law: formula_required=false + 수식 제거 통과",
     vp.check_categories, p_formula_required_false_without_equation),
    ("concept-second-law: formula_required=false + 수식 존재는 통과(검토 알림)",
     vp.check_categories, p_formula_required_false_with_equation),
    ("정상 PRECEDES(PROCESS → PROCESS) 통과", vp.check_edges_and_refs, p_precedes_process_to_process),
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
    positive_failures = 0
    for index, (name, check_fn, mutate) in enumerate(POSITIVE_CASES, start=1):
        data = copy.deepcopy(base)
        mutate(data)
        check = check_fn(data)
        if check.errors:
            positive_failures += 1
            print(f"  P{index:02d}. FAIL  {name} — 통과해야 하는 데이터에서 오류가 났다")
            for error in check.errors[:3]:
                print(f"      (검출된 오류) {error}")
        else:
            print(f"  P{index:02d}. PASS  {name}")

    print("=" * 78)
    print(f"음성 테스트 {len(CASES)}건 중 검출 {len(CASES) - failures}건, 미검출 {failures}건")
    print(f"양성 테스트 {len(POSITIVE_CASES)}건 중 통과 {len(POSITIVE_CASES) - positive_failures}건, 실패 {positive_failures}건")
    if failures or positive_failures:
        return 1
    print("판정: PASS — 모든 규칙 위반이 검출되었고, 허용된 데이터가 통과했다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
