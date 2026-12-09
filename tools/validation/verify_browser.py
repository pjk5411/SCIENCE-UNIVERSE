#!/usr/bin/env python3
"""SCIENCE UNIVERSE MVP 화면 검증 (브라우저)

로컬 HTTP 서버를 띄우고 Playwright(Chromium)로 실제 화면을 열어 확인한다.
  - 콘솔 오류·페이지 예외 0건
  - 390×844 모바일에서 가로 스크롤 없음
  - 홈: 영역 칩 7개(전체+6), 현상 카드 2개, 지도 노드 8개
  - 탐험: 시작 모듈, 수준 탭, 개념 드로어, 분기 이동, 활동 모달
  - 1280×900 데스크톱: 개요가 오른쪽 사이드에 놓이는 2단 구성

실행(저장소 루트에서):
    LD_LIBRARY_PATH=/workspace/libs/usr/lib/x86_64-linux-gnu \
    PLAYWRIGHT_BROWSERS_PATH=/workspace/pw-browsers \
    python3 tools/validation/verify_browser.py --shots /tmp/su-shots

--url 을 주면 로컬 서버 대신 그 주소를 연다(GitHub Pages 확인용).
"""
from __future__ import annotations

import argparse
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO = Path(__file__).resolve().parents[2]
failures: list[str] = []


def check(cond: bool, message: str) -> None:
    print(("  ✓ " if cond else "  ✗ ") + message)
    if not cond:
        failures.append(message)


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args, **kwargs):  # noqa: D401 - quiet server
        pass


def start_server() -> tuple[ThreadingHTTPServer, int]:
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(REPO)))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, httpd.server_address[1]


def collect_errors(page):
    errors: list[str] = []
    page.on("pageerror", lambda exc: errors.append(f"pageerror: {exc}"))
    page.on("console", lambda msg: errors.append(f"console.{msg.type}: {msg.text}")
            if msg.type == "error" else None)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="")
    parser.add_argument("--shots", default="")
    args = parser.parse_args()
    shots = Path(args.shots) if args.shots else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)

    httpd = None
    base = args.url.rstrip("/") + "/" if args.url else ""
    if not base:
        httpd, port = start_server()
        base = f"http://127.0.0.1:{port}/"

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()

            print("[모바일 390×844]")
            ctx = browser.new_context(viewport={"width": 390, "height": 844},
                                      device_scale_factor=2, is_mobile=True, has_touch=True)
            page = ctx.new_page()
            errors = collect_errors(page)
            page.goto(base + "#/", wait_until="load")
            page.wait_for_selector(".phen-card", timeout=20000)
            page.wait_for_timeout(1200)

            check(page.title().startswith("과학 유니버스"), "문서 제목")
            check(page.locator(".chip[data-domain]").count() == 7, "영역 칩 7개(전체 + 6대 영역)")
            check(page.locator(".phen-card").count() == 2, "현상 카드 2개")
            check(page.locator(".mnode").count() == 8, "지도 기본 노드 8개(영역 6 + 현상 2)")
            no_overflow = page.evaluate(
                "() => document.documentElement.scrollWidth <= window.innerWidth + 1")
            check(no_overflow, "가로 스크롤 없음")
            ready_marks = page.locator(".mnode .m-sub", has_text="준비 중").count()
            check(ready_marks == 4, "현상이 없는 영역 4개를 '준비 중'으로 표시")
            if shots:
                page.screenshot(path=str(shots / "01_home_390.png"), full_page=True)

            page.locator('.mnode.kind-phenomenon[data-node="phen-rainbow"]').dispatch_event("click")
            page.wait_for_timeout(900)
            check(page.locator(".mnode.kind-concept").count() > 0, "현상 탭 → 개념 노드 펼침")
            if shots:
                page.screenshot(path=str(shots / "02_map_focus_390.png"))

            page.goto(base + "#/phen/phen-rainbow", wait_until="load")
            page.wait_for_selector(".module-card .module-title", timeout=20000)
            page.wait_for_timeout(600)
            check("무지개를 관찰하기" in page.inner_text(".module-title"), "시작 모듈은 start_module_id")
            check(page.locator("[data-level]").count() >= 4, "수준 탭 4개 이상")
            check(page.locator("#overview .ov-summary").count() == 1, "개요 카드(summary)")
            check(page.locator("#overview .safety").count() == 1, "안전 안내(경고 스타일)")
            check(page.locator("#relations .edge").count() > 0, "관계망 Edge 표시")

            page.locator(".cchip").first.click()
            page.wait_for_selector("#concept-sheet.open", timeout=5000)
            check(page.locator("#sheet-body .def").count() == 1, "개념 드로어 정의")
            check(page.locator("#sheet-badges .badge").count() >= 2, "개념 배지(category·review)")
            if shots:
                page.screenshot(path=str(shots / "03_concept_drawer_390.png"))
            page.keyboard.press("Escape")
            page.wait_for_timeout(400)
            check(not page.locator("#concept-sheet").evaluate("el => el.classList.contains('open')"),
                  "Escape 로 드로어 닫힘")

            page.click('[data-goto="mod-rainbow-question"]')
            page.wait_for_timeout(500)
            check(page.locator(".branch-btn").count() == 2, "질문 모듈의 갈래 2개")
            page.locator(".branch-btn").nth(1).click()
            page.wait_for_timeout(500)
            check(len(page.locator(".crumb").all()) == 3, "방문 경로 빵부스러기 3개")
            check("빛의 분산" in page.inner_text(".module-card"), "분기 이동 후 개념 표시")

            for target in ["mod-rainbow-droplet-path", "mod-rainbow-prism-compare"]:
                page.click(f'[data-goto="{target}"]')
                page.wait_for_timeout(400)
            check(page.locator(".activity-card").count() == 1, "활동이 있는 모듈에만 활동 카드")
            page.locator(".activity-card").click()
            page.wait_for_selector("#activity-modal.open", timeout=5000)
            check("프리즘" in page.inner_text("#act-title"), "활동 모달 제목")
            if shots:
                page.screenshot(path=str(shots / "04_activity_modal_390.png"))
            page.keyboard.press("Escape")
            page.wait_for_timeout(300)

            page.click('[data-level="high"]')
            page.wait_for_timeout(400)
            check(page.locator('[data-level="high"]').get_attribute("aria-pressed") == "true",
                  "수준 탭 전환(고등)")
            if shots:
                page.screenshot(path=str(shots / "05_explorer_high_390.png"), full_page=True)

            check(not errors, f"콘솔 오류 0건 (수집: {errors[:3]})")
            ctx.close()

            print("[데스크톱 1280×900]")
            ctx2 = browser.new_context(viewport={"width": 1280, "height": 900})
            page2 = ctx2.new_page()
            errors2 = collect_errors(page2)
            page2.goto(base + "#/phen/phen-cellular-respiration", wait_until="load")
            page2.wait_for_selector(".module-card .module-title", timeout=20000)
            page2.wait_for_timeout(700)
            side_left = page2.locator("#overview").bounding_box()
            module_box = page2.locator(".module-card").bounding_box()
            check(bool(side_left and module_box and side_left["x"] > module_box["x"]),
                  "데스크톱: 개요가 오른쪽 사이드")
            check("숨이 차고 따뜻해지는 몸" in page2.inner_text(".module-title"), "세포 호흡 시작 모듈")
            page2.click('[data-level="high"]')
            page2.wait_for_timeout(400)
            check(page2.locator("#overview .equation").count() > 0, "고등 수준 수식 표시")
            if shots:
                page2.screenshot(path=str(shots / "06_explorer_1280.png"))
            check(not errors2, f"데스크톱 콘솔 오류 0건 (수집: {errors2[:3]})")

            browser.close()
    finally:
        if httpd:
            httpd.shutdown()
            httpd.server_close()

    print()
    if failures:
        print(f"판정: FAIL — {len(failures)}건")
        for item in failures:
            print("  · " + item)
        return 1
    print("판정: PASS — 모든 화면 검사를 통과했다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
