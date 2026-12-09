#!/usr/bin/env python3
"""SCIENCE UNIVERSE — Phase 1 파일럿 검증기.

표준 라이브러리만 사용한다(외부 의존성 없음). 검사 5종:

  ① 6대 영역 enum 유효성, secondary_domains 최대 3개·primary 중복 금지,
     cross_principles 독립 필드·레지스트리(id·name·definition·status) 검사
  ② Edge direction 자동 규칙 일치, EXPLAINS concept→phenomenon 전용, undirected 역방향 중복,
     PRECEDES 양 끝점 PROCESS·순환 금지, Edge conditions 문자열 배열,
     존재하지 않는 참조 ID, observation_conditions·safety_notes 형식,
     modules의 start_module_id·next_ids·next_options 일치, 도달 불가능한 모듈·고아 노드 검사
  ③ concept category 7종이 실제 데이터에서 모두 사용되고 정의와 부합하는지,
     LAW의 formula_required(D-033: LAW 전용 boolean, 생략 시 true) 규칙을 지키는지 검사
  ④ modules 배열만 수정했을 때 탐험 순서·분기 경로가 코드 수정 없이 바뀌는지 시뮬레이션
  ⑤ 타 현상 재사용성 스모크 테스트(번개·오로라·일식·소리·자석)

실행:
    python3 pilot/validate_pilot.py

종료 코드: 모든 검사 통과 시 0, 하나라도 실패 시 1.
이 검사는 데이터 구조만 검사하며 과학적 정확성을 보증하지 않는다(D-026).
"""

from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAINBOW = ROOT / "rainbow"
REUSE = ROOT / "reusability"

DOMAINS = (
    "matter-microscopic",
    "force-motion",
    "field-wave-em",
    "energy-thermal",
    "life-complex-system",
    "earth-space",
)
CATEGORIES = ("OBJECT", "CONCEPT", "PROCESS", "PRINCIPLE", "LAW", "THEORY", "MODEL")
# PROCESS는 범용성 파일럿(life-science·thermal-energy)에서 도입된 분류라 무지개 파일럿에는 예시가 없다.
# 무지개에서는 기존 6종의 예시가 그대로 남아 있는지만 확인한다(D-032).
LEGACY_CATEGORIES = ("OBJECT", "CONCEPT", "PRINCIPLE", "LAW", "THEORY", "MODEL")
CATEGORY_KO = {
    "OBJECT": "관찰·측정·이론적으로 특정할 수 있는 물리적 실체 또는 대상",
    "CONCEPT": "물리량·성질·상태 등 과학적 사고의 대상이 되는 개념",
    "PROCESS": "시간에 따라 물질·에너지·상태·정보가 이동·변환·조절되는 동적 과정",
    "PRINCIPLE": "여러 현상과 과정에 공통으로 적용되는 일반적인 작동 원리",
    "LAW": "경험적·실험적으로 반복 검증되어 보편적으로 성립하는 자연의 규칙적 관계, 보존 조건, 또는 방향성 제약",
    "THEORY": "여러 현상·원리·법칙을 통합적으로 설명하는 이론 체계",
    "MODEL": "실제 대상을 특정 목적에 맞게 단순화하거나 이상화한 표현",
}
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
# LAW의 수식 여부는 선택 속성 formula_required로 명시한다(D-033). 생략 시 기본값 true다.
# 정의 문구의 키워드로 수식 면제를 추측하지 않는다(오탐 방지).
MODULE_TYPES = ("observe", "question", "mechanism", "experiment", "deep_dive", "extension")
PRINCIPLE_TAGS = ("from-phenomenon", "understand-investigate", "connect-extend")
LEVELS = ("preschool", "elementary", "middle", "high", "university", "advanced")
LEVEL_KEYS = {"explanation", "equation", "analogy"}
REVIEW_STATES = ("DRAFT", "REVIEW_PENDING", "REVIEWED")
SCI_STATUS = ("ESTABLISHED", "STANDARD_MODEL", "APPROXIMATION", "FRONTIER")
SOURCE_TYPES = ("paper", "book", "textbook", "report", "institution-web", "curriculum", "encyclopedia", "other")
SEQUENCE = ("ordered", "free")

PHEN_KEYS = {
    "id", "type", "title", "summary", "primary_domain", "secondary_domains", "cross_principles",
    "observation_conditions", "safety_notes",
    "start_module_id", "modules", "level_content", "activity_ids", "source_ids", "review_status", "notes",
}
PHEN_REQUIRED = {
    "id", "type", "title", "summary", "primary_domain", "secondary_domains", "cross_principles",
    "start_module_id", "modules", "level_content", "activity_ids", "source_ids", "review_status",
}
CROSS_KEYS = {"id", "name", "definition", "status"}
CROSS_STATUS = ("PROPOSED", "APPROVED")
CONCEPT_KEYS = {
    "id", "type", "title", "definition", "category", "primary_domain", "secondary_domains",
    "cross_principles", "scientific_status", "formula_required", "level_content", "common_misconceptions",
    "source_ids", "review_status", "notes",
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
PATH_KEYS = {
    "id", "type", "title", "target_level", "curriculum_reference", "node_ids", "sequence",
    "source_ids", "review_status",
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
    "curriculum_path": re.compile(r"^path-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "edge": re.compile(r"^edge-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "source": re.compile(r"^source-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "module": re.compile(r"^mod-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "option": re.compile(r"^opt-[a-z0-9]+(?:-[a-z0-9]+)*$"),
    "cross_principle": re.compile(r"^crosspr-[a-z0-9]+(?:-[a-z0-9]+)*$"),
}
PREFIXES = {
    "phenomenon": "phen-",
    "concept": "concept-",
    "activity": "activity-",
    "curriculum_path": "path-",
    "edge": "edge-",
    "source": "source-",
}


class Check:
    """한 검사의 통과/실패를 모은다."""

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
    """파일럿 JSON 전체를 메모리에 적재하고 전역 ID 색인을 만든다."""

    def __init__(self, load_errors: list[str]):
        self.load_errors = load_errors
        self.phenomena: list[tuple[Path, dict]] = []
        self.concepts: list[tuple[Path, dict]] = []
        self.activities: list[tuple[Path, dict]] = []
        self.paths: list[tuple[Path, dict]] = []
        self.edges: list[dict] = []
        self.sources: list[dict] = []
        self.cross_principles: list[dict] = []
        self.cross_registry: dict | None = None
        self.index: dict[str, dict] = {}
        self.duplicates: list[str] = []
        self.edge_files: list[Path] = []

    def kind_of(self, node_id: str):
        return self.index.get(node_id, {}).get("kind")

    def add(self, kind: str, path: Path, obj: dict) -> None:
        node_id = obj.get("id")
        if not isinstance(node_id, str):
            self.load_errors.append(f"{rel(path)}: id가 없거나 문자열이 아니다")
            return
        if node_id in self.index:
            first = self.index[node_id]["path"]
            self.duplicates.append(f"중복 ID '{node_id}' — {rel(first)} 와 {rel(path)}")
            return
        self.index[node_id] = {"kind": kind, "path": path, "obj": obj}
        if kind in SECTIONS:
            getattr(self, SECTIONS[kind]).append((path, obj))


SECTIONS = {
    "phenomenon": "phenomena",
    "concept": "concepts",
    "activity": "activities",
    "curriculum_path": "paths",
}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT.parent))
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
    errors: list[str] = []
    data = Data(errors)

    for folder in (RAINBOW / "concepts", REUSE / "concepts"):
        for path in sorted(folder.glob("concept-*.json")):
            obj = load_json(path, errors)
            if isinstance(obj, dict):
                data.add("concept", path, obj)

    for path in sorted(RAINBOW.glob("phen-*.json")) + sorted(REUSE.glob("phen-*.json")):
        obj = load_json(path, errors)
        if isinstance(obj, dict):
            data.add("phenomenon", path, obj)

    for path in sorted((RAINBOW / "activities").glob("activity-*.json")):
        obj = load_json(path, errors)
        if isinstance(obj, dict):
            data.add("activity", path, obj)

    for path in sorted((RAINBOW / "paths").glob("path-*.json")):
        obj = load_json(path, errors)
        if isinstance(obj, dict):
            data.add("curriculum_path", path, obj)

    sources_path = RAINBOW / "sources" / "sources.json"
    sources = load_json(sources_path, errors)
    if isinstance(sources, dict) and isinstance(sources.get("sources"), list):
        for item in sources["sources"]:
            if isinstance(item, dict):
                data.add("source", sources_path, item)
                data.sources.append(item)
    elif sources is not None:
        errors.append(f"{rel(sources_path)}: 'sources' 배열이 없다")

    cross_path = RAINBOW / "cross-principles.json"
    cross = load_json(cross_path, errors)
    if isinstance(cross, dict) and isinstance(cross.get("cross_principles"), list):
        data.cross_registry = cross
        data.cross_principles = [c for c in cross["cross_principles"] if isinstance(c, dict)]
        for item in data.cross_principles:
            if isinstance(item, dict) and isinstance(item.get("id"), str):
                data.index.setdefault(item["id"], {"kind": "cross_principle", "path": cross_path, "obj": item})
    elif cross is not None:
        errors.append(f"{rel(cross_path)}: 'cross_principles' 배열이 없다")

    for edge_file in (RAINBOW / "edges" / "rainbow-edges.json", REUSE / "edges" / "reusability-edges.json"):
        obj = load_json(edge_file, errors)
        if not isinstance(obj, dict):
            continue
        data.edge_files.append(edge_file)
        items = obj.get("edges")
        if not isinstance(items, list):
            errors.append(f"{rel(edge_file)}: 'edges' 배열이 없다")
            continue
        seen = set()
        for item in items:
            if not isinstance(item, dict):
                errors.append(f"{rel(edge_file)}: edges 항목이 객체가 아니다")
                continue
            data.edges.append(item)
            eid = item.get("id")
            if isinstance(eid, str):
                if eid in seen:
                    errors.append(f"{rel(edge_file)}: 같은 파일 안 Edge ID 중복 '{eid}'")
                seen.add(eid)

    return data


# ------------------------------------------------------------------ 공통 유틸
def check_id(kind: str, obj: dict, path: Path, check: Check) -> None:
    if obj.get("type") != kind:
        check.fail(f"{rel(path)}: type이 '{kind}'가 아니다 (값: {obj.get('type')!r})")
    node_id = obj.get("id", "")
    pattern = ID_PATTERNS[kind]
    if not isinstance(node_id, str) or not pattern.match(node_id):
        check.fail(f"{rel(path)}: ID 형식 오류 {node_id!r} (기대: {kind} 접두어 + 소문자·하이픈)")
        return
    expected_file = f"{node_id}.json"
    if path.name != expected_file:
        check.fail(f"{rel(path)}: 파일명이 ID와 다르다 (기대: {expected_file})")


def check_unknown_keys(obj: dict, allowed: set[str], label: str, check: Check) -> None:
    unknown = sorted(set(obj) - allowed)
    if unknown:
        check.fail(f"{label}: 스키마에 없는 필드 {unknown}")


def check_level_content(obj: dict, label: str, check: Check) -> None:
    lv = obj.get("level_content")
    if not isinstance(lv, dict):
        check.fail(f"{label}: level_content가 객체가 아니다")
        return
    if set(lv) != set(LEVELS):
        check.fail(f"{label}: level_content 키 집합 불일치 (기대 6키, 실제 {sorted(lv)})")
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
            else:
                if set(an) != {"text", "matched_aspects", "limits"}:
                    check.fail(f"{label}: level_content.{key}.analogy 키 불일치 {sorted(an)}")
                if not isinstance(an.get("matched_aspects"), list) or not isinstance(an.get("limits"), list):
                    check.fail(f"{label}: level_content.{key}.analogy의 matched_aspects/limits가 배열이 아니다")


def check_ref_list(values, label: str, kind_expected: tuple[str, ...], data: Data, check: Check) -> None:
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
            continue
        if found["kind"] not in kind_expected:
            check.fail(f"{label}: '{value}'의 유형이 {found['kind']}다 (기대: {kind_expected})")


def check_text_list(obj: dict, key: str, label: str, check: Check) -> None:
    """선택 필드 observation_conditions · safety_notes의 형식 검사(문자열 배열, 빈 항목·중복 금지)."""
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


# ------------------------------------------------------------------ ① 영역
def check_domains(data: Data) -> Check:
    check = Check(1, "6대 영역 분류 · secondary 최대 3개 · cross_principles 독립 필드")
    cross_ids = {c.get("id") for c in data.cross_principles}

    for path, obj in data.phenomena + data.concepts:
        label = f"{rel(path)}"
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
            check.fail(f"{label}: secondary_domains에 중복 값 {secondary}")
        for sec in secondary:
            if sec not in DOMAINS:
                check.fail(f"{label}: secondary_domains 허용값 아님 {sec!r}")
            if sec == primary:
                check.fail(f"{label}: secondary_domains에 primary_domain과 같은 값 '{sec}'")

        cross = obj.get("cross_principles")
        if not isinstance(cross, list):
            check.fail(f"{label}: cross_principles 독립 필드가 없다(배열이어야 한다)")
        else:
            if len(set(cross)) != len(cross):
                check.fail(f"{label}: cross_principles에 중복 값 {cross}")
            for item in cross:
                if item in DOMAINS:
                    check.fail(f"{label}: cross_principles에 영역 ID '{item}'가 섞였다(독립 필드 위반)")
                elif item not in cross_ids:
                    check.fail(f"{label}: cross_principles 참조 '{item}'가 교차 원리 레지스트리에 없다")

        if "primary_domains" in obj or "secondary_domain" in obj:
            check.fail(f"{label}: 영역 필드 이름 오류(단수/복수 혼동)")

    # 교차 원리 레지스트리 구조(id·name·definition·status)와 중복 등록 금지
    registry = data.cross_registry
    if registry is None:
        check.fail("교차 원리 레지스트리(cross-principles.json)를 읽지 못했다")
    else:
        if registry.get("status") not in CROSS_STATUS:
            check.fail(f"cross-principles.json: 레지스트리 status 허용값 아님 {registry.get('status')!r}")
        if not data.cross_principles:
            check.fail("cross-principles.json: 교차 원리 항목이 하나도 없다")
        seen_cross: set[str] = set()
        for item in data.cross_principles:
            cid = item.get("id")
            label = f"교차 원리 '{cid}'"
            if set(item) != CROSS_KEYS:
                check.fail(f"{label}: 키 집합이 id·name·definition·status가 아니다 {sorted(item)}")
            if "primary_domain" in item:
                check.fail(f"{label}: primary_domain을 가진다 — 교차 원리는 영역 분류와 중복 등록하지 않는다")
            if not isinstance(cid, str) or not ID_PATTERNS["cross_principle"].match(cid):
                check.fail(f"{label}: ID 형식 오류(기대: crosspr- 접두어)")
            elif cid in seen_cross:
                check.fail(f"{label}: 교차 원리 ID 중복")
            else:
                seen_cross.add(cid)
                existing = data.index.get(cid)
                if existing and existing["kind"] != "cross_principle":
                    check.fail(f"{label}: 같은 ID가 {existing['kind']} 노드로도 등록되어 있다(중복 등록 금지)")
            if item.get("status") not in CROSS_STATUS:
                check.fail(f"{label}: status 허용값 아님 {item.get('status')!r}")
            for key in ("name", "definition"):
                if not isinstance(item.get(key), str) or not item.get(key, "").strip():
                    check.fail(f"{label}: {key}이 비었다")

    # 현상의 secondary 도메인은 실제 탐험 모듈에서 다루는 영역이어야 한다(안건 1-2).
    for path, obj in data.phenomena:
        secondary = obj.get("secondary_domains") or []
        module_concepts = [
            cid for module in obj.get("modules", []) if isinstance(module, dict)
            for cid in module.get("concept_ids", [])
        ]
        covered = {
            data.index[cid]["obj"].get("primary_domain")
            for cid in module_concepts if cid in data.index and data.index[cid]["kind"] == "concept"
        }
        for sec in secondary:
            if sec not in covered:
                check.fail(
                    f"{rel(path)}: secondary_domain '{sec}'가 어떤 탐험 모듈에서도 다뤄지지 않는다"
                    f" (모듈 개념의 primary_domain: {sorted(x for x in covered if x)})"
                )

    counts = {d: 0 for d in DOMAINS}
    for _, obj in data.concepts:
        if obj.get("primary_domain") in counts:
            counts[obj["primary_domain"]] += 1
    check.note("개념 주 영역 분포: " + ", ".join(f"{k}={v}" for k, v in counts.items()))
    check.note(f"교차 원리 레지스트리(제안): {len(cross_ids)}종")
    return check


# ------------------------------------------------------------------ ② Edge·참조·그래프
def check_modules(phenomenon: dict, label: str, data: Data, check: Check) -> None:
    modules = phenomenon.get("modules")
    if not isinstance(modules, list) or not modules:
        check.fail(f"{label}: modules가 비어 있거나 배열이 아니다")
        return
    ids: list[str] = []
    for module in modules:
        if not isinstance(module, dict):
            check.fail(f"{label}: modules 항목이 객체가 아니다")
            continue
        mid = module.get("id", "")
        if not isinstance(mid, str) or not ID_PATTERNS["module"].match(mid):
            check.fail(f"{label}: module ID 형식 오류 {mid!r}")
        ids.append(mid)
        check_unknown_keys(module, MODULE_KEYS, f"{label} 모듈 '{mid}'", check)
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
        for cid in module.get("concept_ids", []):
            if not isinstance(cid, str) or data.index.get(cid, {}).get("kind") != "concept":
                check.fail(f"{label} 모듈 '{mid}': concept_ids 참조 오류 '{cid}'")
        for aid in module.get("activity_ids", []):
            if not isinstance(aid, str) or data.index.get(aid, {}).get("kind") != "activity":
                check.fail(f"{label} 모듈 '{mid}': activity_ids 참조 오류 '{aid}'")

    if len(set(ids)) != len(ids):
        dupes = sorted({x for x in ids if ids.count(x) > 1})
        check.fail(f"{label}: module ID 중복 {dupes}")
    if len(ids) != len(set(ids)):
        return

    orders = [m.get("order") for m in modules if isinstance(m, dict)]
    if len(set(orders)) != len(orders):
        check.fail(f"{label}: order 값이 중복된다 {sorted(orders)}")

    start = phenomenon.get("start_module_id")
    if start not in ids:
        check.fail(f"{label}: start_module_id '{start}'가 모듈 목록에 없다")
        return

    module_map = {m["id"]: m for m in modules}
    for module in modules:
        mid = module["id"]
        for nxt in module.get("next_ids", []):
            if nxt == mid:
                check.fail(f"{label} 모듈 '{mid}': 자기 자신을 next_ids로 가리킨다")
            elif nxt not in ids:
                check.fail(f"{label} 모듈 '{mid}': next_ids 참조 오류 '{nxt}'")
        if len(set(module.get("next_ids", []))) != len(module.get("next_ids", [])):
            check.fail(f"{label} 모듈 '{mid}': next_ids에 중복 대상")
        options = module.get("next_options")
        if options is not None:
            if not isinstance(options, list) or not options:
                check.fail(f"{label} 모듈 '{mid}': next_options가 빈 배열이거나 배열이 아니다")
                continue
            opt_ids = []
            for opt in options:
                if not isinstance(opt, dict):
                    check.fail(f"{label} 모듈 '{mid}': next_options 항목이 객체가 아니다")
                    continue
                if set(opt) != {"option_id", "label", "target_id"}:
                    check.fail(f"{label} 모듈 '{mid}': next_options 키 불일치 {sorted(opt)}")
                    continue
                oid, target = opt.get("option_id"), opt.get("target_id")
                opt_ids.append(oid)
                if not isinstance(oid, str) or not ID_PATTERNS["option"].match(oid):
                    check.fail(f"{label} 모듈 '{mid}': option_id 형식 오류 {oid!r}")
                if not isinstance(opt.get("label"), str) or not opt.get("label").strip():
                    check.fail(f"{label} 모듈 '{mid}': option label이 비었다")
                if target not in module.get("next_ids", []):
                    check.fail(f"{label} 모듈 '{mid}': next_options 대상 '{target}'가 next_ids에 없다")
            if len(set(opt_ids)) != len(opt_ids):
                check.fail(f"{label} 모듈 '{mid}': option_id 중복")

    # 도달 가능성
    reachable, queue = {start}, [start]
    while queue:
        current = queue.pop()
        for nxt in module_map[current].get("next_ids", []):
            if nxt in module_map and nxt not in reachable:
                reachable.add(nxt)
                queue.append(nxt)
    unreachable = [mid for mid in ids if mid not in reachable]
    if unreachable:
        check.fail(f"{label}: 시작 모듈에서 도달할 수 없는 모듈 {unreachable}")

    # 종료 모듈
    terminals = [mid for mid, m in module_map.items() if not m.get("next_ids")]
    if not terminals:
        check.fail(f"{label}: 종료 모듈(next_ids가 빈 모듈)이 없어 탐험이 끝나지 않는다")


def check_precedes_cycles(edges: list[dict], check: Check) -> None:
    """PRECEDES 관계의 순환 사이클(A → B → A)을 찾는다(D-032)."""
    graph: dict[str, list[str]] = {}
    for edge in edges:
        if edge.get("relation_type") != "PRECEDES":
            continue
        src, tgt = edge.get("source_id"), edge.get("target_id")
        if isinstance(src, str) and isinstance(tgt, str):
            graph.setdefault(src, []).append(tgt)

    state: dict[str, int] = {}  # 1 = 방문 중, 2 = 완료

    def visit(node: str, path: list[str]) -> None:
        state[node] = 1
        for nxt in graph.get(node, []):
            if state.get(nxt) == 1:
                start = path.index(nxt) if nxt in path else 0
                cycle = path[start:] + [nxt]
                check.fail(f"PRECEDES에 순환 사이클이 생겼다: {' → '.join(cycle)}")
            elif state.get(nxt) is None:
                visit(nxt, path + [nxt])
        state[node] = 2

    for node in list(graph):
        if state.get(node) is None:
            visit(node, [node])


def check_edges_and_refs(data: Data) -> Check:
    check = Check(2, "Edge 규칙 · 참조 ID · modules 그래프(도달 불가·고립)")
    for message in data.load_errors:
        check.fail(message)

    # Edge 규칙
    undirected_pairs: dict[tuple[frozenset, str], str] = {}
    for edge in data.edges:
        eid = edge.get("id", "")
        label = f"Edge '{eid}'"
        check_unknown_keys(edge, EDGE_KEYS, label, check)
        if edge.get("type") != "edge":
            check.fail(f"{label}: type이 'edge'가 아니다")
        if not isinstance(eid, str) or not ID_PATTERNS["edge"].match(eid):
            check.fail(f"{label}: ID 형식 오류")
        relation = edge.get("relation_type")
        if relation not in REL_TYPES:
            check.fail(f"{label}: relation_type 허용값 아님 {relation!r}")
            continue
        expected_direction = REL_TYPES[relation]
        if "direction" in edge and edge["direction"] != expected_direction:
            check.fail(f"{label}: direction '{edge['direction']}'가 자동 규칙 '{expected_direction}'과 다르다")
        src, tgt = edge.get("source_id"), edge.get("target_id")
        src_kind, tgt_kind = data.kind_of(src), data.kind_of(tgt)
        if not src_kind:
            check.fail(f"{label}: source_id '{src}'가 존재하지 않는다")
        if not tgt_kind:
            check.fail(f"{label}: target_id '{tgt}'가 존재하지 않는다")
        if src_kind in ("activity", "curriculum_path") or tgt_kind in ("activity", "curriculum_path"):
            check.fail(f"{label}: activity·curriculum_path는 Edge의 끝점이 될 수 없다(자체 참조 필드 사용)")
        if relation == "EXPLAINS":
            if src_kind == "concept" and tgt_kind == "concept":
                check.fail(f"{label}: EXPLAINS는 concept → phenomenon 전용이다 — concept → concept 설명 관계는 허용하지 않는다")
            elif src_kind != "concept" or tgt_kind != "phenomenon":
                check.fail(f"{label}: EXPLAINS는 concept → phenomenon 전용이다 ({src_kind} → {tgt_kind})")
        if isinstance(eid, str) and src and tgt:
            expected_id = "edge-" + src.split("-", 1)[1] + "-" + tgt.split("-", 1)[1]
            if eid != expected_id:
                check.fail(f"{label}: ID가 '출발-도착' 규칙과 다르다 (기대: {expected_id})")
        if relation in ("SHARES_MATH", "ANALOGY") and src and tgt:
            key = (frozenset((src, tgt)), relation)
            if key in undirected_pairs:
                check.fail(
                    f"{label}: undirected 역방향 중복 — '{undirected_pairs[key]}'와 같은 쌍·관계"
                )
            else:
                undirected_pairs[key] = eid
        check_text_list(edge, "conditions", label, check)
        check_ref_list(edge.get("source_ids", []), f"{label}.source_ids", ("source",), data, check)
        if relation == "PRECEDES":
            for role, node_id, node_kind in (("source_id", src, src_kind), ("target_id", tgt, tgt_kind)):
                category = data.index.get(node_id, {}).get("obj", {}).get("category") if node_kind == "concept" else None
                if node_kind != "concept" or category != "PROCESS":
                    check.fail(
                        f"{label}: PRECEDES는 양 끝점이 모두 PROCESS여야 한다 — "
                        f"{role} '{node_id}'의 유형이 {node_kind}, category가 {category}"
                    )
        if edge.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님 {edge.get('review_status')!r}")

    check_precedes_cycles(data.edges, check)

    # 노드별 참조
    for path, obj in data.phenomena:
        label = rel(path)
        check_unknown_keys(obj, PHEN_KEYS, label, check)
        for key in sorted(PHEN_REQUIRED):
            if key not in obj:
                check.fail(f"{label}: 필수 필드 '{key}' 누락")
        check_id("phenomenon", obj, path, check)
        if not isinstance(obj.get("title"), str) or not obj.get("title", "").strip():
            check.fail(f"{label}: title이 비었다")
        check_level_content(obj, label, check)
        check_text_list(obj, "observation_conditions", label, check)
        check_text_list(obj, "safety_notes", label, check)
        check_ref_list(obj.get("activity_ids", []), f"{label}.activity_ids", ("activity",), data, check)
        check_ref_list(obj.get("source_ids", []), f"{label}.source_ids", ("source",), data, check)
        if obj.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님 {obj.get('review_status')!r}")
        check_modules(obj, label, data, check)

    for path, obj in data.concepts:
        label = rel(path)
        check_unknown_keys(obj, CONCEPT_KEYS, label, check)
        for key in ("id", "type", "title", "definition", "category", "primary_domain",
                    "secondary_domains", "scientific_status", "level_content", "review_status"):
            if key not in obj:
                check.fail(f"{label}: 필수 필드 '{key}' 누락")
        check_id("concept", obj, path, check)
        check_level_content(obj, label, check)
        check_ref_list(obj.get("source_ids", []), f"{label}.source_ids", ("source",), data, check)
        if obj.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님 {obj.get('review_status')!r}")
        if obj.get("scientific_status") not in SCI_STATUS:
            check.fail(f"{label}: scientific_status 허용값 아님 {obj.get('scientific_status')!r}")

    for path, obj in data.activities:
        label = rel(path)
        check_unknown_keys(obj, ACTIVITY_KEYS, label, check)
        check_id("activity", obj, path, check)
        check_ref_list(obj.get("phenomenon_ids", []), f"{label}.phenomenon_ids", ("phenomenon",), data, check)
        check_ref_list(obj.get("concept_ids", []), f"{label}.concept_ids", ("concept",), data, check)
        check_ref_list(obj.get("source_ids", []), f"{label}.source_ids", ("source",), data, check)
        for lv in obj.get("levels", []):
            if lv not in LEVELS:
                check.fail(f"{label}: levels 허용값 아님 {lv!r}")
        if obj.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님 {obj.get('review_status')!r}")

    for path, obj in data.paths:
        label = rel(path)
        check_unknown_keys(obj, PATH_KEYS, label, check)
        check_id("curriculum_path", obj, path, check)
        if obj.get("target_level") not in LEVELS:
            check.fail(f"{label}: target_level 허용값 아님 {obj.get('target_level')!r}")
        if obj.get("sequence") not in SEQUENCE:
            check.fail(f"{label}: sequence 허용값 아님 {obj.get('sequence')!r}")
        check_ref_list(obj.get("node_ids", []), f"{label}.node_ids",
                       ("phenomenon", "concept", "activity"), data, check)
        if obj.get("review_status") not in REVIEW_STATES:
            check.fail(f"{label}: review_status 허용값 아님 {obj.get('review_status')!r}")

    for source in data.sources:
        label = f"source '{source.get('id')}'"
        check_unknown_keys(source, SOURCE_KEYS, label, check)
        if source.get("type") != "source":
            check.fail(f"{label}: type이 'source'가 아니다")
        sid = source.get("id", "")
        if not isinstance(sid, str) or not ID_PATTERNS["source"].match(sid):
            check.fail(f"{label}: ID 형식 오류")
        if source.get("source_type") not in SOURCE_TYPES:
            check.fail(f"{label}: source_type 허용값 아님 {source.get('source_type')!r}")
        year = source.get("publication_year")
        if year is not None and not isinstance(year, int):
            check.fail(f"{label}: publication_year가 정수/null이 아니다")

    # 고아 노드: 모듈·활동·경로·Edge 어디에서도 참조되지 않는 현상·개념·활동
    referenced: set[str] = set()
    for _, phenomenon in data.phenomena:
        referenced.update(phenomenon.get("activity_ids", []))
        for module in phenomenon.get("modules", []):
            if isinstance(module, dict):
                referenced.update(module.get("concept_ids", []))
                referenced.update(module.get("activity_ids", []))
    for _, activity in data.activities:
        referenced.update(activity.get("phenomenon_ids", []))
        referenced.update(activity.get("concept_ids", []))
    for _, path_obj in data.paths:
        referenced.update(path_obj.get("node_ids", []))
    for edge in data.edges:
        referenced.add(edge.get("source_id"))
        referenced.add(edge.get("target_id"))
    for collection, name in ((data.phenomena, "현상"), (data.concepts, "개념"), (data.activities, "활동")):
        for path, obj in collection:
            if obj.get("id") not in referenced:
                check.fail(f"{rel(path)}: 고아 노드 — 어떤 모듈·활동·경로·Edge에서도 참조되지 않는 {name}이다")

    for message in data.duplicates:
        check.fail(message)

    check.note(f"노드 {len(data.phenomena)}현상 / {len(data.concepts)}개념 / "
               f"{len(data.activities)}활동 / {len(data.paths)}경로, Edge {len(data.edges)}건")
    check.note(f"Edge 유형 분포: {edge_type_counts(data.edges)}")
    return check


def edge_type_counts(edges: list[dict]) -> str:
    counts: dict[str, int] = {}
    for edge in edges:
        rel = edge.get("relation_type")
        counts[rel] = counts.get(rel, 0) + 1
    return ", ".join(f"{k}={v}" for k, v in sorted(counts.items()))


# ------------------------------------------------------------------ ③ category
def check_categories(data: Data) -> Check:
    check = Check(3, "concept category 7종 사용·정의 부합")
    used: dict[str, list[str]] = {c: [] for c in CATEGORIES}
    rainbow_used: set[str] = set()

    for path, obj in data.concepts:
        label = rel(path)
        category = obj.get("category")
        if category not in CATEGORIES:
            check.fail(f"{label}: category 허용값 아님 {category!r} (phenomenon은 category가 아니다)")
            continue
        used[category].append(obj.get("id", ""))
        if RAINBOW in path.parents:
            rainbow_used.add(category)
        definition = obj.get("definition", "")
        if not isinstance(definition, str) or not definition.strip():
            check.fail(f"{label}: definition이 비었다")
        status = obj.get("scientific_status")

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

        # category 정의와 부합하는지 확인하는 구조적 규칙
        if category == "LAW":
            equations = [v.get("equation") for v in obj.get("level_content", {}).values()
                         if isinstance(v, dict) and v.get("equation")]
            if formula_required is not False and not equations:
                check.fail(
                    f"{label}: LAW인데 formula_required가 false가 아니고(기본값 true) 어떤 수준에도 equation이 없다"
                )
            elif formula_required is False and equations:
                check.note(
                    f"{label}: formula_required=false인데 equation이 있다 — 오류가 아니라 검토 알림이다(수식 유무만으로 법칙 성격을 판정하지 않는다)"
                )
            if status != "ESTABLISHED":
                check.fail(f"{label}: LAW의 scientific_status가 ESTABLISHED가 아니다 ({status})")
        if category == "MODEL":
            if status not in ("STANDARD_MODEL", "APPROXIMATION"):
                check.fail(f"{label}: MODEL의 scientific_status가 STANDARD_MODEL/APPROXIMATION이 아니다 ({status})")
            if not ("단순화" in definition or "이상화" in definition):
                check.fail(f"{label}: MODEL 정의에 단순화·이상화 표현이 없다")
        if category == "THEORY":
            if status not in ("ESTABLISHED", "FRONTIER"):
                check.fail(f"{label}: THEORY의 scientific_status가 ESTABLISHED/FRONTIER가 아니다 ({status})")
            if not ("이론" in definition or "체계" in definition):
                check.fail(f"{label}: THEORY 정의에 이론 체계 서술이 없다")
        if category == "PRINCIPLE" and status != "ESTABLISHED":
            check.fail(f"{label}: PRINCIPLE의 scientific_status가 ESTABLISHED가 아니다 ({status})")
        if category == "OBJECT" and status != "ESTABLISHED":
            check.fail(f"{label}: OBJECT의 scientific_status가 ESTABLISHED가 아니다 ({status})")

        for item in obj.get("common_misconceptions", []):
            if not isinstance(item, dict) or set(item) != {
                "misconception", "why_wrong", "correct_explanation", "check_question"
            }:
                check.fail(f"{label}: 오개념 항목의 4요소 구조가 아니다")
            elif not all(isinstance(v, str) and v.strip() for v in item.values()):
                check.fail(f"{label}: 오개념 항목에 빈 값이 있다")

    for path, obj in data.phenomena:
        if "category" in obj:
            check.fail(f"{rel(path)}: 현상 데이터에 category가 있다(현상은 category가 아니다)")

    missing_all = [c for c, items in used.items() if not items]
    if missing_all:
        check.fail(f"파일럿 전체에서 사용되지 않은 category: {missing_all}")
    missing_rainbow = [c for c in LEGACY_CATEGORIES if c not in rainbow_used]
    if missing_rainbow:
        check.fail(f"무지개 파일럿 개념에서 사용되지 않은 category: {missing_rainbow}")
    if "PROCESS" not in rainbow_used:
        check.note("무지개 파일럿에는 PROCESS 예시가 없다 — PROCESS는 범용성 파일럿에서 도입된 분류라 무지개에서는 기존 6종만 확인한다(D-032)")
    else:
        check.note("무지개 파일럿 PROCESS 예시: " + ", ".join(used["PROCESS"][:3]))

    check.note("category 사용: " + ", ".join(f"{c}={len(used[c])}" for c in CATEGORIES))
    for category in CATEGORIES:
        check.note(f"  {category}: {CATEGORY_KO[category]} — 예: {', '.join(used[category][:2])}")
    return check


# ------------------------------------------------------------------ ④ 시뮬레이션
def traverse(phenomenon: dict, choices: dict[str, str] | None = None) -> list[str]:
    """선택 규칙에 따라 탐험 경로를 계산한다. next_ids가 order보다 우선한다."""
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


def check_simulation(data: Data) -> Check:
    check = Check(4, "modules 배열 수정만으로 탐험 순서·분기 변경(시뮬레이션)")
    rainbow = next((obj for path, obj in data.phenomena if obj.get("id") == "phen-rainbow"), None)
    if rainbow is None:
        check.fail("phen-rainbow를 찾지 못해 시뮬레이션할 수 없다")
        return check

    source_file = RAINBOW / "phen-rainbow.json"
    before_bytes = source_file.read_bytes()
    base = traverse(rainbow)
    check.note("기준 경로: " + " → ".join(base))

    # 변형 1: 분기 선택지 순서만 바꾼다(첫 선택지가 달라짐).
    variant1 = copy.deepcopy(rainbow)
    for module in variant1["modules"]:
        if module.get("next_options"):
            module["next_options"] = list(reversed(module["next_options"]))
    sub = Check(4, "variant1")
    check_modules(variant1, "variant1", data, sub)
    seq1 = traverse(variant1)
    if seq1 == base:
        check.fail("변형 1(선택지 순서 변경)이 탐험 경로를 바꾸지 못했다")
    else:
        check.note("변형 1(선택지 순서 반전) 경로: " + " → ".join(seq1))
    if sub.errors:
        check.fail("변형 1이 검증을 통과하지 못했다: " + "; ".join(sub.errors))

    # 변형 2: order 값만 뒤집는다 → order는 표시 순서일 뿐 이동에는 쓰이지 않아야 한다.
    variant2 = copy.deepcopy(rainbow)
    orders = sorted((m["order"] for m in variant2["modules"]), reverse=True)
    for module, order in zip(variant2["modules"], orders):
        module["order"] = order
    sub = Check(4, "variant2")
    check_modules(variant2, "variant2", data, sub)
    seq2 = traverse(variant2)
    if seq2 != base:
        check.fail("order 변경이 탐험 경로를 바꿨다 — order는 표시용이어야 한다(안건 4-6)")
    else:
        check.note("변형 2(order 역순): 경로 동일 — 이동은 next_ids 우선임을 확인")
    if sub.errors:
        check.fail("변형 2가 검증을 통과하지 못했다: " + "; ".join(sub.errors))

    # 변형 3: 분기 순서를 바꿔 다른 모듈을 먼저 지나가게 한다(재합류 유지).
    variant3 = copy.deepcopy(rainbow)
    target = next(m for m in variant3["modules"] if m["id"] == "mod-rainbow-droplet-path")
    target["next_ids"] = list(reversed(target["next_ids"]))
    target["next_options"] = list(reversed(target["next_options"]))
    sub = Check(4, "variant3")
    check_modules(variant3, "variant3", data, sub)
    seq3 = traverse(variant3)
    if seq3 == base:
        check.fail("변형 3(next_ids·선택지 재배선)이 탐험 경로를 바꾸지 못했다")
    else:
        check.note("변형 3(분기 순서 교체) 경로: " + " → ".join(seq3))
    if sub.errors:
        check.fail("변형 3이 검증을 통과하지 못했다: " + "; ".join(sub.errors))

    # 변형 4: 모듈을 추가하고 마지막 모듈에서 연결한다.
    variant4 = copy.deepcopy(rainbow)
    variant4["modules"].append({
        "id": "mod-rainbow-added",
        "type": "extension",
        "principle_tag": "connect-extend",
        "order": 110,
        "next_ids": [],
        "title": "추가한 모듈",
        "learner_prompt": "모듈을 추가해도 코드 수정 없이 탐험에 포함되는지 확인한다.",
        "concept_ids": [],
        "activity_ids": [],
    })
    last = next(m for m in variant4["modules"] if m["id"] == "mod-rainbow-extension")
    last["next_ids"] = ["mod-rainbow-added"]
    sub = Check(4, "variant4")
    check_modules(variant4, "variant4", data, sub)
    seq4 = traverse(variant4)
    if seq4[-1] != "mod-rainbow-added":
        check.fail("변형 4(모듈 추가)가 탐험 경로에 반영되지 않았다")
    else:
        check.note("변형 4(모듈 추가) 경로: " + " → ".join(seq4))
    if sub.errors:
        check.fail("변형 4가 검증을 통과하지 못했다: " + "; ".join(sub.errors))

    # 같은 모듈 집합에서 선택지만 바꿔도 경로가 갈라지는지(선택지 → 이동 대상 일치).
    branch_module = next(m for m in rainbow["modules"] if len(m.get("next_options") or []) >= 2)
    options = branch_module["next_options"]
    other_choice = {branch_module["id"]: options[1]["option_id"]}
    seq_choice = traverse(rainbow, other_choice)
    if seq_choice == base:
        check.fail(f"'{branch_module['id']}'에서 다른 선택지를 골라도 경로가 같다(분기 미작동)")
    else:
        check.note(f"선택지 '{options[1]['option_id']}' 선택 시 경로: " + " → ".join(seq_choice))

    if source_file.read_bytes() != before_bytes:
        check.fail("시뮬레이션이 원본 phen-rainbow.json을 변경했다(메모리에서만 수정해야 한다)")
    else:
        check.note("원본 파일 무변경 확인(모든 변형은 deepcopy 메모리에서만 수행)")
    return check


# ------------------------------------------------------------------ ⑤ 재사용성
def check_reusability(data: Data) -> Check:
    check = Check(5, "타 현상 재사용성 스모크 테스트(번개·오로라·일식·소리·자석)")
    phenomena = [(path, obj) for path, obj in data.phenomena if REUSE in path.parents]
    check.note(f"재사용성 대상 현상 {len(phenomena)}종: " + ", ".join(obj.get("id", "?") for _, obj in phenomena))
    if len(phenomena) < 3:
        check.fail(f"재사용성 테스트 현상이 {len(phenomena)}종뿐이다(최소 3종 필요)")

    rainbow_phen = next((obj for path, obj in data.phenomena if obj.get("id") == "phen-rainbow"), {})
    rainbow_keys = set(rainbow_phen)
    rainbow_module_keys = {k for m in rainbow_phen.get("modules", []) for k in m}

    branch_count = 0
    for path, obj in phenomena:
        label = rel(path)
        extra = set(obj) - PHEN_KEYS
        if extra:
            check.fail(f"{label}: 무지개 스키마 밖의 필드를 요구한다 {sorted(extra)}")
        missing = PHEN_REQUIRED - set(obj)
        if missing:
            check.fail(f"{label}: 무지개 파일럿과 달리 필수 필드가 빠졌다 {sorted(missing)}")
        for module in obj.get("modules", []):
            extra_m = set(module) - MODULE_KEYS
            if extra_m:
                check.fail(f"{label} 모듈 '{module.get('id')}': 스키마 밖 필드 {sorted(extra_m)}")
            if module.get("next_options"):
                branch_count += 1
        sub = Check(5, label)
        check_modules(obj, label, data, sub)
        if sub.errors:
            for message in sub.errors:
                check.fail(message)

    if branch_count == 0:
        check.fail("재사용성 현상 중 next_options로 분기하는 모듈이 하나도 없다")

    # 무지개에만 나타나는 필드(예외 필드)가 있는지: 두 집합의 차이를 본다.
    reuse_keys = {k for _, obj in phenomena for k in obj}
    reuse_module_keys = {k for _, obj in phenomena for m in obj.get("modules", []) for k in m}
    rainbow_only = (rainbow_keys - reuse_keys) | (rainbow_module_keys - reuse_module_keys)
    if rainbow_only:
        check.note(f"무지개에만 있는 필드: {sorted(rainbow_only)} — 재사용성 데이터도 같은 필드를 쓸 수 있는지 확인 필요")
    else:
        check.note("무지개 전용 예외 필드 없음: 모든 현상이 같은 필드 집합을 쓴다")

    # 서로 다른 폴더의 개념 노드를 공유하는지(현상 간 재사용).
    shared = []
    for edge in data.edges:
        src_kind = data.kind_of(edge.get("source_id"))
        tgt_kind = data.kind_of(edge.get("target_id"))
        src_path = data.index.get(edge.get("source_id"), {}).get("path")
        tgt_path = data.index.get(edge.get("target_id"), {}).get("path")
        if src_path and tgt_path and (RAINBOW in src_path.parents) != (RAINBOW in tgt_path.parents):
            shared.append(f"{edge.get('id')} ({edge.get('source_id')} → {edge.get('target_id')})")
    check.note(f"파일럿 폴더를 넘나드는 참조 {len(shared)}건: " + (", ".join(shared) if shared else "없음"))

    # 재사용성 현상에 붙은 개념이 모두 같은 스키마를 쓰는지
    check.note(f"분기 모듈(next_options) {branch_count}개 — 무지개와 같은 분기 구조가 그대로 동작")
    return check


# ------------------------------------------------------------------ 실행
def main() -> int:
    print("SCIENCE UNIVERSE — Phase 1 파일럿 검증")
    print(f"대상: {ROOT}")
    print("=" * 78)

    data = load_data()
    checks = [
        check_domains(data),
        check_edges_and_refs(data),
        check_categories(data),
        check_simulation(data),
        check_reusability(data),
    ]

    for check in checks:
        status = "PASS" if check.passed else "FAIL"
        print(f"\n[{check.number}/5] {check.title}")
        print(f"  결과: {status} (오류 {len(check.errors)}건)")
        for note in check.notes:
            print(f"  · {note}")
        for error in check.errors:
            print(f"  ✗ {error}")

    failed = [c for c in checks if not c.passed]
    print("\n" + "=" * 78)
    print("종합 결과")
    for check in checks:
        print(f"  검사 {check.number}: {'PASS' if check.passed else 'FAIL'} — {check.title}")
    total_errors = sum(len(c.errors) for c in checks)
    print(f"  총 오류 {total_errors}건 / 노드 {len(data.phenomena) + len(data.concepts) + len(data.activities) + len(data.paths)}개, "
          f"Edge {len(data.edges)}건, category {len({o.get('category') for _, o in data.concepts})}종")
    if failed:
        print("  판정: FAIL — 위 오류를 수정해야 한다.")
        return 1
    print("  판정: PASS — 5대 검증을 모두 통과했다.")
    print("  주의: 이 검사는 데이터 구조만 검사하며 과학적 정확성을 보증하지 않는다(D-026).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
