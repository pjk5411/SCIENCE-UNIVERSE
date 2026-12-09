#!/usr/bin/env python3
"""SCIENCE UNIVERSE — Phase 1 범용성 파일럿 검증기.

대상: phase1-universality-pilot/ (역학 2 · 열·에너지 3 · 생명과학 2 = 7주제)

검사 구성
  ① 7개 주제 ID·필수 모듈 유형·분기/합류/도달 가능성 (파일럿 고유 검사)
  ② 06_DATA_SCHEMA.md v1.4 §17 구조 규칙 전체(직접 검사)
  ③ 기존 pilot/validate_pilot.py의 데이터 일반 함수(check_domains·check_edges_and_refs·
     check_modules)를 수정 없이 재사용한 교차 검증
  ④ 7개 현상 modules 시뮬레이션(선택지 변경·order 반전·도달성)
  ⑤ 개념 재사용 실측(2개 이상 현상이 참조하는 개념)과 중복 ID 검사
  ⑥ 기존 validate_pilot.py · negative_tests.py 회귀 실행
  ⑦ 보호 대상(00~10, pilot/rainbow, pilot/reusability, pilot/schema,
     pilot/validate_pilot.py, pilot/negative_tests.py) 무변경 확인

실행:
    python3 phase1-universality-pilot/check_domains.py

종료 코드: 모든 검사 통과 시 0, 하나라도 실패 시 1.
이 검사는 데이터 구조를 검사하며 과학적 정확성을 보증하지 않는다.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
PILOT = REPO / "pilot"
RAINBOW = PILOT / "rainbow"

REQUIRED_PHENOMENA = (
    "phen-free-fall",
    "phen-force-and-motion",
    "phen-boiling",
    "phen-thermal-equilibrium",
    "phen-thermal-expansion",
    "phen-photosynthesis",
    "phen-cellular-respiration",
)
DOMAIN_DIRS = ("mechanics", "thermal-energy", "life-science", "shared")
EXTERNAL_CONCEPTS = (RAINBOW / "concepts" / "concept-photon.json",)
EXTERNAL_SOURCE_FILE = RAINBOW / "sources" / "sources.json"
CROSS_REGISTRY = RAINBOW / "cross-principles.json"

PROTECTED = (
    "00_START_HERE.md",
    "01_PROJECT_CHARTER.md",
    "02_MASTER_DESIGN.md",
    "03_DECISION_LOG.md",
    "04_ROADMAP.md",
    "05_AI_WORK_RULES.md",
    "06_DATA_SCHEMA.md",
    "07_CONTENT_STANDARDS.md",
    "08_CHANGELOG.md",
    "09_TASK_BOARD.md",
    "10_PHASE1_DATA_DESIGN.md",
    "pilot/rainbow",
    "pilot/reusability",
    "pilot/schema",
    "pilot/validate_pilot.py",
    "pilot/negative_tests.py",
)

DOMAINS = (
    "matter-microscopic",
    "force-motion",
    "field-wave-em",
    "energy-thermal",
    "life-complex-system",
    "earth-space",
)
CATEGORIES = ("OBJECT", "CONCEPT", "PROCESS", "PRINCIPLE", "LAW", "THEORY", "MODEL")
REL_TYPES = {
    "CAUSES": "directed",
    "COMPOSED_OF": "directed",
    "EXPLAINS": "directed",
    "PREREQUISITE": "directed",
    "PRECEDES": "directed",
    "REGULATES": "directed",
    "SHARES_MATH": "undirected",
    "ANALOGY": "undirected",
}
MODULE_TYPES = ("observe", "question", "mechanism", "experiment", "deep_dive", "extension")
PRINCIPLE_TAGS = ("from-phenomenon", "understand-investigate", "connect-extend")
LEVELS = ("preschool", "elementary", "middle", "high", "university", "advanced")
LEVEL_KEYS = {"explanation", "equation", "analogy"}
REVIEW_STATES = ("DRAFT", "REVIEW_PENDING", "REVIEWED")
SCI_STATUS = ("ESTABLISHED", "STANDARD_MODEL", "APPROXIMATION", "FRONTIER")
SOURCE_TYPES = ("paper", "book", "textbook", "report", "institution-web", "curriculum", "encyclopedia", "other")
CROSS_STATUS = ("PROPOSED", "APPROVED")

PHEN_KEYS = {
    "id", "type", "title", "summary", "primary_domain", "secondary_domains", "cross_principles",
    "observation_conditions", "safety_notes", "start_module_id", "modules", "level_content",
    "activity_ids", "source_ids", "review_status", "notes",
}
PHEN_REQUIRED = {
    "id", "type", "title", "summary", "primary_domain", "secondary_domains", "cross_principles",
    "start_module_id", "modules", "level_content", "activity_ids", "source_ids", "review_status",
}
CONCEPT_KEYS = {
    "id", "type", "title", "definition", "category", "primary_domain", "secondary_domains",
    "cross_principles", "scientific_status", "formula_required", "level_content", "common_misconceptions",
    "source_ids", "review_status", "notes",
}
CONCEPT_REQUIRED = {
    "id", "type", "title", "definition", "category", "primary_domain", "secondary_domains",
    "cross_principles", "scientific_status", "level_content", "common_misconceptions",
    "source_ids", "review_status",
}
MODULE_KEYS = {
    "id", "type", "principle_tag", "order", "next_ids", "next_options",
    "title", "learner_prompt", "concept_ids", "activity_ids",
}
ACTIVITY_KEYS = {
    "id", "type", "title", "purpose", "question", "phenomenon_ids", "concept_ids", "levels",
    "materials", "procedure", "variables", "observation_points", "interpretation",
    "scientific_explanation", "safety_notes", "source_ids", "review_status",
}
EDGE_KEYS = {
    "id", "type", "source_id", "target_id", "relation_type", "direction", "description",
    "conditions", "source_ids", "review_status",
}
SOURCE_KEYS = {
    "id", "type", "title", "author", "institution", "publisher", "publication_year",
    "doi", "url", "source_type", "access_date", "notes",
}
ID_PATTERNS = {
    "phenomenon": re.compile(r"^phen-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "concept": re.compile(r"^concept-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "activity": re.compile(r"^activity-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "edge": re.compile(r"^edge-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "source": re.compile(r"^source-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "module": re.compile(r"^mod-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "option": re.compile(r"^opt-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "cross_principle": re.compile(r"^crosspr-[a-z0-9]+(?:-[a-z0-9]+)*$"),
}


class Check:
    def __init__(self, number: int, title: str):
        self.number = number
        self.title = title
        self.errors: list[str] = []
        self.notes: list[str] = []

    def fail(self, message: str) -> None:
        self.errors.append(message)

    def note(self, message: str) -> None:
        self.notes.append(message)

    @property
    def passed(self) -> bool:
        return not self.errors


class Data:
    def __init__(self):
        self.phenomena: list[tuple[Path, dict]] = []
        self.concepts: list[tuple[Path, dict]] = []
        self.activities: list[tuple[Path, dict]] = []
        self.edges: list[dict] = []
        self.sources: list[dict] = []
        self.cross: list[dict] = []
        self.index: dict[str, dict] = {}
        self.duplicates: list[str] = []
        self.load_errors: list[str] = []

    def add(self, kind: str, path: Path, obj: dict) -> None:
        node_id = obj.get("id")
        if not isinstance(node_id, str):
            self.load_errors.append(f"{rel(path)}: id가 없거나 문자열이 아니다")
            return
        if node_id in self.index:
            self.duplicates.append(f"중복 ID '{node_id}' — {rel(self.index[node_id]['path'])} 와 {rel(path)}")
            return
        self.index[node_id] = {"kind": kind, "path": path, "obj": obj}
        if kind == "phenomenon":
            self.phenomena.append((path, obj))
        elif kind == "concept":
            self.concepts.append((path, obj))
        elif kind == "activity":
            self.activities.append((path, obj))

    def kind_of(self, node_id):
        return self.index.get(node_id, {}).get("kind")


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(REPO))
    except ValueError:
        return str(path)


def load_json(path: Path, errors: list[str]):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"파일 없음: {rel(path)}")
    except json.JSONDecodeError as exc:
        errors.append(f"JSON 문법 오류 {rel(path)}: {exc}")
    return None


def load_data() -> Data:
    data = Data()
    for name in DOMAIN_DIRS:
        base = ROOT / name
        for path in sorted(base.glob("phen-*.json")):
            obj = load_json(path, data.load_errors)
            if isinstance(obj, dict):
                data.add("phenomenon", path, obj)
        for path in sorted((base / "concepts").glob("concept-*.json")):
            obj = load_json(path, data.load_errors)
            if isinstance(obj, dict):
                data.add("concept", path, obj)
        for path in sorted((base / "activities").glob("activity-*.json")):
            obj = load_json(path, data.load_errors)
            if isinstance(obj, dict):
                data.add("activity", path, obj)
        for path in sorted((base / "edges").glob("*.json")):
            obj = load_json(path, data.load_errors)
            if not isinstance(obj, dict):
                continue
            items = obj.get("edges")
            if not isinstance(items, list):
                data.load_errors.append(f"{rel(path)}: 'edges' 배열이 없다")
                continue
            seen = set()
            for item in items:
                if not isinstance(item, dict):
                    data.load_errors.append(f"{rel(path)}: edges 항목이 객체가 아니다")
                    continue
                if item.get("id") in seen:
                    data.load_errors.append(f"{rel(path)}: 같은 파일 안 Edge ID 중복 '{item.get('id')}'")
                seen.add(item.get("id"))
                data.edges.append(item)

    # 기존 무지개 파일럿 자산은 읽기 전용으로만 재사용한다.
    for path in EXTERNAL_CONCEPTS:
        obj = load_json(path, data.load_errors)
        if isinstance(obj, dict):
            data.add("concept", path, obj)

    sources_obj = load_json(ROOT / "shared" / "sources" / "sources.json", data.load_errors)
    if isinstance(sources_obj, dict) and isinstance(sources_obj.get("sources"), list):
        for item in sources_obj["sources"]:
            if isinstance(item, dict):
                data.add("source", ROOT / "shared" / "sources" / "sources.json", item)
                data.sources.append(item)
    else:
        data.load_errors.append("shared/sources/sources.json: 'sources' 배열이 없다")

    ext = load_json(EXTERNAL_SOURCE_FILE, data.load_errors)
    if isinstance(ext, dict):
        for item in ext.get("sources", []):
            if isinstance(item, dict) and item.get("id") not in data.index:
                data.add("source", EXTERNAL_SOURCE_FILE, item)
                data.sources.append(item)

    cross = load_json(CROSS_REGISTRY, data.load_errors)
    if isinstance(cross, dict):
        data.cross = [c for c in cross.get("cross_principles", []) if isinstance(c, dict)]
        for item in data.cross:
            data.index.setdefault(item["id"], {"kind": "cross_principle", "path": CROSS_REGISTRY, "obj": item})
    return data


# ---------------------------------------------------------------- 공통 검사
def check_id(kind: str, obj: dict, path: Path, check: Check) -> None:
    if obj.get("type") != kind:
        check.fail(f"{rel(path)}: type이 '{kind}'가 아니다 (값: {obj.get('type')!r})")
    node_id = obj.get("id", "")
    if not isinstance(node_id, str) or not ID_PATTERNS[kind].match(node_id):
        check.fail(f"{rel(path)}: ID 형식 오류 {node_id!r}")
        return
    if path.name != f"{node_id}.json":
        check.fail(f"{rel(path)}: 파일명이 ID와 다르다 (기대: {node_id}.json)")


def check_keys(obj: dict, allowed: set[str], label: str, check: Check) -> None:
    unknown = sorted(set(obj) - allowed)
    if unknown:
        check.fail(f"{label}: 스키마에 없는 필드 {unknown}")


def check_level_content(obj: dict, label: str, check: Check) -> None:
    lv = obj.get("level_content")
    if not isinstance(lv, dict):
        check.fail(f"{label}: level_content가 객체가 아니다")
        return
    if set(lv) != set(LEVELS):
        check.fail(f"{label}: level_content 키 집합 불일치 (실제 {sorted(lv)})")
    for key, item in lv.items():
        if key not in LEVELS:
            continue
        if not isinstance(item, dict):
            check.fail(f"{label}: level_content.{key}가 객체가 아니다")
            continue
        extra = set(item) - LEVEL_KEYS
        if extra:
            check.fail(f"{label}: level_content.{key}에 알 수 없는 키 {sorted(extra)}")
        if not isinstance(item.get("explanation", ""), str):
            check.fail(f"{label}: level_content.{key}.explanation이 문자열이 아니다")
        eq = item.get("equation")
        if eq is not None and not isinstance(eq, str):
            check.fail(f"{label}: level_content.{key}.equation이 문자열/null이 아니다")
        an = item.get("analogy")
        if an is not None:
            if not isinstance(an, dict):
                check.fail(f"{label}: level_content.{key}.analogy가 객체/null이 아니다")
            elif set(an) != {"text", "matched_aspects", "limits"}:
                check.fail(f"{label}: level_content.{key}.analogy 키 불일치 {sorted(an)}")
            else:
                if not isinstance(an.get("matched_aspects"), list) or not isinstance(an.get("limits"), list):
                    check.fail(f"{label}: analogy의 matched_aspects/limits가 배열이 아니다")
                if not isinstance(an.get("text"), str) or not an.get("text", "").strip():
                    check.fail(f"{label}: analogy.text가 비었다")


def check_refs(values, label: str, kinds: tuple[str, ...], data: Data, check: Check) -> None:
    if not isinstance(values, list):
        check.fail(f"{label}: 배열이 아니다")
        return
    for value in values:
        if not isinstance(value, str):
            check.fail(f"{label}: 문자열이 아닌 참조 {value!r}")
            continue
        found = data.index.get(value)
        if not found:
            check.fail(f"{label}: 존재하지 않는 참조 ID '{value}'")
        elif found["kind"] not in kinds:
            check.fail(f"{label}: '{value}'의 유형이 {found['kind']}다 (기대: {kinds})")


def check_text_list(obj: dict, key: str, label: str, check: Check) -> None:
    if key not in obj:
        return
    value = obj[key]
    if not isinstance(value, list):
        check.fail(f"{label}: {key}가 배열이 아니다")
        return
    for item in value:
        if not isinstance(item, str):
            check.fail(f"{label}: {key}에 문자열이 아닌 항목 {item!r}")
        elif not item.strip():
            check.fail(f"{label}: {key}에 빈 항목이 있다")
    if len(set(value)) != len(value):
        check.fail(f"{label}: {key}에 중복 항목이 있다")


def check_precedes_cycles(edges: list[dict], check: Check) -> None:
    """PRECEDES 관계의 순환 사이클(A → B → A)을 찾는다(D-032)."""
    graph: dict[str, list[str]] = {}
    for edge in edges:
        if edge.get("relation_type") != "PRECEDES":
            continue
        src, tgt = edge.get("source_id"), edge.get("target_id")
        if isinstance(src, str) and isinstance(tgt, str):
            graph.setdefault(src, []).append(tgt)

    state: dict[str, int] = {}

    def visit(node: str, path: list[str]) -> None:
        state[node] = 1
        for nxt in graph.get(node, []):
            if state.get(nxt) == 1:
                start = path.index(nxt) if nxt in path else 0
                check.fail(f"PRECEDES에 순환 사이클이 생겼다: {' → '.join(path[start:] + [nxt])}")
            elif state.get(nxt) is None:
                visit(nxt, path + [nxt])
        state[node] = 2

    for node in list(graph):
        if state.get(node) is None:
            visit(node, [node])


def check_modules(phenomenon: dict, label: str, data: Data, check: Check):
    modules = phenomenon.get("modules")
    if not isinstance(modules, list) or not modules:
        check.fail(f"{label}: modules가 비어 있거나 배열이 아니다")
        return {}, [], []
    ids = []
    for module in modules:
        if not isinstance(module, dict):
            check.fail(f"{label}: modules 항목이 객체가 아니다")
            continue
        mid = module.get("id", "")
        if not isinstance(mid, str) or not ID_PATTERNS["module"].match(mid):
            check.fail(f"{label}: module ID 형식 오류 {mid!r}")
        ids.append(mid)
        check_keys(module, MODULE_KEYS, f"{label} 모듈 '{mid}'", check)
        for key in ("id", "type", "principle_tag", "order", "next_ids"):
            if key not in module:
                check.fail(f"{label} 모듈 '{mid}': 필수 필드 '{key}' 누락")
        if module.get("type") not in MODULE_TYPES:
            check.fail(f"{label} 모듈 '{mid}': type 허용값 아님 {module.get('type')!r}")
        if module.get("principle_tag") not in PRINCIPLE_TAGS:
            check.fail(f"{label} 모듈 '{mid}': principle_tag 허용값 아님 {module.get('principle_tag')!r}")
        if not isinstance(module.get("order"), int):
            check.fail(f"{label} 모듈 '{mid}': order가 정수가 아니다")
        if not isinstance(module.get("next_ids"), list):
            check.fail(f"{label} 모듈 '{mid}': next_ids가 배열이 아니다")
        check_refs(module.get("concept_ids", []), f"{label} 모듈 '{mid}'.concept_ids", ("concept",), data, check)
        check_refs(module.get("activity_ids", []), f"{label} 모듈 '{mid}'.activity_ids", ("activity",), data, check)
        if module.get("next_options") is not None and not module.get("next_ids"):
            check.fail(f"{label} 모듈 '{mid}': next_options가 있으나 next_ids가 비었다")

    if len(set(ids)) != len(ids):
        check.fail(f"{label}: module ID 중복")
        return {}, modules, ids

    orders = [m.get("order") for m in modules if isinstance(m, dict)]
    if len(set(orders)) != len(orders):
        check.fail(f"{label}: order 값이 중복된다 {sorted(orders)}")

    start = phenomenon.get("start_module_id")
    module_map = {m["id"]: m for m in modules if isinstance(m, dict) and "id" in m}
    if start not in module_map:
        check.fail(f"{label}: start_module_id '{start}'가 모듈 목록에 없다")
        return module_map, modules, ids

    for mid, module in module_map.items():
        for nxt in module.get("next_ids", []):
            if nxt == mid:
                check.fail(f"{label} 모듈 '{mid}': 자기 자신을 next_ids로 가리킨다")
            elif nxt not in module_map:
                check.fail(f"{label} 모듈 '{mid}': next_ids 참조 오류 '{nxt}'")
        options = module.get("next_options")
        if options is None:
            continue
        if not isinstance(options, list) or not options:
            check.fail(f"{label} 모듈 '{mid}': next_options가 빈 배열이거나 배열이 아니다")
            continue
        opt_ids = []
        for opt in options:
            if not isinstance(opt, dict) or set(opt) != {"option_id", "label", "target_id"}:
                check.fail(f"{label} 모듈 '{mid}': next_options 항목 구조 오류")
                continue
            opt_ids.append(opt.get("option_id"))
            if not isinstance(opt.get("option_id"), str) or not ID_PATTERNS["option"].match(opt.get("option_id", "")):
                check.fail(f"{label} 모듈 '{mid}': option_id 형식 오류")
            if not isinstance(opt.get("label"), str) or not opt.get("label", "").strip():
                check.fail(f"{label} 모듈 '{mid}': option label이 비었다")
            if opt.get("target_id") not in module.get("next_ids", []):
                check.fail(f"{label} 모듈 '{mid}': next_options 대상이 next_ids에 없다")
        if len(set(opt_ids)) != len(opt_ids):
            check.fail(f"{label} 모듈 '{mid}': option_id 중복")

    reachable, queue = {start}, [start]
    while queue:
        current = queue.pop()
        for nxt in module_map.get(current, {}).get("next_ids", []):
            if nxt in module_map and nxt not in reachable:
                reachable.add(nxt)
                queue.append(nxt)
    unreachable = [mid for mid in module_map if mid not in reachable]
    if unreachable:
        check.fail(f"{label}: 시작 모듈에서 도달할 수 없는 모듈 {unreachable}")

    terminals = [mid for mid, m in module_map.items() if not m.get("next_ids")]
    if not terminals:
        check.fail(f"{label}: 종료 모듈이 없어 탐험이 끝나지 않는다")

    predecessors = {mid: 0 for mid in module_map}
    for m in module_map.values():
        for nxt in m.get("next_ids", []):
            if nxt in predecessors:
                predecessors[nxt] += 1
    merges = [mid for mid, count in predecessors.items() if count >= 2]
    branches = [mid for mid, m in module_map.items() if len(m.get("next_options") or []) >= 2]
    return module_map, modules, [branches, merges, terminals]


def traverse(phenomenon: dict, choices: dict[str, str] | None = None) -> list[str]:
    modules = {m["id"]: m for m in phenomenon["modules"]}
    current = phenomenon["start_module_id"]
    sequence: list[str] = []
    while current is not None and len(sequence) < 200:
        sequence.append(current)
        module = modules[current]
        options = module.get("next_options") or []
        if options:
            wanted = (choices or {}).get(current)
            chosen = next((o for o in options if o["option_id"] == wanted), options[0])
            current = chosen["target_id"]
        elif module["next_ids"]:
            current = module["next_ids"][0]
        else:
            current = None
    return sequence


# ---------------------------------------------------------------- ① 주제·모듈
def check_topics(data: Data) -> Check:
    check = Check(1, "7개 주제 존재 · 모듈 유형 · 분기/합류/도달")
    found = [obj.get("id") for _, obj in data.phenomena]
    for required in REQUIRED_PHENOMENA:
        if required not in found:
            check.fail(f"필수 주제 '{required}'가 없다")
    extra = [pid for pid in found if pid not in REQUIRED_PHENOMENA]
    if extra:
        check.note(f"7주제 외 현상: {extra}")

    all_types = set()
    for path, obj in data.phenomena:
        label = rel(path)
        module_map, modules, aux = check_modules(obj, label, data, check)
        if not module_map:
            continue
        types = {m.get("type") for m in modules}
        all_types |= types
        missing = [t for t in MODULE_TYPES if t not in types]
        if missing:
            check.fail(f"{label}: 사용하지 않은 모듈 유형 {missing}")
        if not any(m.get("principle_tag") == "from-phenomenon" for m in modules):
            check.fail(f"{label}: from-phenomenon 태그 모듈이 없다")
        branches, merges, terminals = aux[0], aux[1], aux[2]
        if not branches:
            check.fail(f"{label}: next_options로 분기하는 모듈이 없다")
        if not merges:
            check.fail(f"{label}: 합류(여러 모듈이 같은 대상으로 가는) 구조가 없다")
        check.note(
            f"{obj.get('id')}: 모듈 {len(modules)}개, 유형 {len(types)}종, 분기 {len(branches)}·합류 {len(merges)}·종료 {len(terminals)}"
        )
    if set(MODULE_TYPES) - all_types:
        check.fail(f"7주제 전체에서 사용하지 않은 모듈 유형 {sorted(set(MODULE_TYPES) - all_types)}")
    return check


# ---------------------------------------------------------------- ② 06 §17
def check_schema(data: Data) -> Check:
    check = Check(2, "06_DATA_SCHEMA.md v1.4 §17 구조 규칙")
    for message in data.load_errors:
        check.fail(message)
    cross_ids = {c.get("id") for c in data.cross}

    for path, obj in data.phenomena:
        label = rel(path)
        check_keys(obj, PHEN_KEYS, label, check)
        for key in sorted(PHEN_REQUIRED):
            if key not in obj:
                check.fail(f"{label}: 필수 필드 '{key}' 누락")
        check_id("phenomenon", obj, path, check)
        if not isinstance(obj.get("title"), str) or not obj.get("title", "").strip():
            check.fail(f"{label}: title이 비었다")
        if not isinstance(obj.get("summary"), str) or not obj.get("summary", "").strip():
            check.fail(f"{label}: summary가 비었다")
        if "category" in obj:
            check.fail(f"{label}: 현상에 category가 있다")
        check_level_content(obj, label, check)
        check_text_list(obj, "observation_conditions", label, check)
        check_text_list(obj, "safety_notes", label, check)
        check_refs(obj.get("activity_ids", []), f"{label}.activity_ids", ("activity",), data, check)
        check_refs(obj.get("source_ids", []), f"{label}.source_ids", ("source",), data, check)
        if obj.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님 {obj.get('review_status')!r}")

        primary = obj.get("primary_domain")
        if primary not in DOMAINS:
            check.fail(f"{label}: primary_domain 허용값 아님 {primary!r}")
        secondary = obj.get("secondary_domains")
        if not isinstance(secondary, list):
            check.fail(f"{label}: secondary_domains가 배열이 아니다")
            secondary = []
        if len(secondary) > 3:
            check.fail(f"{label}: secondary_domains가 {len(secondary)}개 (최대 3개)")
        if len(set(secondary)) != len(secondary):
            check.fail(f"{label}: secondary_domains 중복 {secondary}")
        for sec in secondary:
            if sec not in DOMAINS:
                check.fail(f"{label}: secondary_domains 허용값 아님 {sec!r}")
            if sec == primary:
                check.fail(f"{label}: secondary_domains에 primary_domain과 같은 값")

        covered = {
            data.index[cid]["obj"].get("primary_domain")
            for module in obj.get("modules", [])
            for cid in module.get("concept_ids", [])
            if cid in data.index and data.index[cid]["kind"] == "concept"
        }
        for sec in secondary:
            if sec not in covered:
                check.fail(f"{label}: secondary_domain '{sec}'를 다루는 모듈이 없다")

    for path, obj in data.concepts:
        label = rel(path)
        check_keys(obj, CONCEPT_KEYS, label, check)
        for key in sorted(CONCEPT_REQUIRED):
            if key not in obj:
                check.fail(f"{label}: 필수 필드 '{key}' 누락")
        check_id("concept", obj, path, check)
        check_level_content(obj, label, check)
        check_refs(obj.get("source_ids", []), f"{label}.source_ids", ("source",), data, check)
        if obj.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님")
        status = obj.get("scientific_status")
        if status not in SCI_STATUS:
            check.fail(f"{label}: scientific_status 허용값 아님 {status!r}")
        category = obj.get("category")
        if category not in CATEGORIES:
            check.fail(f"{label}: category 허용값 아님 {category!r}")
            continue
        definition = obj.get("definition", "")
        if not isinstance(definition, str) or not definition.strip():
            check.fail(f"{label}: definition이 비었다")
        # formula_required는 LAW 전용 선택 속성이다(D-033).
        formula_required = obj.get("formula_required", True)
        if "formula_required" in obj and not isinstance(obj["formula_required"], bool):
            check.fail(
                f"{label}: formula_required가 boolean이 아니다 (값: {obj['formula_required']!r})"
            )
        if category != "LAW" and "formula_required" in obj:
            check.fail(
                f"{label}: formula_required는 category LAW에만 허용된다 (현재 {category})"
            )
        equations = [
            v.get("equation") for v in obj.get("level_content", {}).values()
            if isinstance(v, dict) and v.get("equation")
        ]
        if category == "LAW":
            if formula_required is not False and not equations:
                check.fail(
                    f"{label}: LAW인데 formula_required가 false가 아니고(기본값 true) 어떤 수준에도 equation이 없다"
                )
            elif formula_required is False and equations:
                check.note(
                    f"{label}: formula_required=false인데 equation이 있다 — 오류가 아니라 검토 알림이다"
                )
            if status != "ESTABLISHED":
                check.fail(f"{label}: LAW의 scientific_status가 ESTABLISHED가 아니다")
        if category == "MODEL":
            if status not in ("STANDARD_MODEL", "APPROXIMATION"):
                check.fail(f"{label}: MODEL의 scientific_status가 STANDARD_MODEL/APPROXIMATION이 아니다")
            if not ("단순화" in definition or "이상화" in definition):
                check.fail(f"{label}: MODEL 정의에 단순화·이상화 표현이 없다")
        if category == "THEORY":
            if status not in ("ESTABLISHED", "FRONTIER"):
                check.fail(f"{label}: THEORY의 scientific_status가 ESTABLISHED/FRONTIER가 아니다")
            if not ("이론" in definition or "체계" in definition):
                check.fail(f"{label}: THEORY 정의에 이론 체계 서술이 없다")
        if category == "PRINCIPLE" and status != "ESTABLISHED":
            check.fail(f"{label}: PRINCIPLE의 scientific_status가 ESTABLISHED가 아니다")
        if category == "OBJECT" and status != "ESTABLISHED":
            check.fail(f"{label}: OBJECT의 scientific_status가 ESTABLISHED가 아니다")
        for item in obj.get("common_misconceptions", []):
            if not isinstance(item, dict) or set(item) != {
                "misconception", "why_wrong", "correct_explanation", "check_question"
            }:
                check.fail(f"{label}: 오개념 항목의 4요소 구조가 아니다")
            elif not all(isinstance(v, str) and v.strip() for v in item.values()):
                check.fail(f"{label}: 오개념 항목에 빈 값이 있다")

        secondary = obj.get("secondary_domains")
        if not isinstance(secondary, list):
            check.fail(f"{label}: secondary_domains가 배열이 아니다")
            secondary = []
        if len(secondary) > 3:
            check.fail(f"{label}: secondary_domains가 4개 이상")
        for sec in secondary:
            if sec not in DOMAINS or sec == obj.get("primary_domain"):
                check.fail(f"{label}: secondary_domains 값 오류 {sec!r}")

    for path, obj in data.concepts + data.phenomena:
        label = rel(path)
        cross = obj.get("cross_principles")
        if not isinstance(cross, list):
            check.fail(f"{label}: cross_principles 배열이 아니다")
            continue
        if len(set(cross)) != len(cross):
            check.fail(f"{label}: cross_principles 중복")
        for item in cross:
            if item in DOMAINS:
                check.fail(f"{label}: cross_principles에 영역 ID '{item}' 혼입")
            elif item not in cross_ids:
                check.fail(f"{label}: cross_principles '{item}'가 레지스트리에 없다")

    for path, obj in data.activities:
        label = rel(path)
        check_keys(obj, ACTIVITY_KEYS, label, check)
        check_id("activity", obj, path, check)
        for key in ("title", "purpose", "question"):
            if not isinstance(obj.get(key), str) or not obj.get(key, "").strip():
                check.fail(f"{label}: {key}가 비었다")
        check_refs(obj.get("phenomenon_ids", []), f"{label}.phenomenon_ids", ("phenomenon",), data, check)
        check_refs(obj.get("concept_ids", []), f"{label}.concept_ids", ("concept",), data, check)
        check_refs(obj.get("source_ids", []), f"{label}.source_ids", ("source",), data, check)
        for lv in obj.get("levels", []):
            if lv not in LEVELS:
                check.fail(f"{label}: levels 허용값 아님 {lv!r}")
        if obj.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님")

    undirected: dict[tuple, str] = {}
    for edge in data.edges:
        eid = edge.get("id", "")
        label = f"Edge '{eid}'"
        check_keys(edge, EDGE_KEYS, label, check)
        if edge.get("type") != "edge":
            check.fail(f"{label}: type이 'edge'가 아니다")
        if not isinstance(eid, str) or not ID_PATTERNS["edge"].match(eid):
            check.fail(f"{label}: ID 형식 오류")
        relation = edge.get("relation_type")
        if relation not in REL_TYPES:
            check.fail(f"{label}: relation_type 허용값 아님 {relation!r}")
            continue
        if "direction" in edge and edge["direction"] != REL_TYPES[relation]:
            check.fail(f"{label}: direction이 자동 규칙과 다르다")
        src, tgt = edge.get("source_id"), edge.get("target_id")
        src_kind, tgt_kind = data.kind_of(src), data.kind_of(tgt)
        if not src_kind:
            check.fail(f"{label}: source_id '{src}'가 없다")
        if not tgt_kind:
            check.fail(f"{label}: target_id '{tgt}'가 없다")
        if src_kind in ("activity", "curriculum_path") or tgt_kind in ("activity", "curriculum_path"):
            check.fail(f"{label}: activity·curriculum_path는 Edge 끝점이 될 수 없다")
        if relation == "EXPLAINS" and not (src_kind == "concept" and tgt_kind == "phenomenon"):
            check.fail(f"{label}: EXPLAINS는 concept → phenomenon 전용이다 ({src_kind} → {tgt_kind})")
        if isinstance(eid, str) and src and tgt:
            expected = "edge-" + src.split("-", 1)[1] + "-" + tgt.split("-", 1)[1]
            if eid != expected:
                check.fail(f"{label}: ID가 '출발-도착' 규칙과 다르다 (기대: {expected})")
        if relation in ("SHARES_MATH", "ANALOGY") and src and tgt:
            key = (frozenset((src, tgt)), relation)
            if key in undirected:
                check.fail(f"{label}: undirected 역방향 중복 — '{undirected[key]}'와 같은 쌍")
            else:
                undirected[key] = eid
        check_text_list(edge, "conditions", label, check)
        check_refs(edge.get("source_ids", []), f"{label}.source_ids", ("source",), data, check)
        if relation == "PRECEDES":
            for role, node_id, node_kind in (("source_id", src, src_kind), ("target_id", tgt, tgt_kind)):
                category = data.index.get(node_id, {}).get("obj", {}).get("category") if node_kind == "concept" else None
                if node_kind != "concept" or category != "PROCESS":
                    check.fail(
                        f"{label}: PRECEDES는 양 끝점이 모두 PROCESS여야 한다 — "
                        f"{role} '{node_id}'의 유형이 {node_kind}, category가 {category}"
                    )
        if edge.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님")

    check_precedes_cycles(data.edges, check)

    for source in data.sources:
        label = f"source '{source.get('id')}'"
        check_keys(source, SOURCE_KEYS, label, check)
        if source.get("type") != "source":
            check.fail(f"{label}: type이 'source'가 아니다")
        if not isinstance(source.get("id"), str) or not ID_PATTERNS["source"].match(source.get("id", "")):
            check.fail(f"{label}: ID 형식 오류")
        if source.get("source_type") not in SOURCE_TYPES:
            check.fail(f"{label}: source_type 허용값 아님 {source.get('source_type')!r}")
        if source.get("publication_year") is not None and not isinstance(source.get("publication_year"), int):
            check.fail(f"{label}: publication_year가 정수/null이 아니다")

    # 고아 노드
    referenced: set[str] = set()
    for _, phen in data.phenomena:
        referenced.update(phen.get("activity_ids", []))
        for module in phen.get("modules", []):
            if isinstance(module, dict):
                referenced.update(module.get("concept_ids", []))
                referenced.update(module.get("activity_ids", []))
    for _, activity in data.activities:
        referenced.update(activity.get("phenomenon_ids", []))
        referenced.update(activity.get("concept_ids", []))
    for edge in data.edges:
        referenced.add(edge.get("source_id"))
        referenced.add(edge.get("target_id"))
    for collection, name in ((data.phenomena, "현상"), (data.concepts, "개념"), (data.activities, "활동")):
        for path, obj in collection:
            if RAINBOW in path.parents:
                continue
            if obj.get("id") not in referenced:
                check.fail(f"{rel(path)}: 고아 {name} — 어떤 모듈·활동·Edge에서도 참조되지 않는다")

    for message in data.duplicates:
        check.fail(message)

    check.note(
        f"노드 {len(data.phenomena)}현상 / {len(data.concepts)}개념 / {len(data.activities)}활동, "
        f"Edge {len(data.edges)}건, 출처 {len(data.sources)}건"
    )
    tally = {}
    for edge in data.edges:
        tally[edge.get("relation_type")] = tally.get(edge.get("relation_type"), 0) + 1
    check.note("Edge 유형 분포: " + ", ".join(f"{k}={v}" for k, v in sorted(tally.items())))
    cats = {}
    for _, obj in data.concepts:
        cats[obj.get("category")] = cats.get(obj.get("category"), 0) + 1
    check.note("category 분포: " + ", ".join(f"{k}={v}" for k, v in sorted(cats.items())))
    return check


# ---------------------------------------------------------------- ③ 기존 검증기 재사용
def check_official_reuse(data: Data) -> Check:
    check = Check(3, "기존 validate_pilot.py 데이터 일반 함수 재사용(수정 없음)")
    sys.path.insert(0, str(PILOT))
    try:
        import validate_pilot as vp
    except Exception as exc:  # pragma: no cover
        check.fail(f"validate_pilot을 불러오지 못했다: {exc}")
        return check

    official = vp.Data([])
    for path, obj in data.phenomena:
        official.add("phenomenon", path, obj)
    for path, obj in data.concepts:
        official.add("concept", path, obj)
    for path, obj in data.activities:
        official.add("activity", path, obj)
    official.edges = list(data.edges)
    for source in data.sources:
        sid = source.get("id")
        if sid and sid not in official.index:
            official.index[sid] = {"kind": "source", "path": Path("sources"), "obj": source}
            official.sources.append(source)
    cross = load_json(CROSS_REGISTRY, [])
    if isinstance(cross, dict):
        official.cross_registry = cross
        official.cross_principles = [c for c in cross.get("cross_principles", []) if isinstance(c, dict)]
        for item in official.cross_principles:
            official.index.setdefault(item["id"], {"kind": "cross_principle", "path": CROSS_REGISTRY, "obj": item})
    for message in data.load_errors:
        official.load_errors.append(message)
    official.duplicates.extend(data.duplicates)

    results = []
    try:
        results.append(vp.check_domains(official))
        results.append(vp.check_edges_and_refs(official))
        for _, obj in data.phenomena:
            sub = vp.Check(0, obj.get("id", "?"))
            vp.check_modules(obj, f"{obj.get('id')} (공식 검증기)", official, sub)
            results.append(sub)
    except Exception as exc:  # pragma: no cover
        check.fail(f"공식 검증기 함수 실행 중 예외: {exc}")
        return check

    for result in results:
        if result.errors:
            for message in result.errors:
                check.fail(f"[{result.title}] {message}")
    check.note(f"공식 함수 {len(results)}개 실행: " + ", ".join(r.title for r in results))
    check.note("공식 검증기의 무지개 전용 검사(시뮬레이션·재사용성·무지개 category)는 대상이 아니어서 제외했다.")
    return check


# ---------------------------------------------------------------- ④ 시뮬레이션
def check_simulation(data: Data) -> Check:
    check = Check(4, "7개 현상 modules 시뮬레이션(선택지·order·도달)")
    for path, obj in data.phenomena:
        label = obj.get("id", rel(path))
        base = traverse(obj)
        if len(base) < 3:
            check.fail(f"{label}: 기본 경로가 너무 짧다 {base}")
        if len(base) >= 200:
            check.fail(f"{label}: 탐험 경로가 끝나지 않는다(순환 의심)")

        branch_modules = [m for m in obj.get("modules", []) if len(m.get("next_options") or []) >= 2]
        changed = 0
        for module in branch_modules:
            options = module["next_options"]
            alt = {module["id"]: options[-1]["option_id"]}
            if traverse(obj, alt) != base:
                changed += 1
        if branch_modules and changed == 0:
            check.fail(f"{label}: 선택지를 바꿔도 경로가 같다(분기 미작동)")
        check.note(f"{label}: 기본 경로 {len(base)}단계, 분기 {len(branch_modules)}개 중 {changed}개가 경로를 바꿈")

        reversed_obj = json.loads(json.dumps(obj))
        orders = sorted((m["order"] for m in reversed_obj["modules"]), reverse=True)
        for module, order in zip(reversed_obj["modules"], orders):
            module["order"] = order
        if traverse(reversed_obj) != base:
            check.fail(f"{label}: order를 뒤집자 경로가 바뀌었다(이동은 next_ids가 정해야 한다)")
    return check


# ---------------------------------------------------------------- ⑤ 재사용
def check_reuse(data: Data) -> Check:
    check = Check(5, "개념 재사용 실측 · 중복 ID")
    users: dict[str, set[str]] = {}
    for _, phen in data.phenomena:
        for module in phen.get("modules", []):
            for cid in module.get("concept_ids", []):
                users.setdefault(cid, set()).add(phen.get("id"))
    shared = {cid: sorted(pids) for cid, pids in users.items() if len(pids) >= 2}
    check.note(f"2개 이상 현상이 참조하는 개념 {len(shared)}개")
    for cid, pids in sorted(shared.items(), key=lambda x: (-len(x[1]), x[0])):
        check.note(f"  {cid}: {', '.join(pids)}")
    if len(shared) < 8:
        check.fail(f"공유 개념이 {len(shared)}개뿐이다(최소 8개 기대)")

    domains = {}
    for cid in shared:
        domain = data.index[cid]["obj"].get("primary_domain")
        domains.setdefault(domain, []).append(cid)
    check.note("공유 개념의 주 영역: " + ", ".join(f"{k}={len(v)}" for k, v in sorted(domains.items())))

    if data.duplicates:
        for message in data.duplicates:
            check.fail(message)
    else:
        check.note("ID 중복 없음(개념 중복 생성 없음)")
    external = [rel(p) for p, _ in data.concepts if RAINBOW in p.parents]
    if external:
        check.note("기존 파일럿 개념을 읽기 전용으로 재사용: " + ", ".join(external))
    return check


# ---------------------------------------------------------------- ⑥ 회귀
def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)


def check_regression() -> Check:
    check = Check(6, "기존 validate_pilot.py · negative_tests.py 회귀")
    for script in ("pilot/validate_pilot.py", "pilot/negative_tests.py"):
        result = run([sys.executable, script])
        tail = [line for line in result.stdout.strip().splitlines() if line.strip()][-1:]
        if result.returncode != 0:
            check.fail(f"{script}: 종료 코드 {result.returncode} — {tail}")
        else:
            check.note(f"{script}: PASS — {tail[0] if tail else ''}")
    return check


# ---------------------------------------------------------------- ⑦ 보호 파일
def check_protected() -> Check:
    check = Check(7, "보호 대상 무변경(00~10, 파일럿 데이터·스키마·검증기)")
    # 보호 대상은 HEAD 커밋과 비교한다. 소유자가 승인한 변경(D-033 등)은 커밋 후 통과하며,
    # 이 검사는 작업 중 커밋되지 않은 우발적 수정을 잡는 용도다.
    diff = run(["git", "diff", "--quiet", "HEAD", "--", *PROTECTED])
    if diff.returncode != 0:
        names = run(["git", "diff", "--name-only", "HEAD", "--", *PROTECTED]).stdout.strip()
        check.fail(f"보호 대상에 수정이 있다: {names}")
    status = run(["git", "status", "--porcelain", "--untracked-files=all", "--", *PROTECTED])
    if status.stdout.strip():
        check.fail(f"보호 대상에 새 파일/변경이 있다: {status.stdout.strip()}")
    if not check.errors:
        check.note("git diff·status 결과 보호 대상 변경 0건")
    return check


# ---------------------------------------------------------------- 실행
def main() -> int:
    print("SCIENCE UNIVERSE — Phase 1 범용성 파일럿 검증(역학·열·생명 7주제)")
    print(f"대상: {rel(ROOT)}")
    print("=" * 78)
    data = load_data()
    checks = [
        check_topics(data),
        check_schema(data),
        check_official_reuse(data),
        check_simulation(data),
        check_reuse(data),
        check_regression(),
        check_protected(),
    ]
    for check in checks:
        print(f"\n[{check.number}/7] {check.title}")
        print(f"  결과: {'PASS' if check.passed else 'FAIL'} (오류 {len(check.errors)}건)")
        for note in check.notes:
            print(f"  · {note}")
        for error in check.errors:
            print(f"  ✗ {error}")
    print("\n" + "=" * 78)
    total = sum(len(c.errors) for c in checks)
    for check in checks:
        print(f"  검사 {check.number}: {'PASS' if check.passed else 'FAIL'} — {check.title}")
    print(f"  총 오류 {total}건")
    if any(not c.passed for c in checks):
        print("  판정: FAIL — 위 오류를 수정해야 한다.")
        return 1
    print("  판정: PASS — 7주제가 06 v1.4 구조와 기존 검증기 로직을 통과했다.")
    print("  주의: 이 검사는 데이터 구조만 검사하며 과학적 정확성을 보증하지 않는다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
