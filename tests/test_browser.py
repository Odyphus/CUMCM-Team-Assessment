"""Exercise the distributed HTML in fresh, offline browser contexts."""
import json
import os
import re
import unittest
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

HTML = Path(os.getenv("TEAM_HTML", Path(__file__).resolve().parents[1] / "CUMCM-Team-Assessment.html"))
STORAGE = "cumcm-teamscope-v2"
INVALID = re.compile(r"undefined|NaN|Infinity|\[object Object\]")
ITEMS = [f"{s}{n}" for s in "ABCG" for n in range(1, 13 if s == "G" else 11)]


def member(n, level=5):
    return {
        "schema": "cumcm-teamscope-member",
        "schemaVersion": 2,
        "version": "2.0.0",
        "memberId": f"fixture-{n}",
        "profile": {"name": f"队员{n}", "questionPreference": {"A": 1, "B": 0, "C": 2}},
        "ratings": {i: level for i in ITEMS},
        "evidence": {i: 3 for i in ITEMS},
        "roles": {"modeler": 3, "programmer": 2, "writer": 2},
        "scenarios": {},
    }


def upload(entry):
    data = entry if isinstance(entry, bytes) else json.dumps(entry, ensure_ascii=False).encode()
    return {"name": "example.json", "mimeType": "application/json", "buffer": data}


class BrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pw = sync_playwright().start()
        cls.addClassCleanup(pw.stop)
        cls.browser = pw.chromium.launch(channel=os.getenv("TEAM_BROWSER") or None, headless=True)
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        self.context = self.browser.new_context(offline=True, reduced_motion="reduce", color_scheme="light")
        self.addCleanup(self.context.close)
        self.alerts = []
        self.context.on("request", lambda r: self.alerts.append(r.url) if r.url.startswith("http") else None)
        self.p = self.new_page()
        self.el = self.p.locator

    def new_page(self):
        p = self.context.new_page()
        p.set_default_timeout(5000)
        p.on("pageerror", lambda e: self.alerts.append(str(e)))
        p.on("console", lambda m: self.alerts.append(m.text) if m.type == "error" else None)
        url = HTML.resolve().as_uri()
        p.goto(url)
        self.assertEqual(p.url, url)
        self.assertIn("数学建模", p.title())
        return p

    def tearDown(self):
        self.assertNotRegex(self.el("body").inner_text(), INVALID)
        self.assertFalse(self.alerts)

    def download(self, button):
        with self.p.expect_download() as event:
            self.el(button).click()
        data = event.value.path().read_text(encoding="utf-8")
        self.assertNotRegex(data, INVALID)
        return data

    def stored(self):
        return self.p.evaluate("key => localStorage.getItem(key)", STORAGE)

    def restore(self, entry, confirm=True):
        self.el("#manageBtn").click()
        self.p.once("dialog", lambda d: d.accept() if confirm else d.dismiss())
        self.el("#restoreFile").set_input_files(upload(entry))
        if confirm:
            expect(self.el("#manageDialog")).not_to_be_visible()
        else:
            expect(self.el("#restoreStatus")).to_contain_text("已取消")
            self.p.keyboard.press("Escape")

    def add(self, *entries):
        self.el("#teamFiles").set_input_files([upload(x) for x in entries])
        expect(self.el("#chooseFilesBtn")).to_be_enabled()
        expect(self.el("#teamMessage")).to_be_visible()
        return self.el("#teamMessage").inner_text()

    def test_question_bank_and_navigation(self):
        self.assertEqual(self.el(".skill-card").evaluate_all("(els)=>els.map(x=>x.dataset.id)"), ITEMS)
        self.assertEqual(self.el(".rubric-level").count(), 42 * 6)
        self.assertEqual(self.el("[data-scenario]").count(), 9)
        self.assertEqual(self.el("[data-role]").count(), 9)
        totals = self.p.evaluate("APP_DATA.sections.map(s=>s.items.reduce((a,v)=>a+v.weight,0))")
        self.assertEqual(totals, [100] * 4)
        self.el("#tab-assessment").press("ArrowRight")
        expect(self.el("#reportEmpty")).to_be_visible()
        self.p.keyboard.press("End")
        expect(self.el("#tab-guide")).to_be_focused()
        self.p.keyboard.press("Home")
        expect(self.el("#tab-assessment")).to_be_focused()
        self.el("#searchInput").fill("不存在的能力名")
        expect(self.el("#filterSummary")).to_contain_text("没有符合条件")
        self.el("#clearFilterBtn").click()
        self.el("#expandAllBtn").click()
        self.assertEqual(self.el(".rubric-details[open]").count(), 42)

    def test_zero_filter_until_evidence_clear_and_undo(self):
        self.el("#onlyIncomplete").check()
        card = self.el('[data-id="A1"]')
        card.locator('[data-rating="0"]').click()
        expect(card).to_be_visible()
        expect(self.el("#progressCount")).to_have_text("1 / 42")
        expect(self.el("#progressNumber")).to_contain_text("待补证据")
        card.locator('[data-evidence="0"]').click()
        expect(card).not_to_be_visible()
        expect(self.el("#filterSummary")).to_contain_text("41 项")
        self.el("#clearFilterBtn").click()
        card.locator("[data-clear]").click()
        expect(self.el("#progressCount")).to_have_text("0 / 42")
        card.locator("[data-clear]").click()
        self.p.reload()
        expect(self.el("#raw-A1")).to_contain_text("自评 0 / 5 · 校准 0")
        self.el("#tab-report").click()
        expect(self.el("#reportTitle")).to_contain_text("草稿")
        expect(self.el("#weaknessRoot .bar-row")).to_have_count(1)
        expect(self.el("#recommendationRoot")).to_contain_text("还不能排出")
        self.assertIn("还有 41 项没评", self.download("#exportMdBtn"))

    def test_batch_only_rated_and_reset_survives_reload(self):
        self.el("#profilePanel summary").click()
        self.el("#name").fill("小蓝")
        self.el('[data-id="A1"] [data-rating="5"]').click()
        self.el('[data-id="B2"] [data-rating="4"]').click()
        self.el("[data-batch-evidence=A]").click()
        self.el("#batchEvidenceValue").select_option("2")
        self.el("#batchEvidenceConfirm").click()
        expect(self.el("#raw-A1")).to_contain_text("校准 95")
        expect(self.el("#raw-B2")).to_contain_text("待选证据")
        self.el("#tab-report").click()
        m = json.loads(self.download("#exportJsonBtn"))
        self.assertEqual(m["profile"]["name"], "小蓝")
        self.assertEqual(m["evidence"], {"A1": 2})
        self.assertEqual(m["report"]["sections"]["A"], {"raw": 14, "adjusted": 13})
        self.el("#selfReportBtn").click()
        self.el("#manageBtn").click()
        self.p.once("dialog", lambda d: d.accept())
        self.el("#resetBtn").click()
        self.p.reload()
        self.assertIsNone(self.stored())
        expect(self.el("#name")).to_have_value("")
        expect(self.el("#progressCount")).to_have_text("0 / 42")
        self.el("#tab-team").click()
        expect(self.el("#memberCount")).to_have_text("0 / 3")
        self.restore(m)
        expect(self.el("#progressCount")).to_have_text("2 / 42")

    def test_old_json_roundtrip_recompute_scenario_and_snapshot(self):
        m = member(1)
        m["report"] = {"readiness": -10}  # Never trust a cached score.
        self.restore(m)
        self.el("#tab-report").click()
        expect(self.el(".summary-score b")).to_have_text("100")
        self.el("#selfReportBtn").click()
        self.el("#tab-assessment").click()
        self.el('[data-scenario="S_A1"] [data-val="0"]').click()
        self.el("#tab-report").click()
        out = json.loads(self.download("#exportJsonBtn"))
        self.assertEqual(out["report"]["readiness"], 80)
        self.assertEqual(out["memberId"], m["memberId"])
        self.assertNotIn("team", out)
        self.el("#tab-team").click()
        expect(self.el("#memberRoot")).to_contain_text("待更新")
        self.el("#addSelfBtn").click()
        expect(self.el("#memberRoot")).not_to_contain_text("待更新")
        self.el("#tab-assessment").click()
        self.restore(member(2), confirm=False)
        expect(self.el("#name")).to_have_value("队员1")
        self.restore(member(2))
        self.el("#tab-team").click()
        expect(self.el("#memberRoot")).to_contain_text("队员1")

    def test_example_scores_pins_conflict_reset_and_export(self):
        self.el("#tab-team").click()
        self.el("#demoBtn").click()
        self.assertEqual(self.el(".topic-row > span").all_inner_texts(), ["C 题", "A 题", "B 题"])
        self.assertEqual(self.el(".topic-row b").all_inner_texts(), ["86", "71", "64"])
        self.assertEqual(self.el(".duty b").all_inner_texts(), ["林溪", "方远", "夏禾"])
        self.assertEqual(self.el(".coverage summary b").all_inner_texts(), ["4 项", "20 项", "18 项", "0 项"])
        self.el("[data-lock=modeler]").select_option(label="方远")
        self.el("[data-lock=programmer]").select_option(label="方远")
        expect(self.el("[data-lock=programmer]")).to_have_value("")
        expect(self.el("#toast")).to_contain_text("固定人选")
        md = self.download("#exportTeamBtn")
        for part in ("虚构示例", "C 题 86，A 题 71，B 题 64", "方远（已固定）", "林溪负责跑通", "共同待练（4 项）"):
            self.assertIn(part, md)
        self.el("#resetPinsBtn").click()
        expect(self.el("[data-lock=modeler]")).to_have_value("")
        self.el("#exitDemoBtn").click()
        expect(self.el("#memberCount")).to_have_text("0 / 3")
        self.assertIsNone(self.stored())

    def test_no_scores_and_no_silent_assignments(self):
        a, b = member(1), member(2)
        for m in (a, b):
            m.update(ratings={}, evidence={}, roles={})
        self.el("#tab-team").click()
        self.add(a, b)
        expect(self.el(".decision")).to_contain_text("暂不推荐")
        expect(self.el("#assignmentRoot")).to_contain_text("0/3")
        expect(self.el(".duty .unfilled")).to_have_count(3)
        self.assertEqual(self.el(".coverage summary b").all_inner_texts(), ["0 项"] * 3 + ["42 项"])
        a.update(ratings={"G8": 4}, roles={"writer": 1})
        b.update(ratings={"G8": 5}, roles={"writer": 0})
        self.p.once("dialog", lambda d: d.accept())
        self.add(a, b)
        writer = self.el(".duty").last
        expect(writer.locator(".unfilled")).to_be_visible()
        expect(writer).to_contain_text("可协助　队员1")
        expect(writer).not_to_contain_text("队员2")
        self.assertIn("待协商", self.download("#exportTeamBtn"))

    def test_tiny_score_and_tied_partial_plans(self):
        a, b, c = member(1), member(2), member(3)
        a.update(ratings={"A10": 1}, evidence={}, roles={"modeler": 3})
        self.restore(a)
        self.el("#tab-report").click()
        expect(self.el("#recommendationRoot .bar-row")).to_have_count(0)
        self.el("#selfReportBtn").click()
        b["roles"] = c["roles"] = {"programmer": 3}
        self.add(b, c)
        expect(self.el(".duty").first).to_contain_text("不足 1 分")
        expect(self.el(".duty .unfilled")).to_have_count(2)
        expect(self.el("#assignmentRoot .alternate")).to_contain_text("总匹配分相同")
        self.assertIn("论文主笔待协商", self.download("#exportTeamBtn"))

    def test_two_three_people_and_duplicate_updates(self):
        self.el("#tab-team").click()
        a, b, c = member(1), member(2, 4), member(3, 3)
        self.add(a)
        expect(self.el("#teamAnalysis")).not_to_be_visible()
        self.assertIn("内容相同", self.add(a))
        self.assertIn("同一成员", self.add(b, b))
        self.add(b)
        self.assertEqual(self.el(".duty b").all_inner_texts().count("队员1"), 2)
        self.assertEqual(self.el(".duty b").all_inner_texts().count("队员2"), 1)
        self.add(c)
        self.assertEqual(set(self.el(".duty b").all_inner_texts()), {"队员1", "队员2", "队员3"})
        before = self.stored()
        self.assertIn("最多 3", self.add(member(4)))
        a["roles"]["writer"] = 0
        self.p.once("dialog", lambda d: d.dismiss())
        self.assertIn("取消", self.add(a))
        self.assertEqual(self.stored(), before)
        self.p.once("dialog", lambda d: d.accept())
        self.add(a)
        self.assertNotIn("队员1", self.el(".duty").last.inner_text())
        self.p.once("dialog", lambda d: d.accept())
        self.el("[data-remove]").first.click()
        self.p.reload()
        self.el("#tab-team").click()
        expect(self.el("#memberCount")).to_have_text("2 / 3")

    def test_import_is_atomic_bounded_and_displays_plain_text(self):
        self.el("#tab-team").click()
        invalid = [
            b"{", b"\xff", b" " * (1024 * 1024 + 1), [], {},
            {**member(2), "ratings": {"A1": 4.5}},
            {**member(2), "evidence": {"A1": 4}},
            {**member(2), "roles": {"writer": -1}},
            {**member(2), "roles": {"extra": 1}},
            {**member(2), "scenarios": []},
            {**member(2), "version": "1.0.0"},
        ]
        for i, v in enumerate(invalid):
            with self.subTest(index=i):
                self.assertIn("无法导入", self.add(member(1), v))
                expect(self.el("#memberCount")).to_have_text("0 / 3")
        a = member(1)
        a["profile"]["name"] = "小李|<em>姓名</em>"
        self.add(a, member(2))
        expect(self.el("#memberRoot em")).to_have_count(0)
        expect(self.el("#memberRoot")).to_contain_text(a["profile"]["name"])
        self.assertIn(r"小李\|&lt;em&gt;", self.download("#exportTeamBtn"))

    def test_conflicting_tabs_do_not_overwrite(self):
        other = self.new_page()
        self.el('[data-id=A1] [data-rating="1"]').click()
        expect(other.locator("#storageNote")).to_contain_text("暂停自动保存")
        before = self.stored()
        other.locator('[data-id=A2] [data-rating="4"]').click()
        other.close()
        self.assertEqual(self.stored(), before)
        self.p.reload()
        expect(self.el("#raw-A1")).to_contain_text("自评 1")
        expect(self.el("#raw-A2")).to_have_text("未评分")

    def test_damaged_backup_and_denied_storage(self):
        self.p.evaluate("key=>localStorage.setItem(key,'incomplete')", STORAGE)
        self.p.reload()
        self.el('[data-id=A1] [data-rating="2"]').click()
        self.assertEqual(self.stored(), "incomplete")
        self.el("#manageBtn").click()
        self.assertEqual(self.download("#rescueBtn"), "incomplete")
        self.p.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
        self.p.reload()
        expect(self.el("#storageNote")).to_contain_text("未能保存")
        self.el('[data-id=A1] [data-rating="5"]').click()
        self.el("#manageBtn").click()
        self.assertEqual(json.loads(self.download("#exportBackupBtn"))["ratings"], {"A1": 5})

    def test_small_screen_dark_print_and_offline(self):
        for width in (320, 390, 768, 1280):
            with self.subTest(width=width):
                self.p.set_viewport_size({"width": width, "height": 800})
                self.el("#tab-assessment").click()
                self.el("#themeBtn").click()
                self.assertTrue(self.p.evaluate("document.documentElement.scrollWidth<=innerWidth"))
                self.el("#tab-team").click()
                self.el("#demoBtn").click()
                self.assertTrue(self.p.evaluate("document.documentElement.scrollWidth<=innerWidth"))
                self.p.emulate_media(media="print")
                expect(self.el("#coveragePrint")).to_be_visible()
                expect(self.el("#coverageList li")).to_have_count(42)
                expect(self.el("#pins")).not_to_be_visible()
                self.p.emulate_media(media="screen")
                expect(self.el("#coveragePrint")).not_to_be_visible()


if __name__ == "__main__":
    unittest.main()
