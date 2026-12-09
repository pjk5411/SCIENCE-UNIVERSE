#!/usr/bin/env python3
"""SCIENCE UNIVERSE MVP 화면 검증 (데이터·경로·참조)

1) app/manifest.json 이 가리키는 모든 파일이 존재하고 JSON 으로 읽히는지 확인한다.
2) 화면과 같은 참조 검사를 파이썬으로 다시 수행한다.
   - ID 중복, 모듈·개념·활동·출처·교차 원리 참조, Edge 끝점, next_options 대상
   - level_content 6키, 시작점에서 도달할 수 없는 모듈
3) 로컬 HTTP 서버(임의 포트)를 띄워 manifest 의 모든 fetch 경로가 200 OK 인지 확인한다.
4) 보호 대상(00~10 문서, pilot/rainbow, pilot/reusability, pilot/schema,
   파일럿 검증기)이 HEAD 커밋과 비교해 수정되지 않았는지 확인한다.

실행:
    python3 tools/validation/verify_app.py

종료 코드: 모든 검사 통과 시 0, 아니면 1.
이 검사는 데이터 구조와 경로만 검사하며 과학적 정확성을 보증하지 않는다.
"""
from __future__ import annotations

import json
import subprocess
import sys
import threading
import urllib.request
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MANIFEST = REPO / "app" / "manifest.json"
LEVEL_KEYS = ["preschool", "elementary", "middle", "high", "university", "advanced"]
PROTECTED = [
    "00_START_HERE.md", "01_PROJECT_CHARTER.md", "02_MASTER_DESIGN.md", "03_DECISION_LOG.md",
    "04_ROADMAP.md", "05_AI_WORK_RULES.md", "06_DATA_SCHEMA.md", "07_CONTENT_STANDARDS.md",
    "08_CHANGELOG.md", "09_TASK_BOARD.md", "10_PHASE1_DATA_DESIGN.md",
    "pilot/rainbow", "pilot/reusability", "pilot/schema",
    "pilot/validate_pilot.py", "pilot/negative_tests.py",
]
APP_FILES = ["index.html", "app/styles.css", "app/loader.js", "app/main.js", "app/manifest.json"]

errors: list[str] = []
warnings: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"파일 없음: {path.relative_to(REPO)}")
    except json.JSONDecodeError as exc:
        fail(f"JSON 문법 오류: {path.relative_to(REPO)} — {exc}")
    return None


def index(items, label):
    out = {}
    for item in items:
        if not isinstance(item, dict):
            fail(f"{label}: 객체가 아닌 항목")
            continue
        key = item.get("id")
        if not key:
            fail(f"{label}: id 없는 항목")
            continue
        if key in out:
            fail(f"{label}: ID 중복 — {key}")
            continue
        out[key] = item
    return out


def collect_files(manifest: dict) -> tuple[dict, list[Path]]:
    base = (MANIFEST.parent / str(manifest.get("base", "./"))).resolve()
    files: dict[str, list[Path]] = {k: [] for k in
                                    ["phenomena", "concepts", "activities", "edges", "sources", "crossPrinciples"]}
    paths: list[Path] = []
    for kind in files:
        for entry in manifest.get(kind, []):
            rel = entry.get("file")
            if not rel:
                fail(f"manifest {kind}: file 없는 항목")
                continue
            path = (base / rel).resolve()
            files[kind].append(path)
            paths.append(path)
    return files, paths


def check_data(manifest: dict) -> dict:
    files, paths = collect_files(manifest)
    raw = {k: [] for k in files}
    for kind, plist in files.items():
        for path in plist:
            data = load_json(path)
            if data is None:
                continue
            if kind == "edges":
                edges = data.get("edges") if isinstance(data, dict) else None
                if not isinstance(edges, list):
                    fail(f"{path.relative_to(REPO)}: edges 배열 없음")
                    continue
                for edge in edges:
                    item = dict(edge)
                    item["__file"] = str(path.relative_to(REPO))
                    raw[kind].append(item)
            elif kind == "sources":
                sources = data.get("sources") if isinstance(data, dict) else None
                if not isinstance(sources, list):
                    fail(f"{path.relative_to(REPO)}: sources 배열 없음")
                    continue
                raw[kind].extend(sources)
            elif kind == "crossPrinciples":
                principles = data.get("cross_principles") if isinstance(data, dict) else None
                if not isinstance(principles, list):
                    fail(f"{path.relative_to(REPO)}: cross_principles 배열 없음")
                    continue
                raw[kind].extend(principles)
            else:
                items = data if isinstance(data, list) else [data]
                raw[kind].extend(items)

    phenomena = index(raw["phenomena"], "현상")
    concepts = index(raw["concepts"], "개념")
    activities = index(raw["activities"], "활동")
    sources = index(raw["sources"], "출처")
    cross_principles = index(raw["crossPrinciples"], "교차 원리")
    edges = index(raw["edges"], "Edge")
    scope = {}
    for entry in manifest.get("concepts", []):
        scope[entry["id"]] = entry.get("scope", "core")

    def check_sources(owner, where):
        for sid in owner.get("source_ids", []) or []:
            if sid not in sources:
                fail(f"{where}: 출처 ID 없음 — {sid}")

    def check_concepts(ids, where):
        for cid in ids or []:
            if cid not in concepts:
                fail(f"{where}: 개념 ID 없음 — {cid}")

    for pid, phen in phenomena.items():
        where = f"현상 {pid}"
        for field in ("title", "summary", "primary_domain", "start_module_id"):
            if not isinstance(phen.get(field), str) or not phen.get(field).strip():
                fail(f"{where}: {field} 없음")
        modules = phen.get("modules")
        if not isinstance(modules, list) or not modules:
            fail(f"{where}: modules 비어 있음")
            continue
        by_id = {}
        for mod in modules:
            mid = mod.get("id")
            if not mid:
                fail(f"{where}: id 없는 모듈")
                continue
            if mid in by_id:
                fail(f"{where}: 모듈 ID 중복 — {mid}")
            by_id[mid] = mod
            if not isinstance(mod.get("next_ids"), list):
                fail(f"{where} {mid}: next_ids 배열 아님")
            check_concepts(mod.get("concept_ids"), f"{where} {mid}")
            for aid in mod.get("activity_ids", []) or []:
                if aid not in activities:
                    fail(f"{where} {mid}: 활동 ID 없음 — {aid}")
            for opt in mod.get("next_options", []) or []:
                target = opt.get("target_id")
                if not target:
                    fail(f"{where} {mid}: target_id 없는 선택지")
                elif target not in (mod.get("next_ids") or []):
                    fail(f"{where} {mid}: 선택지 대상이 next_ids에 없음 — {target}")
        for mid, mod in by_id.items():
            for nxt in mod.get("next_ids", []) or []:
                if nxt not in by_id:
                    fail(f"{where} {mid}: 다음 모듈 ID 없음 — {nxt}")
        if phen.get("start_module_id") not in by_id:
            fail(f"{where}: start_module_id 없음 — {phen.get('start_module_id')}")
        else:
            seen, stack = set(), [phen["start_module_id"]]
            while stack:
                cur = stack.pop()
                if cur in seen:
                    continue
                seen.add(cur)
                stack.extend(by_id.get(cur, {}).get("next_ids", []) or [])
            unreachable = sorted(set(by_id) - seen)
            if unreachable:
                warn(f"{where}: 시작점에서 도달 불가 — {', '.join(unreachable)}")
        for aid in phen.get("activity_ids", []) or []:
            if aid not in activities:
                fail(f"{where}: 활동 ID 없음 — {aid}")
        check_sources(phen, where)
        for cpr in phen.get("cross_principles", []) or []:
            if cpr not in cross_principles:
                fail(f"{where}: 교차 원리 ID 없음 — {cpr}")
        lc = phen.get("level_content")
        if not isinstance(lc, dict):
            fail(f"{where}: level_content 없음")
        else:
            missing = [k for k in LEVEL_KEYS if k not in lc]
            if missing:
                warn(f"{where}: level_content 키 누락 — {', '.join(missing)}")
        for mid, mod in by_id.items():
            for cid in mod.get("concept_ids", []) or []:
                if scope.get(cid) == "reference":
                    warn(f"{where} {mid}: 읽기 전용 참조 개념 직접 사용 — {cid}")

    for cid, concept in concepts.items():
        where = f"개념 {cid}"
        for field in ("title", "definition", "category", "primary_domain", "scientific_status", "review_status"):
            if not isinstance(concept.get(field), str) or not concept.get(field).strip():
                fail(f"{where}: {field} 없음")
        check_sources(concept, where)
        for cpr in concept.get("cross_principles", []) or []:
            if cpr not in cross_principles:
                fail(f"{where}: 교차 원리 ID 없음 — {cpr}")

    for aid, act in activities.items():
        where = f"활동 {aid}"
        if not act.get("title"):
            fail(f"{where}: title 없음")
        for pid in act.get("phenomenon_ids", []) or []:
            if pid not in phenomena:
                fail(f"{where}: 현상 ID 없음 — {pid}")
        check_concepts(act.get("concept_ids"), where)
        check_sources(act, where)

    out_of_scope = []
    for eid, edge in edges.items():
        where = f"Edge {eid}"
        for field in ("source_id", "target_id", "relation_type"):
            if not edge.get(field):
                fail(f"{where}: {field} 없음")
        skip = False
        for end in (edge.get("source_id"), edge.get("target_id")):
            if not end or end in concepts or end in phenomena:
                continue
            if end.startswith("phen-"):
                skip = True  # MVP에 싣지 않은 현상을 가리키는 Edge
            else:
                fail(f"{where}: Edge 끝점 없음 — {end}")
        if skip:
            out_of_scope.append(eid)
            continue
        if edge.get("source_id") == edge.get("target_id"):
            fail(f"{where}: 시작과 끝이 같음")
        check_sources(edge, where)

    if out_of_scope:
        warn(f"MVP 범위 밖 현상을 가리키는 Edge {len(out_of_scope)}건은 화면에서 제외: {', '.join(out_of_scope)}")
    return {
        "outOfScopeEdges": out_of_scope,
        "files": len(paths),
        "phenomena": len(phenomena),
        "concepts": len(concepts),
        "activities": len(activities),
        "edges": len(edges),
        "sources": len(sources),
        "cross_principles": len(cross_principles),
        "scope": scope,
    }


def check_http(manifest: dict) -> int:
    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, *args, **kwargs):
            pass

    handler = partial(QuietHandler, directory=str(REPO))
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    checked = 0
    try:
        base = f"http://127.0.0.1:{port}/"
        base_dir = str(manifest.get("base", "./"))
        urls = [base + f for f in APP_FILES]
        for entry in manifest.get("phenomena", []) + manifest.get("concepts", []) + \
                manifest.get("activities", []) + manifest.get("edges", []) + \
                manifest.get("sources", []) + manifest.get("crossPrinciples", []):
            urls.append(base + str(Path(base_dir) / entry["file"]).replace("\\", "/"))
        for url in urls:
            try:
                with urllib.request.urlopen(url, timeout=10) as res:
                    status = res.status
                    body = res.read()
            except Exception as exc:  # noqa: BLE001 - 검사 결과로 보고
                fail(f"HTTP 실패: {url} — {exc}")
                continue
            checked += 1
            if status != 200:
                fail(f"HTTP {status}: {url}")
            if url.endswith(".json"):
                try:
                    json.loads(body.decode("utf-8"))
                except Exception as exc:  # noqa: BLE001
                    fail(f"응답 JSON 해석 실패: {url} — {exc}")
    finally:
        httpd.shutdown()
        httpd.server_close()
    return checked


def check_protected() -> None:
    for args in (["git", "diff", "--quiet", "HEAD", "--", *PROTECTED],
                 ["git", "status", "--porcelain", "--untracked-files=all", "--", *PROTECTED]):
        result = subprocess.run(args, cwd=REPO, capture_output=True, text=True)
        if args[1] == "diff" and result.returncode != 0:
            fail("보호 대상이 HEAD와 다릅니다: " + subprocess.run(
                ["git", "diff", "--name-only", "HEAD", "--", *PROTECTED],
                cwd=REPO, capture_output=True, text=True).stdout.strip())
        if args[1] == "status" and result.stdout.strip():
            fail("보호 대상에 새 파일/변경: " + result.stdout.strip().replace("\n", ", "))


def main() -> int:
    print("SCIENCE UNIVERSE — MVP 화면 검증")
    print("=" * 70)
    if not MANIFEST.exists():
        print("app/manifest.json 이 없습니다.")
        return 1
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    stats = check_data(manifest)
    print(f"[1/3] manifest 데이터 {stats['files']}개 파일 · JSON 파싱")
    print(f"      현상 {stats['phenomena']} · 개념 {stats['concepts']} · 활동 {stats['activities']} · "
          f"Edge {stats['edges']} · 출처 {stats['sources']} · 교차 원리 {stats['cross_principles']}")
    print(f"[2/3] HTTP 200 확인")
    checked = check_http(manifest)
    print(f"      {checked}개 URL 응답 확인")
    print("[3/3] 보호 대상 무변경")
    check_protected()

    if warnings:
        print(f"\n경고 {len(warnings)}건")
        for msg in warnings:
            print("  · " + msg)
    if errors:
        print(f"\n오류 {len(errors)}건")
        for msg in errors:
            print("  ✗ " + msg)
        print("\n판정: FAIL")
        return 1
    print("\n판정: PASS — manifest 경로·참조 오류 0건, 보호 대상 변경 0건")
    return 0


if __name__ == "__main__":
    sys.exit(main())
